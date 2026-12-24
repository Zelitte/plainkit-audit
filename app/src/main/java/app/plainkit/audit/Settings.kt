package app.plainkit.audit

import android.content.Context
import android.content.Intent
import android.net.ConnectivityManager
import android.os.Build
import android.provider.Settings as AndroidSettings
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.layout.onGloballyPositioned
import androidx.compose.ui.layout.positionInParent
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.net.toUri
import androidx.activity.compose.BackHandler

private val LINK = Color(0xFF00D4E8)

@Composable
fun SettingsScreen(
    s: S,
    justCleared: Boolean,
    onLangChange: (Lang) -> Unit,
    onClearChanges: () -> Unit,
    onClearScans: () -> Unit,
    onShowIntro: () -> Unit,
    onExport: () -> Unit,
    onExportPdf: () -> Unit,
    onBack: () -> Unit,
    modifier: Modifier = Modifier,
    focusDns: Boolean = false
) {
    val context = LocalContext.current
    // v2.6: z „Čo s tým" sa otvára rovno sekcia Súkromné DNS
    val scroll = rememberScrollState()
    var dnsY by remember { mutableIntStateOf(-1) }
    LaunchedEffect(focusDns, dnsY) {
        if (focusDns && dnsY >= 0) scroll.animateScrollTo(dnsY)
    }

    // v2.13 (Muse 24. 12.): systémové „späť" vráti na zoznam (inak zatvorilo appku)
    BackHandler { onBack() }

    fun open(url: String) {
        // v2.13: telefón bez prehliadača by appku zhodil
        runCatching { context.startActivity(Intent(Intent.ACTION_VIEW, url.toUri())) }
    }

    val pulse = rememberInfiniteTransition(label = "link")
    val alpha by pulse.animateFloat(
        initialValue = 0.55f,
        targetValue = 1f,
        animationSpec = infiniteRepeatable(
            animation = tween(2200, easing = LinearEasing),
            repeatMode = RepeatMode.Reverse
        ),
        label = "alpha"
    )

    Column(
        modifier = modifier
            .fillMaxSize()
            .verticalScroll(scroll)
            .padding(horizontal = 12.dp)
    ) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            modifier = Modifier.fillMaxWidth().padding(vertical = 8.dp)
        ) {
            FxTextButton(onClick = onBack) { Text("← " + s.back, maxLines = 1) }
            Text(
                s.settings,
                style = MaterialTheme.typography.titleLarge,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis
            )
        }

        Text(
            s.languageTitle,
            style = MaterialTheme.typography.labelMedium,
            modifier = Modifier.padding(top = 8.dp, bottom = 6.dp)
        )
        // tá istá mriežka ako na úvodnej obrazovke (Onboarding.kt)
        LangGrid(selected = s.lang, modifier = Modifier.fillMaxWidth()) { lang, selected, mod ->
            LangChip(lang.nativeName, selected, mod) { onLangChange(lang) }
        }
        // v2.2: čestne — čínštinu neskontroloval rodený hovoriaci
        if (s.lang == Lang.ZH) {
            Text(
                s.zhNote,
                style = MaterialTheme.typography.bodySmall,
                modifier = Modifier.padding(top = 6.dp)
            )
        }

        Text(
            s.dataTitle,
            style = MaterialTheme.typography.labelMedium,
            modifier = Modifier.padding(top = 24.dp, bottom = 6.dp)
        )
        FxOutlinedButton(
            onClick = onClearChanges,
            modifier = Modifier.fillMaxWidth()
        ) { Text(s.clearChanges) }

        FxOutlinedButton(
            onClick = onClearScans,
            modifier = Modifier.fillMaxWidth().padding(top = 8.dp)
        ) { Text(s.clearScans) }
        Text(
            s.clearScansNote,
            style = MaterialTheme.typography.bodySmall,
            modifier = Modifier.padding(top = 4.dp)
        )

        // v2.7: report do PDF (pre bežného človeka), CSV ostáva pre strojové spracovanie
        FxOutlinedButton(
            onClick = onExportPdf,
            modifier = Modifier.fillMaxWidth().padding(top = 16.dp)
        ) { Text(s.pdfButton) }
        Text(
            s.pdfNote,
            style = MaterialTheme.typography.bodySmall,
            modifier = Modifier.padding(top = 4.dp)
        )

        // v2.5: export do CSV
        FxOutlinedButton(
            onClick = onExport,
            modifier = Modifier.fillMaxWidth().padding(top = 16.dp)
        ) { Text(s.exportCsv) }
        Text(
            s.exportNote,
            style = MaterialTheme.typography.bodySmall,
            modifier = Modifier.padding(top = 4.dp)
        )

        // v2.9: novinky s robotom
        FxOutlinedButton(
            onClick = { NewsPreview.open = true },
            modifier = Modifier.fillMaxWidth().padding(top = 16.dp)
        ) { Text(s.newsButton) }

        FxOutlinedButton(
            onClick = onShowIntro,
            modifier = Modifier.fillMaxWidth().padding(top = 16.dp)
        ) { Text(s.showIntro) }

        if (justCleared) {
            Text(
                s.cleared,
                style = MaterialTheme.typography.bodyMedium,
                modifier = Modifier.padding(top = 12.dp)
            )
        }

        // ── Súkromné DNS (v1.5) ──
        // Stav sa číta cez verejné API Androidu (LinkProperties). Potrebuje len
        // bežné povolenie ACCESS_NETWORK_STATE — appka sa k sieti NEpripája.
        // Na Androide 8 Súkromné DNS neexistuje, sekcia sa vtedy neukáže.
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            var recheck by remember { mutableIntStateOf(0) }
            var copiedKey by remember { mutableStateOf<String?>(null) }
            val dnsStatus = remember(recheck, s) { privateDnsText(context, s) }
            Text(
                s.dnsTitle,
                style = MaterialTheme.typography.labelMedium,
                modifier = Modifier
                    .padding(top = 24.dp, bottom = 6.dp)
                    .onGloballyPositioned { dnsY = it.positionInParent().y.toInt() }
            )
            Text(dnsStatus, style = MaterialTheme.typography.bodyMedium)
            Text(
                s.dnsSearch,
                style = MaterialTheme.typography.bodySmall,
                modifier = Modifier.padding(top = 8.dp)
            )
            Text(
                s.dnsGuide,
                style = MaterialTheme.typography.bodySmall,
                modifier = Modifier.padding(top = 4.dp)
            )
            CommandLine("", DNS_HOST, s, copiedKey) { copiedKey = it }
            Text(
                s.dnsTradeoff,
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.padding(top = 4.dp)
            )
            Row {
                FxTextButton(onClick = {
                    runCatching {
                        context.startActivity(Intent(AndroidSettings.ACTION_WIRELESS_SETTINGS))
                    }
                }) { Text(s.dnsOpen) }
                FxTextButton(onClick = { recheck++ }) { Text(s.dnsRecheck) }
            }
        }

        // Číslo verzie sa číta z nainštalovaného balíka, nie z konštanty v kóde —
        // tým vždy sedí s tým, čo je naozaj v telefóne (aj s príponou -debug).
        // Zámerne bez prekladu: „v1.2" je zrozumiteľné vo všetkých jazykoch.
        val version = remember {
            runCatching {
                context.packageManager.getPackageInfo(context.packageName, 0).versionName
            }.getOrNull()
        }

        Text(
            s.aboutTitle,
            style = MaterialTheme.typography.labelMedium,
            modifier = Modifier.padding(top = 28.dp, bottom = 6.dp)
        )
        Text(s.aboutText, style = MaterialTheme.typography.bodySmall)

        Text(
            text = s.privacyPolicy,
            style = MaterialTheme.typography.bodyMedium,
            color = LINK,
            textDecoration = TextDecoration.Underline,
            modifier = Modifier
                .padding(top = 14.dp)
                .clickable { open("https://plainkit.app/audit") }
        )

        // Nahlásenie nesprávneho nálezu. Do adresy ide LEN verzia appky —
        // nie model telefónu ani zoznam aplikácií: prehliadač adresu odošle
        // GitHubu hneď pri otvorení, ešte skôr, než sa človek rozhodne niečo
        // odoslať. Ostatné dopíše sám, ak chce.
        Text(
            text = s.reportLink,
            style = MaterialTheme.typography.bodyMedium,
            color = LINK,
            textDecoration = TextDecoration.Underline,
            modifier = Modifier
                .padding(top = 12.dp)
                .clickable {
                    // Titulok jednotne po anglicky — hlásenia prídu zo 6 jazykov, takto sa dajú triediť.
                    val title = android.net.Uri.encode("Incorrect finding (v${version ?: "?"})")
                    open("https://github.com/Zelitte/plainkit-audit/issues/new?title=$title")
                }
        )
        Text(
            s.reportNote,
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )

        Text(
            text = s.partOf,
            style = MaterialTheme.typography.bodyMedium,
            color = LINK.copy(alpha = alpha),
            textDecoration = TextDecoration.Underline,
            modifier = Modifier
                .padding(top = 12.dp)
                .clickable { open("https://plainkit.app") }
        )

        // v1.7, len debug build: počty z rozhraní mimoriadnych schopností (x = rozhranie odmietlo)
        // a jednorazový prieskum, koľko appiek je zabalených „packerom" (zašifrovaný kód).
        // v1.8.1: aj v r8test builde (optimalizovaný ako release) — meranie rýchlosti štartu
        if ((context.applicationInfo.flags and android.content.pm.ApplicationInfo.FLAG_DEBUGGABLE) != 0 ||
            context.packageName.endsWith(".r8")) {
            var packed by remember { mutableStateOf("") }
            Text(
                text = "caps: " + AppCache.capsDebug + "\n" + LoadTiming.report(),
                fontSize = 11.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.padding(top = 12.dp)
            )
            FxTextButton(onClick = {
                packed = "…"
                Thread { packed = debugPackedReport(AppCache.apps ?: emptyList()) }.start()
            }) { Text("debug: hľadať zašifrované appky", fontSize = 12.sp) }
            // v2.0 prieskum: cieľový Android, dlho neaktualizované, najčastejšie trackery
            FxTextButton(onClick = {
                packed = "…"
                Thread {
                    packed = debugSurveyReport(AppCache.apps ?: emptyList(), HashMap(AppCache.scanned))
                }.start()
            }) { Text("debug: prieskum v2.0", fontSize = 12.sp) }
            // v2.8 pokus (14. 12.): dá sa prečítať bezdrôtové ladenie? + kto má WRITE_SECURE_SETTINGS
            FxTextButton(onClick = {
                packed = "…"
                Thread { packed = debugWirelessReport(context) }.start()
            }) { Text("debug: bezdrôtové ladenie", fontSize = 12.sp) }
            // v2.10 pokus (18. 12.): predvolené appky (aj asistent) + znaky predinštalovaných appiek
            FxTextButton(onClick = {
                packed = "…"
                Thread { packed = debugDefaultsReport(context) }.start()
            }) { Text("debug: predvolené a predinštalované", fontSize = 12.sp) }
            FxTextButton(onClick = { HolidayPreview.request = Holiday.TREE }) { Text("debug: stromček", fontSize = 12.sp) }
            FxTextButton(onClick = { HolidayPreview.request = Holiday.FIREWORKS }) { Text("debug: ohňostroj", fontSize = 12.sp) }
            if (packed.isNotEmpty()) {
                androidx.compose.foundation.text.selection.SelectionContainer {
                    Text(packed, fontSize = 11.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
        }

        // v2.6: odtlačok podpisu tejto kópie — na porovnanie s plainkit.app/audit
        // (verzia z Google Play má iný podpis — Play App Signing; obe sú na webe)
        val ownSha = remember { ownCertSha(context) }
        if (ownSha != null) {
            Text(
                s.certTitle,
                style = MaterialTheme.typography.labelMedium,
                modifier = Modifier.padding(top = 24.dp, bottom = 6.dp)
            )
            Text(s.certNote, style = MaterialTheme.typography.bodySmall)
            androidx.compose.foundation.text.selection.SelectionContainer {
                Text(
                    groupHex(ownSha),
                    fontFamily = androidx.compose.ui.text.font.FontFamily.Monospace,
                    fontSize = 12.sp,
                    modifier = Modifier.padding(top = 6.dp)
                )
            }
        }

        if (version != null) {
            Text(
                text = "v$version",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.padding(top = 20.dp, bottom = 28.dp)
            )
        } else {
            Spacer(Modifier.height(28.dp))
        }
    }
}

@Composable
private fun LangChip(label: String, selected: Boolean, modifier: Modifier, onClick: () -> Unit) {
    if (selected) {
        FxButton(onClick = onClick, modifier = modifier) {
            Text(label, maxLines = 1, overflow = TextOverflow.Ellipsis)
        }
    } else {
        FxOutlinedButton(onClick = onClick, modifier = modifier) {
            Text(label, maxLines = 1, overflow = TextOverflow.Ellipsis)
        }
    }
}

private const val DNS_HOST = "dns.adguard-dns.com"

/** v2.6: je Súkromné DNS práve aktívne? null = nedá sa zistiť (Android < 9, bez siete). */
internal fun privateDnsActive(context: Context): Boolean? {
    if (Build.VERSION.SDK_INT < Build.VERSION_CODES.P) return null
    return runCatching {
        val cm = context.getSystemService(ConnectivityManager::class.java) ?: return null
        val net = cm.activeNetwork ?: return null
        cm.getLinkProperties(net)?.isPrivateDnsActive
    }.getOrNull()
}

/** Stav Súkromného DNS na aktívnej sieti (Android 9+). */
private fun privateDnsText(context: Context, s: S): String {
    if (Build.VERSION.SDK_INT < Build.VERSION_CODES.P) return s.dnsUnknown
    return runCatching {
        val cm = context.getSystemService(ConnectivityManager::class.java) ?: return s.dnsUnknown
        val net = cm.activeNetwork ?: return s.dnsUnknown
        val lp = cm.getLinkProperties(net) ?: return s.dnsUnknown
        val host = lp.privateDnsServerName
        when {
            lp.isPrivateDnsActive && !host.isNullOrBlank() -> s.dnsOn(host)
            lp.isPrivateDnsActive -> s.dnsAuto
            else -> s.dnsOff
        }
    }.getOrElse { s.dnsUnknown }
}

/**
 * Len na ladenie (v1.7): ktoré appky nesú knižnicu známeho „packera" — kód je
 * zašifrovaný a skener v ňom nič nenájde. Mená knižníc sú len kandidáti na
 * overenie, do appky ako tvrdenie zatiaľ NEJDÚ.
 */
private val PACKER_LIBS = listOf(
    "libjiagu", "libprotectClass", "libsecexe", "libsecmain", "libDexHelper", "libexec.so",
    "libshell", "libtup", "liblegu", "libnesec", "libbaiduprotect", "libSecShell", "libitsec", "libmobisec"
)

internal fun debugPackedReport(apps: List<AppEntry>): String {
    val hits = mutableListOf<String>()
    var noDex = 0
    // v1.9 prieskum: koľko appiek má kód mimo dex
    var rn = 0; var cordova = 0; var capacitor = 0; var flutter = 0
    // názvy appiek pre prieskum — z nich sa vyberú bundly na rozbor
    val jsApps = mutableListOf<String>()
    for (app in apps) {
        var dex = 0
        val libs = mutableSetOf<String>()
        var isRn = false; var isCordova = false; var isCap = false; var isFlutter = false
        for (path in app.apkPaths) {
            try {
                java.util.zip.ZipFile(path).use { zip ->
                    for (e in zip.entries()) {
                        val n = e.name
                        if (n.startsWith("classes") && n.endsWith(".dex")) dex++
                        if (n.startsWith("assets/") && n.endsWith(".android.bundle")) isRn = true
                        if (n == "assets/www/cordova.js") isCordova = true
                        if (n == "assets/capacitor.config.json") isCap = true
                        if (n.endsWith("/libflutter.so")) isFlutter = true
                        if (n.startsWith("lib/") || n.startsWith("assets/")) {
                            val base = n.substringAfterLast('/')
                            PACKER_LIBS.firstOrNull { base.startsWith(it) }?.let { libs.add(base) }
                        }
                    }
                }
            } catch (e: Exception) { }
        }
        if (dex == 0) noDex++
        if (isRn) rn++; if (isCordova) cordova++; if (isCap) capacitor++; if (isFlutter) flutter++
        val kinds = listOfNotNull(
            "RN".takeIf { isRn }, "Cordova".takeIf { isCordova },
            "Capacitor".takeIf { isCap }, "Flutter".takeIf { isFlutter })
        if (kinds.isNotEmpty()) jsApps.add("${kinds.joinToString("+")}: ${app.label} (${app.packageName})")
        if (libs.isNotEmpty()) hits.add("${app.label} (${app.packageName}): ${libs.joinToString()}")
    }
    return "appky: ${apps.size}, bez dex: $noDex, packer: ${hits.size}\n" +
        "React Native: $rn, Cordova: $cordova, Capacitor: $capacitor, Flutter: $flutter\n" +
        jsApps.sorted().joinToString("\n") + (if (jsApps.isNotEmpty()) "\n" else "") +
        hits.joinToString("\n")
}

/**
 * v2.0, len debug: podklady pre tri nové funkcie — overiť na reálnych telefónoch skôr,
 * než vznikne tvrdenie v appke. (1) rozdelenie targetSdk, (2) appky neaktualizované
 * dlhšie ako 2 roky s udeleným citlivým prístupom, (3) najčastejšie trackery zo skenov.
 */
internal fun debugSurveyReport(apps: List<AppEntry>, scanned: Map<String, List<Tracker>>): String {
    val sb = StringBuilder()
    fun sensitiveGranted(a: AppEntry): List<String> {
        val out = mutableListOf<String>()
        for (g in SENSITIVE) {
            if (g.permissions.any { it in a.granted && !isUnusedHere(it, a.targetSdk) })
                out += g.permissions.first().substringAfterLast('.')
        }
        val files = "android.permission.MANAGE_EXTERNAL_STORAGE"
        if (files in a.granted && files in a.specialKnown) out += "ALL_FILES"
        if (a.caps.isNotEmpty()) out += a.caps.joinToString("+")
        return out
    }
    for ((title, list) in listOf("BEŽNÉ" to apps.filter { !it.isSystem }, "SYSTÉMOVÉ" to apps.filter { it.isSystem })) {
        val hist = list.groupingBy { it.targetSdk }.eachCount().toSortedMap()
        sb.append("targetSdk $title (${list.size}): ")
            .append(hist.entries.joinToString(" ") { "${it.key}:${it.value}" }).append("\n")
    }
    val old = apps.filter { !it.isSystem && it.targetSdk in 1..28 }.sortedBy { it.targetSdk }
    sb.append("bežné s targetSdk < 29: ${old.size}\n")
    old.forEach { sb.append("  ${it.targetSdk} ${it.label} (${it.packageName}) ${sensitiveGranted(it).joinToString(",")}\n") }

    val now = System.currentTimeMillis()
    val twoYears = 2L * 365 * 24 * 3600 * 1000
    fun years(a: AppEntry) = "%.1f".format((now - a.lastUpdate) / (365.0 * 24 * 3600 * 1000))
    val stale = apps.filter { it.lastUpdate > 0 && now - it.lastUpdate > twoYears }
    val staleUser = stale.filter { !it.isSystem }
    sb.append("neaktualizované > 2 roky: bežné ${staleUser.size}, systémové ${stale.size - staleUser.size}\n")
    staleUser.sortedBy { it.lastUpdate }.forEach {
        sb.append("  ${years(it)} r. ${it.label} (${it.packageName}) ${sensitiveGranted(it).joinToString(",")}\n")
    }
    val staleSysSens = stale.filter { it.isSystem && sensitiveGranted(it).isNotEmpty() }
    sb.append("  systémové > 2 roky s citlivým prístupom: ${staleSysSens.size}\n")
    staleSysSens.take(10).forEach { sb.append("    ${years(it)} r. ${it.label} (${it.packageName})\n") }

    val freq = HashMap<String, Int>()
    scanned.values.forEach { l -> l.map { it.name }.toSet().forEach { freq[it] = (freq[it] ?: 0) + 1 } }
    sb.append("trackery (oskenované appky: ${scanned.size}, rôznych trackerov: ${freq.size}):\n")
    freq.entries.sortedByDescending { it.value }.forEach { sb.append("  ${it.value}× ${it.key}\n") }
    return sb.toString()
}


/** v2.8 pokus: čo appka smie prečítať o ladení a kto má udelené WRITE_SECURE_SETTINGS. Len debug. */
private fun debugWirelessReport(ctx: android.content.Context): String {
    val cr = ctx.contentResolver
    fun g(key: String): String = runCatching {
        android.provider.Settings.Global.getString(cr, key) ?: "null"
    }.fold({ it }, { "CHYBA ${it.javaClass.simpleName}: ${it.message}" })
    val sb = StringBuilder()
    sb.append("Android ${android.os.Build.VERSION.RELEASE} (API ${android.os.Build.VERSION.SDK_INT})\n")
    sb.append("adb_wifi_enabled = ${g("adb_wifi_enabled")}\n")
    sb.append("adb_enabled = ${g("adb_enabled")}\n")
    sb.append("development_settings_enabled = ${g("development_settings_enabled")}\n")
    val pm = ctx.packageManager
    val wss = runCatching {
        pm.getInstalledPackages(android.content.pm.PackageManager.GET_PERMISSIONS).filter { pi ->
            val perms = pi.requestedPermissions ?: return@filter false
            val flags = pi.requestedPermissionsFlags ?: return@filter false
            perms.indices.any { i ->
                perms[i] == "android.permission.WRITE_SECURE_SETTINGS" &&
                    (flags[i] and android.content.pm.PackageInfo.REQUESTED_PERMISSION_GRANTED) != 0
            }
        }.map { pi ->
            val sys = (pi.applicationInfo?.flags ?: 0) and android.content.pm.ApplicationInfo.FLAG_SYSTEM != 0
            (if (sys) "[sys] " else "[APP] ") + pi.packageName
        }.sorted()
    }.getOrElse { listOf("CHYBA ${it.message}") }
    sb.append("WRITE_SECURE_SETTINGS udelené: ${wss.size}\n")
    wss.filter { it.startsWith("[APP]") }.forEach { sb.append("  $it\n") }
    sb.append("  (+ systémových: ${wss.count { it.startsWith("[sys]") }})")
    return sb.toString()
}


/** v2.10 pokus: kto drží predvolené úlohy a podľa čoho spoznať predinštalované appky. Len debug. */
@Suppress("DEPRECATION")
private fun debugDefaultsReport(ctx: android.content.Context): String {
    val cr = ctx.contentResolver
    val pm = ctx.packageManager
    val sb = StringBuilder()
    fun line(k: String, v: () -> Any?) {
        val r = runCatching { v()?.toString() ?: "null" }.fold({ it }, { "CHYBA ${it.javaClass.simpleName}: ${it.message}" })
        sb.append("$k = $r\n")
    }
    sb.append("Android ${android.os.Build.VERSION.RELEASE} (API ${android.os.Build.VERSION.SDK_INT}) ${android.os.Build.MANUFACTURER}\n")
    sb.append("— PREDVOLENÉ —\n")
    line("browser") {
        pm.resolveActivity(
            android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse("https://example.com")),
            android.content.pm.PackageManager.MATCH_DEFAULT_ONLY
        )?.activityInfo?.packageName
    }
    line("sms") { android.provider.Telephony.Sms.getDefaultSmsPackage(ctx) }
    line("dialer") { ctx.getSystemService(android.telecom.TelecomManager::class.java)?.defaultDialerPackage }
    line("home") {
        pm.resolveActivity(
            android.content.Intent(android.content.Intent.ACTION_MAIN).addCategory(android.content.Intent.CATEGORY_HOME),
            android.content.pm.PackageManager.MATCH_DEFAULT_ONLY
        )?.activityInfo?.packageName
    }
    line("ime") { android.provider.Settings.Secure.getString(cr, android.provider.Settings.Secure.DEFAULT_INPUT_METHOD) }
    line("assistant") { android.provider.Settings.Secure.getString(cr, "assistant") }
    line("voice_interaction_service") { android.provider.Settings.Secure.getString(cr, "voice_interaction_service") }
    line("voice_recognition_service") { android.provider.Settings.Secure.getString(cr, "voice_recognition_service") }
    line("assist intent") {
        pm.resolveActivity(android.content.Intent(android.content.Intent.ACTION_ASSIST), android.content.pm.PackageManager.MATCH_DEFAULT_ONLY)
            ?.activityInfo?.packageName
    }
    sb.append("— NESYSTÉMOVÉ APPKY —\n")
    sb.append("balík | inštalátor | init | orig | UPD | FACTORY | sigSYS | Δh od systému (v2.13) | priečinok\n")
    val sysT = systemInstallTime(pm)
    sb.append("systém nainštalovaný: ${java.util.Date(sysT)}\n")
    val sys = runCatching { signerShas(pm, "android").toSet() }.getOrDefault(emptySet())
    val apps = runCatching { pm.getInstalledApplications(0) }.getOrDefault(emptyList())
        .filter { it.flags and android.content.pm.ApplicationInfo.FLAG_SYSTEM == 0 }
        .sortedBy { it.packageName }
    for (a in apps) {
        val pkg = a.packageName
        var inst: String? = null; var init: String? = null; var orig: String? = null
        runCatching {
            if (android.os.Build.VERSION.SDK_INT >= 30) {
                val i = pm.getInstallSourceInfo(pkg)
                inst = i.installingPackageName; init = i.initiatingPackageName; orig = i.originatingPackageName
            } else inst = pm.getInstallerPackageName(pkg)
        }
        val upd = a.flags and android.content.pm.ApplicationInfo.FLAG_UPDATED_SYSTEM_APP != 0
        val factory = runCatching {
            pm.getPackageInfo(pkg, 0x00200000 /* MATCH_FACTORY_ONLY, skrytá konštanta */); true
        }.getOrDefault(false)
        val sigSys = runCatching { signerShas(pm, pkg).any { it in sys } }.getOrDefault(false)
        val dir = a.sourceDir?.split('/')?.take(3)?.joinToString("/") ?: "?"
        val dh = runCatching { (pm.getPackageInfo(pkg, 0).firstInstallTime - sysT) / 3_600_000 }.getOrDefault(-1L)
        fun sh(x: String?) = x?.substringAfterLast('.') ?: "-"
        sb.append("$pkg | ${sh(inst)} | ${sh(init)} | ${sh(orig)} | ${if (upd) "U" else "-"} | ${if (factory) "F" else "-"} | ${if (sigSys) "S" else "-"} | $dh | $dir\n")
    }
    sb.append("spolu ${apps.size}")
    return sb.toString()
}
