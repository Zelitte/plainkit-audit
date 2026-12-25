package app.plainkit.audit

import kotlinx.coroutines.withContext
import kotlinx.coroutines.Dispatchers
import androidx.compose.runtime.LaunchedEffect
import android.app.KeyguardManager
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.provider.Settings
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.mutableStateSetOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import java.io.File
import java.time.LocalDate
import java.util.Locale

/*
 * v1.8: „Kontrola telefónu" a „Kto čo smie".
 * Všetko cez verejné rozhrania Androidu, bez nového povolenia a bez internetu.
 * Tvrdíme len to, čo sa dá overiť — kontrola nie je antivírus (veta check_note).
 */

private const val P = "android.permission."
private const val INSTALL_PERM = "${P}REQUEST_INSTALL_PACKAGES"
private const val OVERLAY_PERM = "${P}SYSTEM_ALERT_WINDOW"
private val SMS_PERMS = setOf("${P}READ_SMS", "${P}RECEIVE_SMS")

/** Jeden bod kontroly. `action` = čo otvoriť v nastaveniach (null = bez tlačidla). */
class CheckItem(
    val level: Level,
    val text: String,
    val action: (() -> Unit)? = null,
    val byPerm: Boolean = false
)

/** Mená appiek: prvých 5 a „a ďalších N". */
private fun names(list: List<AppEntry>, s: S): String {
    val sorted = list.map { it.label }.sortedBy { it.lowercase() }
    val head = sorted.take(5).joinToString(", ")
    return if (sorted.size > 5) head + " " + s.sharedMore(sorted.size - 5) else head
}

private fun Context.openFirst(vararg actions: String) {
    for (a in actions) {
        val ok = runCatching {
            startActivity(Intent(a).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); true
        }.getOrDefault(false)
        if (ok) return
    }
}

/** Známe znaky rootu. Nič nesľubujeme — skrytý root sa takto nájsť nedá. */
private fun rootSigns(apps: List<AppEntry>): List<String> {
    val out = mutableListOf<String>()
    val su = listOf(
        "/system/bin/su", "/system/xbin/su", "/sbin/su", "/su/bin/su",
        "/system/sd/xbin/su", "/data/local/su", "/data/local/bin/su", "/data/local/xbin/su"
    ).firstOrNull { runCatching { File(it).exists() }.getOrDefault(false) }
    if (su != null) out.add(su)
    if (Build.TAGS?.contains("test-keys") == true) out.add("test-keys")
    val rootApps = setOf(
        "com.topjohnwu.magisk", "eu.chainfire.supersu", "me.weishu.kernelsu",
        "com.koushikdutta.superuser", "com.noshufou.android.su"
    )
    apps.filter { it.packageName in rootApps }.forEach { out.add(it.label) }
    return out
}

/**
 * Obchody, z ktorých appka nie je „neznámeho pôvodu": Google Play, obchody výrobcov
 * (Samsung, Xiaomi, vivo, Huawei, Honor, OPPO), Amazon, F-Droid a Aurora Store (sťahuje z Play).
 */
private const val SECURE_PERM = "android.permission.WRITE_SECURE_SETTINGS"

private val KNOWN_STORES = setOf(
    "com.android.vending",
    "com.sec.android.app.samsungapps",
    "com.xiaomi.market", "com.xiaomi.mipicks",
    "com.bbk.appstore",
    "com.huawei.appmarket", "com.hihonor.appmarket",
    "com.heytap.market", "com.oppo.market",
    "com.amazon.venezia",
    "org.fdroid.fdroid", "com.aurora.store"
)

/**
 * v2.7: appky, ktoré sa volajú rovnako ako systémová appka v tomto telefóne a pritom
 * neprišli z obchodu — častý trik malvéru („Nastavenia", „Aktualizácia systému").
 * Porovnáva sa so skutočnými názvami v telefóne, nie so zoznamom slov (funguje v každom
 * jazyku a netreba nič udržiavať).
 * Nehlási (poučenie z v2.6.1 — falošné poplachy): appky z obchodu (Kalkulačka od Googlu
 * vedľa Kalkulačky od Samsungu), appky s rovnakým podpisom ako systém alebo ako
 * systémový menovec (appky výrobcu, aj odstrániteľné predinštalované bez FLAG_SYSTEM),
 * WebApk a appky s neznámym inštalátorom (ADB, výrobca — ako pri „mimo Google Play").
 */
internal fun systemTwins(pm: PackageManager, apps: List<AppEntry>, sysShas: Set<String>): List<AppEntry> {
    fun key(label: String) = label.trim().lowercase(Locale.ROOT)
    val sysByLabel = apps.filter { it.isSystem && !it.isWebApk && it.label.isNotBlank() && it.label != it.packageName }
        .groupBy { key(it.label) }
    return apps.filter { a ->
        if (a.isSystem || a.isWebApk) return@filter false
        val namesakes = sysByLabel[key(a.label)]?.filter { it.packageName != a.packageName }
        if (namesakes.isNullOrEmpty()) return@filter false
        val installer = installerOfPkg(pm, a.packageName)
        if (installer == null || installer in KNOWN_STORES) return@filter false
        val own = signerShas(pm, a.packageName)
        if (own.isEmpty()) return@filter false
        val trusted = sysShas + namesakes.flatMap { signerShas(pm, it.packageName) }
        own.none { it in trusted }
    }
}

fun phoneChecks(ctx: Context, apps: List<AppEntry>, s: S, onByPerm: () -> Unit): List<CheckItem> {
    val out = mutableListOf<CheckItem>()
    val cr = ctx.contentResolver

    // 1. bezpečnostná záplata
    val patch = Build.VERSION.SECURITY_PATCH
    val date = runCatching { LocalDate.parse(patch) }.getOrNull()
    val openUpdate = { ctx.openFirst("android.settings.SYSTEM_UPDATE_SETTINGS", Settings.ACTION_DEVICE_INFO_SETTINGS) }
    out += when {
        date == null -> CheckItem(Level.INFO, s.checkPatchUnknown, openUpdate)
        date.isBefore(LocalDate.now().minusMonths(3)) -> CheckItem(Level.WARN, s.checkPatchOld(patch), openUpdate)
        else -> CheckItem(Level.OK, s.checkPatchOk(patch))
    }

    // 2. zámok obrazovky
    val secure = runCatching { ctx.getSystemService(KeyguardManager::class.java)?.isDeviceSecure }.getOrNull()
    if (secure != null) {
        out += if (secure) CheckItem(Level.OK, s.checkLockOk)
               else CheckItem(Level.ALERT, s.checkLockNo, action = { ctx.openFirst(Settings.ACTION_SECURITY_SETTINGS) })
    }

    // 3. ladenie USB / možnosti pre vývojárov
    val adb = runCatching { Settings.Global.getInt(cr, Settings.Global.ADB_ENABLED, 0) == 1 }.getOrDefault(false)
    val dev = runCatching { Settings.Global.getInt(cr, Settings.Global.DEVELOPMENT_SETTINGS_ENABLED, 0) == 1 }.getOrDefault(false)
    val openDev = { ctx.openFirst(Settings.ACTION_APPLICATION_DEVELOPMENT_SETTINGS) }
    // v2.8: bezdrôtové ladenie — zapína ho cez službu dostupnosti aj bankový malvér (ESET TZRat,
    // Group-IB RedHook, 2026). Skryté nastavenie, ale čítať sa dá (overené 14. 12. 2026 na Redmi
    // Android 15 a vivo Android 16: 1 → 0). Keby ho niektorý telefón nevydal, ostane false.
    val adbWifi = runCatching { Settings.Global.getInt(cr, "adb_wifi_enabled", 0) == 1 }.getOrDefault(false)
    out += when {
        adbWifi -> CheckItem(Level.WARN, s.checkAdbWifiOn, openDev)
        adb -> CheckItem(Level.WARN, s.checkAdbOn, openDev)
        dev -> CheckItem(Level.INFO, s.checkDevOn, openDev)
        else -> CheckItem(Level.OK, s.checkDevOff)
    }

    // 4. kto smie inštalovať ďalšie appky (skutočný stav z AppOps, viď toEntry)
    val installers = apps.filter { INSTALL_PERM in it.granted && INSTALL_PERM in it.specialKnown }
    out += if (installers.isEmpty()) CheckItem(Level.OK, s.checkInstallNone)
    else CheckItem(
        if (installers.any { !it.isSystem }) Level.WARN else Level.INFO,
        s.checkInstallSome(names(installers, s)),
        action = { ctx.openFirst(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES) }
    )

    val pmS = ctx.packageManager
    val sysShasEarly = signerShas(pmS, "android").toSet()
    // v2.8: WRITE_SECURE_SETTINGS — bežná appka ho cez dialóg nedostane, dá sa udeliť len cez
    // počítač (ADB) alebo ho systém dá svojim appkám. Malvér si ho udeľuje cez bezdrôtové ladenie
    // (Group-IB RedHook). Nehlásiť appky, ktoré prišli s telefónom: neznámy inštalátor alebo podpis
    // systému (Redmi 14. 12.: com.miui.compass/mediaeditor/screenrecorder bez FLAG_SYSTEM).
    // Riadok sa ukazuje len pri náleze — „nič" tu nie je dôležité tvrdenie.
    val secureApps = apps.filter { a ->
        !a.isSystem && !a.isWebApk && SECURE_PERM in a.granted &&
            installerOfPkg(pmS, a.packageName) != null &&
            signerShas(pmS, a.packageName).none { it in sysShasEarly }
    }
    if (secureApps.isNotEmpty()) {
        val fromStore = secureApps.all { installerOfPkg(pmS, it.packageName) in KNOWN_STORES }
        out += CheckItem(if (fromStore) Level.INFO else Level.WARN, s.checkSecureSettings(names(secureApps, s)))
    }

    // 5. služba dostupnosti / notifikácie — od v2.3 v časti „Môže ma niekto sledovať?"

    // 7. v2.6: certifikáty CA pridané používateľom (odpočúvanie šifrovanej prevádzky)
    val ca = userCaCount()
    if (ca != null) {
        out += if (ca == 0) CheckItem(Level.OK, s.checkCaNone)
               else CheckItem(Level.WARN, s.checkCaSome(ca), action = { ctx.openFirst(Settings.ACTION_SECURITY_SETTINGS) })
    }

    // 8. v2.6: podpis systému (balík „android") — verejný testovací alebo uniknutý kľúč?
    val pm = ctx.packageManager
    val sysShas = signerShas(pm, "android")
    if (sysShas.isNotEmpty()) {
        out += when (sysShas.firstNotNullOfOrNull { keyKind(it) }) {
            KeyKind.TEST -> CheckItem(Level.WARN, s.checkSysKeyTest)
            // v2.6.1: bez tlačidla na aktualizáciu — aktualizácia kľúč výrobcu nezmení
            KeyKind.LEAKED -> CheckItem(Level.WARN, s.checkSysKeyLeaked)
            null -> CheckItem(Level.OK, s.checkSysKeyOk)
        }
    }

    // 9. v2.6: nesystémové appky podpísané verejným alebo uniknutým kľúčom.
    // v2.6.1: kľúč výrobcu z APVI (LEAKED) výrobca často používa ďalej legitímne (Samsung
    // 34df… podpisuje svoje appky aj v 2026). Preto ho pri appke hlásime len ak (a) appka
    // NIE JE z Google Play (Play overuje, kto appku vydal) a zároveň (b) NEMÁ rovnaký kľúč
    // ako systém (= appky výrobcu vrátane odstrániteľných predinštalovaných bez FLAG_SYSTEM;
    // riziko cudzej appky s kľúčom systému pokrýva riadok 8). Testovacie kľúče AOSP vždy.
    // Overené 10. 12. 2026: Samsung (AR Zone, Galaxy Wearable… predinštalované) a Redmi
    // (SmartThings z Google Play) boli vo v2.6 falošné poplachy.
    // v2.7: aj vývojársky testovací (debug) certifikát — viď isDebugCert.
    val sysSet = sysShas.toSet()
    val weak = apps.filter { a ->
        if (a.isSystem) return@filter false
        val certs = signerCerts(pm, a.packageName)
        certs.any { der ->
            val sha = sha256Hex(der)
            when (keyKind(sha)) {
                KeyKind.TEST -> true
                KeyKind.LEAKED -> sha !in sysSet && installerOfPkg(pm, a.packageName) !in KNOWN_STORES
                null -> isDebugCert(der)
            }
        }
    }
    out += if (weak.isEmpty()) CheckItem(Level.OK, s.checkKeyAppsNone)
           else CheckItem(Level.WARN, s.checkKeyApps(names(weak, s)))

    // 10. v2.7: falošní dvojníci systémových appiek (rozhodnuté 12. 12. 2026)
    val twins = systemTwins(pm, apps, sysSet)
    out += if (twins.isEmpty()) CheckItem(Level.OK, s.checkTwinsNone)
           else CheckItem(Level.WARN, s.checkTwins(names(twins, s)))

    // 6. root — len známe znaky
    val root = rootSigns(apps)
    out += if (root.isEmpty()) CheckItem(Level.OK, s.checkRootNone)
           else CheckItem(Level.WARN, s.checkRootFound(root.joinToString(", ")))
    return out
}

/**
 * v2.3: „Môže ma niekto sledovať?" (rozhodnuté 11. 11. 2026). Appky s právomocami, ktoré
 * zneužíva stalkerware. Navrch a zvýraznené len NESYSTÉMOVÉ appky „bez ikony na ploche"
 * alebo „mimo Google Play" — prieskum v2.3: všetky appky bez ikony s právomocou boli
 * systémové (Redmi 10, vivo 29). Neznámy inštalátor (ADB, výrobca) sa za „mimo Play" nepočíta.
 * Žiadny menný zoznam stalkerware, žiadne tlačidlo Odinštalovať.
 */
internal class SpyRow(
    val app: AppEntry,
    val powers: List<String>,
    val noIcon: Boolean,
    val nonPlay: Boolean,
    // v2.6: služba dostupnosti + kreslenie cez appky alebo SMS — kombinácia, ktorú
    // potrebuje bankový malvér (aj správcovia hesiel; preto len upozornenie, nie verdikt)
    val combo: Boolean = false,
    // v2.10: predinštalovaná appka výrobcu bez FLAG_SYSTEM → patrí medzi „prišli s telefónom"
    val preloaded: Boolean = false
) {
    val inPhoneGroup get() = app.isSystem || preloaded
    val flagged get() = noIcon || nonPlay || combo
    /** Červená len pri kombinácii a zároveň appke mimo Play alebo bez ikony. */
    val severe get() = combo && (noIcon || nonPlay)
}

/**
 * v2.10: prišla appka s telefónom, hoci nemá FLAG_SYSTEM? (predinštalované odstrániteľné appky výrobcu)
 * Áno, ak inštaláciu nespustila žiadna appka (initiatingPackageName == null — systém pri prvom zapnutí;
 * toto políčko vyplní systém, appka si ho nevie podvrhnúť; ručná inštalácia = správca súborov;
 * OPRAVA v2.13: aj inštalácia cez adb má podľa dokumentácie init null, nie „shell")
 * alebo ak je podpísaná kľúčom systému. Overené 18. 12. na Redmi (Android 15): kompas, nahrávanie
 * obrazovky, kalkulačka, Mi Shop, WPS = init null; fm, mediaeditor, midrop = podpis systému. vivo: žiadne.
 * Android < 11: len podpis systému.
 * v2.13 (Muse 24. 12.): initiatingPackageName je null aj vtedy, keď sa inštalujúca appka medzitým
 * odinštalovala (dokumentácia InstallSourceInfo) — dropper by tak svoju appku schoval medzi
 * „prišli s telefónom“. Preto init null platí len pri appke nainštalovanej zároveň so systémom
 * (prvé zapnutie / obnovenie továrenských nastavení, čas balíka „android“), s rezervou PRELOAD_WINDOW.
 * Neskôr nainštalovaná appka s init null sa ukáže ako bežná (radšej falošný poplach než skrytá hrozba).
 * Muse 25. 12. (druhá vrstva): kombinácia dostupnosť + kreslenie/SMS sa potláča LEN pri podpise systému,
 * nie pri „prišla s telefónom“ podľa času — je to vzor bankového malvéru, falošný poplach je lacnejší.
 */
internal fun isSystemSigned(pm: PackageManager, pkg: String, sysShas: Set<String>): Boolean =
    signerShas(pm, pkg).any { it in sysShas }

private const val PRELOAD_WINDOW_MS = 48L * 60 * 60 * 1000

/** Čas, keď sa nainštaloval systém (prvé zapnutie); 0 = nevieme. */
internal fun systemInstallTime(pm: PackageManager): Long =
    runCatching { pm.getPackageInfo("android", 0).firstInstallTime }.getOrDefault(0L)

internal fun isPreloaded(
    pm: PackageManager, a: AppEntry, sysShas: Set<String>,
    sysTime: Long = systemInstallTime(pm)
): Boolean {
    if (a.isSystem || a.isWebApk) return false
    if (isSystemSigned(pm, a.packageName, sysShas)) return true
    if (Build.VERSION.SDK_INT < 30 || sysTime <= 0L) return false
    val initNull = runCatching {
        pm.getInstallSourceInfo(a.packageName).initiatingPackageName == null
    }.getOrDefault(false)
    if (!initNull) return false
    val first = runCatching { pm.getPackageInfo(a.packageName, 0).firstInstallTime }.getOrDefault(0L)
    return first in 1..(sysTime + PRELOAD_WINDOW_MS)
}

internal fun spyRows(ctx: Context, apps: List<AppEntry>, s: S): List<SpyRow> {
    val pm = ctx.packageManager
    val sysShas = runCatching { signerShas(pm, "android").toSet() }.getOrDefault(emptySet())
    val sysTime = systemInstallTime(pm)
    return apps.mapNotNull { a ->
        val powers = buildList {
            if (Cap.A11Y in a.caps) add(s.capA11yShort)
            if (Cap.NOTIF in a.caps) add(s.capNotifShort)
            if (Cap.ADMIN in a.caps) add(s.capAdminShort)
            if (Cap.IME in a.caps) add(s.capImeShort)
            if (INSTALL_PERM in a.granted && INSTALL_PERM in a.specialKnown) add(permLabel(INSTALL_PERM, s) ?: INSTALL_PERM)
        }
        val overlay = OVERLAY_PERM in a.granted && OVERLAY_PERM in a.specialKnown
        val sms = a.granted.firstOrNull { it in SMS_PERMS }
        if (powers.isEmpty()) return@mapNotNull null
        val pre = isPreloaded(pm, a, sysShas, sysTime)
        val sysSigned = pre && isSystemSigned(pm, a.packageName, sysShas)
        val combo = !a.isSystem && !sysSigned && !a.isWebApk && Cap.A11Y in a.caps && (overlay || sms != null)
        val noIcon = !a.isSystem && !pre && !a.isWebApk && runCatching {
            pm.getLaunchIntentForPackage(a.packageName) == null &&
                pm.getLeanbackLaunchIntentForPackage(a.packageName) == null
        }.getOrDefault(false)
        val nonPlay = !a.isSystem && !pre && !a.isWebApk &&
            installerOfPkg(pm, a.packageName)?.let { it != "com.android.vending" } == true
        val shownPowers = if (!combo) powers else powers + listOfNotNull(
            if (overlay) permLabel(OVERLAY_PERM, s) ?: OVERLAY_PERM else null,
            sms?.let { permLabel(it, s) ?: it }
        )
        SpyRow(a, shownPowers, noIcon, nonPlay, combo, pre)
    }.sortedWith(
        compareByDescending<SpyRow> { (if (it.combo) 2 else 0) + (if (it.noIcon) 1 else 0) + (if (it.nonPlay) 1 else 0) }
            .thenBy { it.inPhoneGroup }
            .thenBy { it.app.label.lowercase() }
    )
}

/** v2.10: jedna predvolená úloha v „Kto drží kľúče". */
internal class RoleRow(
    val title: String,
    val what: String,
    val pkg: String?,
    val app: AppEntry?,
    val label: String,
    val noIcon: Boolean,
    val nonPlay: Boolean,
    /** Oranžovo len pri SMS, klávesnici a asistentovi mimo Play / bez ikony (vektor bankového malvéru). */
    val warn: Boolean
)

private val NOT_A_DEFAULT = setOf("android", "com.android.intentresolver", "com.google.android.intentresolver")

/**
 * v2.10: „Kto drží kľúče" — kto je predvolený pre prehliadač, SMS, telefón, domov, klávesnicu, asistenta.
 * Bez nového povolenia; overené 18. 12. na Redmi (Android 15) a vivo (Android 16). Asistent zo Settings.Secure
 * „assistant" (ACTION_ASSIST vracia len výberové okno), náhradne „voice_interaction_service".
 */
internal fun defaultRoles(ctx: Context, apps: List<AppEntry>, s: S): List<RoleRow> {
    val pm = ctx.packageManager
    val cr = ctx.contentResolver
    val byPkg = apps.associateBy { it.packageName }
    val sysShas = runCatching { signerShas(pm, "android").toSet() }.getOrDefault(emptySet())
    fun resolve(i: Intent): String? = runCatching {
        pm.resolveActivity(i, PackageManager.MATCH_DEFAULT_ONLY)?.activityInfo?.packageName
    }.getOrNull()?.takeIf { it !in NOT_A_DEFAULT }
    fun secure(key: String): String? = runCatching {
        android.provider.Settings.Secure.getString(cr, key)
    }.getOrNull()?.takeIf { it.isNotBlank() }?.substringBefore('/')
    val roles = listOf(
        Triple(s.defBrowser, s.defBrowserWhat,
            resolve(Intent(Intent.ACTION_VIEW, android.net.Uri.parse("https://example.com"))
                .addCategory(Intent.CATEGORY_BROWSABLE))) to false,
        Triple(s.defSms, s.defSmsWhat,
            runCatching { android.provider.Telephony.Sms.getDefaultSmsPackage(ctx) }.getOrNull()) to true,
        Triple(s.defDialer, s.defDialerWhat,
            runCatching { ctx.getSystemService(android.telecom.TelecomManager::class.java)?.defaultDialerPackage }.getOrNull()) to false,
        Triple(s.defHome, s.defHomeWhat,
            resolve(Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME))) to false,
        Triple(s.defIme, s.defImeWhat,
            secure(android.provider.Settings.Secure.DEFAULT_INPUT_METHOD)) to true,
        Triple(s.defAssist, s.defAssistWhat,
            secure("assistant") ?: secure("voice_interaction_service")) to true
    )
    return roles.map { (r, sensitive) ->
        val (title, what, pkg) = r
        val app = pkg?.let { byPkg[it] }
        val label = when {
            pkg == null -> s.defNone
            app != null -> app.label
            else -> runCatching { pm.getApplicationLabel(pm.getApplicationInfo(pkg, 0)).toString() }.getOrDefault(pkg)
        }
        val user = app != null && !app.isSystem && !app.isWebApk && !isPreloaded(pm, app, sysShas)
        val noIcon = user && runCatching {
            pm.getLaunchIntentForPackage(pkg!!) == null && pm.getLeanbackLaunchIntentForPackage(pkg) == null
        }.getOrDefault(false)
        val nonPlay = user && installerOfPkg(pm, pkg!!)?.let { it != "com.android.vending" } == true
        RoleRow(title, what, pkg, app, label, noIcon, nonPlay, sensitive && (noIcon || nonPlay))
    }
}

@Composable
private fun ScreenHeader(title: String, back: String, onBack: () -> Unit) {
    // systémové „späť" vráti na predchádzajúcu obrazovku, nie von z appky
    BackHandler { onBack() }
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier.fillMaxWidth().padding(vertical = 8.dp)
    ) {
        FxTextButton(onClick = onBack) { Text("← $back", maxLines = 1) }
        Text(
            title,
            fontFamily = FontFamily.Monospace,
            fontSize = 13.sp,
            color = MaterialTheme.colorScheme.primary,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis
        )
    }
}

@Composable
fun CheckScreen(
    s: S,
    apps: List<AppEntry>,
    onBack: () -> Unit,
    onByPerm: () -> Unit,
    onOpenApp: (AppEntry) -> Unit,
    onExportPdf: () -> Unit,
    modifier: Modifier = Modifier
) {
    val context = LocalContext.current
    var tick by remember { mutableIntStateOf(0) }
    // v2.13 (Muse 24. 12.): „Skontrolovať znova" načíta appky nanovo — povolenia a právomoci
    // (caps, granted) sa inak brali zo snímky pri štarte a vypnutá dostupnosť by ďalej svietila.
    var fresh by remember { mutableStateOf<List<AppEntry>?>(null) }
    LaunchedEffect(tick) {
        if (tick > 0) fresh = withContext(Dispatchers.IO) { runCatching { loadApps(context) }.getOrNull() }
            ?.also { AppCache.apps = it } ?: fresh
    }
    val cur = fresh ?: apps
    val items = remember(tick, cur, s) { phoneChecks(context, cur, s, onByPerm) }
    val spy = remember(tick, cur, s) { spyRows(context, cur, s) }
    val roles = remember(tick, cur, s) { defaultRoles(context, cur, s) }
    var spyAll by remember { mutableStateOf(false) }
    val muted = MaterialTheme.colorScheme.onSurfaceVariant

    Column(
        modifier = modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 12.dp)
    ) {
        ScreenHeader(s.checkTitle, s.back, onBack)
        Text(
            s.checkNote,
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.padding(bottom = 12.dp)
        )
        for (item in items) {
            Row(modifier = Modifier.padding(vertical = 6.dp)) {
                Text("●  ", color = levelColor(item.level), fontSize = 14.sp)
                Column(modifier = Modifier.weight(1f)) {
                    Text(item.text, style = MaterialTheme.typography.bodyMedium)
                    val act = item.action
                    if (act != null) {
                        Text(
                            (if (item.byPerm) s.navByPerm else s.checkOpen) + " ▸",
                            fontFamily = FontFamily.Monospace,
                            fontSize = 12.sp,
                            color = MaterialTheme.colorScheme.primary,
                            modifier = Modifier.clickable { act() }.padding(vertical = 6.dp)
                        )
                    }
                }
            }
        }
        // v2.3: Môže ma niekto sledovať? — zobrazené vždy
        Text(
            s.spyTitle.uppercase(),
            fontFamily = FontFamily.Monospace,
            fontSize = 11.sp,
            color = MaterialTheme.colorScheme.primary,
            modifier = Modifier.padding(top = 20.dp, bottom = 4.dp)
        )
        Text(
            s.spyNote,
            style = MaterialTheme.typography.bodySmall,
            color = muted,
            modifier = Modifier.padding(bottom = 8.dp)
        )
        if (spy.isEmpty()) {
            Text(s.spyNone, style = MaterialTheme.typography.bodyMedium)
        } else {
            // nesystémové vždy, systémové (prišli s telefónom) zbalené pod jeden riadok
            val sys = spy.filter { it.inPhoneGroup }
            val shown = spy.filter { !it.inPhoneGroup } + (if (spyAll) sys else emptyList())
            for (r in shown) {
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .clickable { onOpenApp(r.app) }
                        .padding(vertical = 5.dp)
                ) {
                    Row {
                        if (r.flagged) Text("●  ", color = levelColor(if (r.severe) Level.ALERT else Level.WARN), fontSize = 14.sp)
                        Text(r.app.label, style = MaterialTheme.typography.bodyMedium)
                    }
                    Text(r.powers.joinToString(" · "), fontSize = 12.sp, color = muted)
                    if (r.flagged) {
                        val marks = listOfNotNull(
                            s.spyNoIcon.takeIf { r.noIcon },
                            s.spyNonPlay.takeIf { r.nonPlay }
                        ).joinToString(" · ")
                        if (marks.isNotEmpty()) Text(
                            marks,
                            fontSize = 12.sp,
                            color = levelColor(Level.WARN)
                        )
                        if (r.combo) {
                            Text(
                                s.spyCombo,
                                fontSize = 12.sp,
                                color = levelColor(if (r.severe) Level.ALERT else Level.WARN)
                            )
                        }
                    }
                }
            }
            if (sys.isNotEmpty()) {
                Text(
                    if (spyAll) s.changesLess else "+ " + s.spySystem(sys.size) + " ▸",
                    fontSize = 13.sp,
                    color = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.clickable { spyAll = !spyAll }.padding(vertical = 4.dp)
                )
            }
        }
        // v2.10: Kto drží kľúče — predvolené appky
        Text(
            s.defTitle.uppercase(),
            fontFamily = FontFamily.Monospace,
            fontSize = 11.sp,
            color = MaterialTheme.colorScheme.primary,
            modifier = Modifier.padding(top = 20.dp, bottom = 4.dp)
        )
        Text(
            s.defNote,
            style = MaterialTheme.typography.bodySmall,
            color = muted,
            modifier = Modifier.padding(bottom = 8.dp)
        )
        for (r in roles) {
            val app = r.app
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .then(if (app != null) Modifier.clickable { onOpenApp(app) } else Modifier)
                    .padding(vertical = 5.dp)
            ) {
                Row {
                    if (r.warn) Text("●  ", color = levelColor(Level.WARN), fontSize = 14.sp)
                    Text(r.title + " — ", style = MaterialTheme.typography.bodyMedium, color = muted)
                    Text(r.label, style = MaterialTheme.typography.bodyMedium)
                }
                Text(r.what, fontSize = 12.sp, color = muted)
                val marks = listOfNotNull(
                    s.spyNoIcon.takeIf { r.noIcon },
                    s.spyNonPlay.takeIf { r.nonPlay }
                ).joinToString(" · ")
                if (marks.isNotEmpty()) Text(
                    marks,
                    fontSize = 12.sp,
                    color = if (r.warn) levelColor(Level.WARN) else muted
                )
            }
        }
        FxTextButton(
            onClick = { tick++ },
            modifier = Modifier.padding(top = 8.dp)
        ) { Text(s.dnsRecheck) }
        // v2.7: report do PDF — výsledky tejto obrazovky a appky na preverenie
        FxOutlinedButton(
            onClick = onExportPdf,
            modifier = Modifier.fillMaxWidth().padding(top = 8.dp)
        ) { Text(s.pdfButton) }
        Text(
            s.pdfNote,
            style = MaterialTheme.typography.bodySmall,
            color = muted,
            modifier = Modifier.padding(top = 4.dp, bottom = 24.dp)
        )
    }
}

/** Jedna skupina v „Kto čo smie". */
private class PermBucket(val title: String, val apps: List<AppEntry>)

private fun buckets(apps: List<AppEntry>, s: S): List<PermBucket> {
    fun runtime(perms: Set<String>) = apps.filter { a ->
        perms.any { it in a.granted && !isUnusedHere(it, a.targetSdk) }
    }
    fun special(p: String) = apps.filter { p in it.granted && p in it.specialKnown }
    fun cap(c: Cap) = apps.filter { c in it.caps }
    fun group(res: Int) = SENSITIVE.first { it.res == res }.permissions
    fun lbl(p: String) = permLabel(p, s) ?: p

    return listOf(
        PermBucket(s.capA11yShort, cap(Cap.A11Y)),
        PermBucket(s.capNotifShort, cap(Cap.NOTIF)),
        PermBucket(s.capImeShort, cap(Cap.IME)),
        PermBucket(s.capAdminShort, cap(Cap.ADMIN)),
        PermBucket(s.str(R.string.byperm_microphone), runtime(group(R.string.group_microphone))),
        PermBucket(s.str(R.string.byperm_camera), runtime(group(R.string.group_camera))),
        PermBucket(s.str(R.string.byperm_location), runtime(group(R.string.group_location))),
        PermBucket(s.str(R.string.byperm_files), special("${P}MANAGE_EXTERNAL_STORAGE")),
        PermBucket(s.str(R.string.byperm_sms), runtime(group(R.string.group_sms))),
        PermBucket(s.str(R.string.byperm_calls), runtime(group(R.string.group_call_log))),
        PermBucket(s.str(R.string.byperm_contacts), runtime(group(R.string.group_contacts))),
        PermBucket(s.str(R.string.byperm_calendar), runtime(group(R.string.group_calendar))),
        PermBucket(s.str(R.string.byperm_media), runtime(group(R.string.group_media))),
        PermBucket(s.str(R.string.byperm_phone), runtime(group(R.string.group_phone))),
        PermBucket(s.str(R.string.byperm_activity), runtime(group(R.string.group_activity))),
        PermBucket(lbl("${P}SYSTEM_ALERT_WINDOW"), special("${P}SYSTEM_ALERT_WINDOW")),
        PermBucket(lbl("${P}PACKAGE_USAGE_STATS"), special("${P}PACKAGE_USAGE_STATS")),
        PermBucket(lbl(INSTALL_PERM), special(INSTALL_PERM)),
        PermBucket(lbl("${P}WRITE_SETTINGS"), special("${P}WRITE_SETTINGS")),
        PermBucket(lbl(BATTERY_PERM), special(BATTERY_PERM))
    ).map { b -> PermBucket(b.title, b.apps.sortedBy { it.label.lowercase() }) }
}

@Composable
fun ByPermScreen(
    s: S,
    apps: List<AppEntry>,
    scopeName: String,
    onBack: () -> Unit,
    onOpenApp: (AppEntry) -> Unit,
    modifier: Modifier = Modifier
) {
    val list = remember(apps, s) { buckets(apps, s) }
    val open = remember { mutableStateSetOf<String>() }
    val muted = MaterialTheme.colorScheme.onSurfaceVariant

    Column(
        modifier = modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 12.dp)
    ) {
        ScreenHeader(s.byPermTitle, s.back, onBack)
        Text(
            s.byPermScope(scopeName),
            style = MaterialTheme.typography.bodySmall,
            color = muted,
            modifier = Modifier.padding(bottom = 8.dp)
        )
        for (b in list) {
            Text(
                b.title.uppercase() + "  (" + b.apps.size + ")",
                fontFamily = FontFamily.Monospace,
                fontSize = 11.sp,
                color = if (b.apps.isEmpty()) muted else MaterialTheme.colorScheme.primary,
                modifier = Modifier.padding(top = 14.dp, bottom = 4.dp)
            )
            if (b.apps.isEmpty()) {
                Text(s.byPermNone, style = MaterialTheme.typography.bodySmall, color = muted)
                continue
            }
            val all = b.title in open
            val shown = if (all) b.apps else b.apps.take(5)
            Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                for (a in shown) {
                    Text(
                        a.label,
                        style = MaterialTheme.typography.bodyMedium,
                        modifier = Modifier
                            .fillMaxWidth()
                            .clickable { onOpenApp(a) }
                            .padding(vertical = 4.dp)
                    )
                }
            }
            if (b.apps.size > 5) {
                Text(
                    if (all) s.changesLess else s.sharedMore(b.apps.size - 5) + " ▸",
                    fontFamily = FontFamily.Monospace,
                    fontSize = 12.sp,
                    color = MaterialTheme.colorScheme.primary,
                    modifier = Modifier
                        .clickable { if (all) open.remove(b.title) else open.add(b.title) }
                        .padding(vertical = 4.dp)
                )
            }
        }
        Text("", modifier = Modifier.padding(bottom = 24.dp))
    }
}
