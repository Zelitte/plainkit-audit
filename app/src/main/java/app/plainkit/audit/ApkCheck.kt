package app.plainkit.audit

import android.content.Context
import android.content.Intent
import android.content.pm.ApplicationInfo
import android.content.pm.PackageInfo
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.systemBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.LocalContentColor
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.coroutines.currentCoroutineContext
import kotlinx.coroutines.ensureActive
import java.io.File

/*
 * v2.11: kontrola súboru APK PRED inštaláciou (návrh Muse 18. 12., Zdenko: „kontrola pred inštaláciou").
 * Súbor si vyberieš v systémovom okne (bez povolenia) alebo ho do auditu pošleš cez „Otvoriť v / Zdieľať".
 * Audit ho skopíruje do vlastnej dočasnej pamäte, prečíta (PackageManager.getPackageArchiveInfo + DEX)
 * a kópiu po zatvorení zmaže. Nič sa neodosiela, nič sa neinštaluje. Nikdy netvrdí „bezpečné".
 */

/** Súbor čakajúci na kontrolu (z výberu súboru alebo z „Otvoriť v / Zdieľať"). */
object ApkCheckState { var uri by mutableStateOf<Uri?>(null) }

private const val APK_MIME = "application/vnd.android.package-archive"
private const val CHECK_FILE = "apkcheck.apk" // do v2.12 spoločný súbor; v2.13 len upratanie
private const val CHECK_DIR = "apkcheck"
/** v2.13 (Muse 24. 12.): strop kopírovania — nekonečný stream cez „Zdieľať" by zaplnil úložisko. */
private const val MAX_APK_BYTES = 1L shl 30 // 1 GiB

/** Z intentu „Otvoriť v" (VIEW) alebo „Zdieľať" (SEND) vytiahne URI súboru APK. */
@Suppress("DEPRECATION")
internal fun apkUriFrom(intent: Intent?): Uri? = when (intent?.action) {
    Intent.ACTION_VIEW -> intent.data
    Intent.ACTION_SEND ->
        if (Build.VERSION.SDK_INT >= 33) intent.getParcelableExtra(Intent.EXTRA_STREAM, Uri::class.java)
        else intent.getParcelableExtra(Intent.EXTRA_STREAM)
    else -> null
}

internal enum class SigNote { NONE, TEST, LEAKED, DEBUG }

internal class ApkReport(
    val label: String,
    val pkg: String,
    val version: String,
    val sha: String?,
    val sigNote: SigNote,
    /** Nainštalovaná appka s tým istým balíkom: meno a či má rovnaký podpis. */
    val installedLabel: String?,
    /** true = ten istý kľúč, false = iný kľúč, null = nepodarilo sa porovnať (v2.13). */
    val installedSameSigner: Boolean?,
    /** Meno systémovej appky, za ktorú by sa súbor mohol vydávať. */
    val twinOf: String?,
    val a11y: Boolean,
    val notif: Boolean,
    val ime: Boolean,
    val admin: Boolean,
    val installs: Boolean,
    val overlay: Boolean,
    val sms: Boolean,
    val sensitiveGroups: List<String>,
    val trackers: List<Tracker>?,
    val codeReadable: Boolean
)

/**
 * v2.13 (Muse 24. 12.): každá kontrola má vlastný dočasný súbor, ktorý sa zmaže hneď po analýze.
 * Do v2.12 išlo všetko do jedného `apkcheck.apk` — zatvorenie okna počas kopírovania a hneď ďalšia
 * kontrola mohli zapisovať do toho istého súboru (podpis z jedného, trackery z druhého).
 */
private suspend fun analyze(ctx: Context, uri: Uri, s: S): ApkReport? {
    val dir = File(ctx.cacheDir, CHECK_DIR).apply { mkdirs() }
    runCatching { File(ctx.cacheDir, CHECK_FILE).delete() }
    // zvyšky po zabitom procese (staršie ako 10 min — bežiacu kontrolu nechať tak)
    runCatching {
        val old = System.currentTimeMillis() - 10 * 60 * 1000
        dir.listFiles()?.forEach { if (it.lastModified() < old) it.delete() }
    }
    val file = runCatching { File.createTempFile("check", ".apk", dir) }.getOrNull() ?: return null
    try {
        val ok = runCatching {
            ctx.contentResolver.openInputStream(uri)?.use { input ->
                file.outputStream().use { out ->
                    val buf = ByteArray(64 * 1024)
                    var total = 0L
                    while (true) {
                        currentCoroutineContext().ensureActive() // zatvorené okno = koniec kopírovania
                        val n = input.read(buf)
                        if (n < 0) break
                        total += n
                        if (total > MAX_APK_BYTES) return@use false
                        out.write(buf, 0, n)
                    }
                    true
                }
            } ?: false
        }.getOrDefault(false)
        if (!ok) return null
        currentCoroutineContext().ensureActive()
        return analyzeFile(ctx, file, s)
    } finally {
        runCatching { file.delete() }
    }
}

@Suppress("DEPRECATION")
private fun analyzeFile(ctx: Context, file: File, s: S): ApkReport? {
    val pm = ctx.packageManager

    val flags = PackageManager.GET_PERMISSIONS or PackageManager.GET_SERVICES or
        PackageManager.GET_RECEIVERS or
        (if (Build.VERSION.SDK_INT >= 28) PackageManager.GET_SIGNING_CERTIFICATES else PackageManager.GET_SIGNATURES)
    val pi: PackageInfo = runCatching { pm.getPackageArchiveInfo(file.path, flags) }.getOrNull() ?: return null
    val ai = pi.applicationInfo ?: return null
    ai.sourceDir = file.path
    ai.publicSourceDir = file.path
    // v2.13: názov zo súboru čistiť (nový riadok by vložil do výsledku falošný riadok)
    val label = LabelCache.clean(runCatching { ai.loadLabel(pm).toString() }.getOrDefault(pi.packageName))

    // podpis súboru
    val certs: List<ByteArray> = runCatching {
        if (Build.VERSION.SDK_INT >= 28) {
            val si = pi.signingInfo
            val list = if (si == null) emptyList()
                else if (si.hasMultipleSigners()) si.apkContentsSigners?.toList().orEmpty()
                else listOfNotNull(si.signingCertificateHistory?.lastOrNull())
            list.map { it.toByteArray() }
        } else pi.signatures?.map { it.toByteArray() }.orEmpty()
    }.getOrDefault(emptyList())
    val shas = certs.map { sha256Hex(it) }
    // v2.11 (ChatGPT 21. 12.): rotácia kľúča — Android prijme aktualizáciu, ak je súčasný kľúč
    // nainštalovanej appky v histórii podpisov súboru (proof-of-rotation). Preto porovnávame s históriou.
    val lineage: Set<String> = runCatching {
        if (Build.VERSION.SDK_INT >= 28) pi.signingInfo?.signingCertificateHistory
            ?.map { sha256Hex(it.toByteArray()) }?.toSet().orEmpty() else emptySet()
    }.getOrDefault(emptySet()) + shas
    val sigNote = when {
        shas.any { keyKind(it) == KeyKind.TEST } -> SigNote.TEST
        shas.any { keyKind(it) == KeyKind.LEAKED } -> SigNote.LEAKED
        certs.any { isDebugCert(it) } -> SigNote.DEBUG
        else -> SigNote.NONE
    }

    // už nainštalovaná appka s tým istým balíkom
    val installed = runCatching { pm.getApplicationInfo(pi.packageName, 0) }.getOrNull()
    val installedLabel = installed?.let { LabelCache.clean(runCatching { it.loadLabel(pm).toString() }.getOrDefault(pi.packageName)) }
    // v2.13 (Muse): keď podpis súboru alebo nainštalovanej appky nevieme prečítať, nevieme porovnať
    // (null) — nie „iný kľúč".
    val installedSame: Boolean? = if (installed == null) null else {
        val cur = signerShas(pm, pi.packageName)
        if (shas.isEmpty() || cur.isEmpty()) null else lineage.containsAll(cur)
    }

    // menovec systémovej appky (iný balík, rovnaký názov bez ohľadu na veľkosť písmen)
    val twinOf = if (installed != null) null else runCatching {
        pm.getInstalledApplications(0)
            .filter { it.flags and ApplicationInfo.FLAG_SYSTEM != 0 && it.packageName != pi.packageName }
            .firstOrNull { runCatching { it.loadLabel(pm).toString() }.getOrNull()?.equals(label, ignoreCase = true) == true }
            ?.let { it.loadLabel(pm).toString() }
    }.getOrNull()

    val perms = pi.requestedPermissions?.toList().orEmpty()
    fun svc(p: String) = pi.services?.any { it.permission == p } == true
    val a11y = svc("android.permission.BIND_ACCESSIBILITY_SERVICE")
    val notif = svc("android.permission.BIND_NOTIFICATION_LISTENER_SERVICE")
    val ime = svc("android.permission.BIND_INPUT_METHOD")
    val admin = pi.receivers?.any { it.permission == "android.permission.BIND_DEVICE_ADMIN" } == true
    val installs = "android.permission.REQUEST_INSTALL_PACKAGES" in perms
    val overlay = "android.permission.SYSTEM_ALERT_WINDOW" in perms
    val sms = perms.any { it == "android.permission.READ_SMS" || it == "android.permission.RECEIVE_SMS" }
    val groups = SENSITIVE.filter { g -> perms.any { it in g.permissions } }.map { it.label(s) }

    var dex = false
    val trackers = scanApkFile(file.path) { d, _ -> dex = d }

    return ApkReport(
        label, pi.packageName, LabelCache.clean(pi.versionName ?: ""), shas.firstOrNull(), sigNote,
        installedLabel, installedSame, twinOf, a11y, notif, ime, admin, installs, overlay, sms,
        groups, trackers, dex
    )
}

/** Riadok na hlavnej obrazovke pod tipom — otvorí systémové okno na výber súboru. */
@Composable
internal fun rememberApkPicker(): () -> Unit {
    // v2.12: výber súboru drží obrazovka, nie riadok — riadok je v posúvanom zozname
    // a pri odrolovaní by sa s ním zrušil aj registrovaný launcher.
    val pick = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) ApkCheckState.uri = uri
    }
    return { runCatching { pick.launch(arrayOf(APK_MIME, "application/octet-stream")) } }
}

@Composable
internal fun ApkCheckRow(s: S, modifier: Modifier = Modifier, onPick: () -> Unit) {
    val accent = MaterialTheme.colorScheme.primary
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(10.dp))
            .border(1.dp, accent.copy(alpha = 0.33f), RoundedCornerShape(10.dp))
            .clickable { onPick() }
            .padding(horizontal = 12.dp, vertical = 9.dp)
    ) {
        Text("📦", fontSize = 16.sp)
        Column(modifier = Modifier.weight(1f).padding(start = 10.dp)) {
            Text(s.apkButton.uppercase(), fontFamily = FontFamily.Monospace, fontSize = 11.sp, color = accent)
            Text(s.apkButtonSub, fontSize = 13.sp)
        }
        Text("▸", color = accent, fontSize = 16.sp, modifier = Modifier.padding(start = 8.dp))
    }
}

/** Celoobrazovkové okno s výsledkom; zobrazí sa, keď ApkCheckState.uri nie je null. */
@Composable
internal fun ApkCheckOverlay(s: S) {
    val uri = ApkCheckState.uri ?: return
    val ctx = LocalContext.current
    var report by remember(uri) { mutableStateOf<ApkReport?>(null) }
    var failed by remember(uri) { mutableStateOf(false) }
    LaunchedEffect(uri) {
        val r = withContext(Dispatchers.IO) { runCatching { analyze(ctx, uri, s) }.getOrNull() }
        if (r == null) failed = true else report = r
    }
    val close: () -> Unit = { ApkCheckState.uri = null }
    val muted = MaterialTheme.colorScheme.onSurfaceVariant
    Dialog(onDismissRequest = close, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        // Dialog nemá Surface → bez toho by bol text čierny na tmavom pozadí (Redmi 21. 12.)
        CompositionLocalProvider(LocalContentColor provides MaterialTheme.colorScheme.onSurface) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .background(Color(0xFF0A0F14))
                .systemBarsPadding()
                .verticalScroll(rememberScrollState())
                .padding(16.dp)
        ) {
            Text(s.apkTitle.uppercase(), fontFamily = FontFamily.Monospace, fontSize = 12.sp,
                color = MaterialTheme.colorScheme.primary)
            Text(s.apkNote, style = MaterialTheme.typography.bodySmall, color = muted,
                modifier = Modifier.padding(top = 6.dp, bottom = 12.dp))
            val r = report
            when {
                failed -> Text(s.apkError, color = levelColor(Level.WARN))
                r == null -> Text(s.apkReading, color = muted)
                else -> ApkReportView(s, r)
            }
            FxTextButton(onClick = close, modifier = Modifier.padding(top = 16.dp)) { Text(s.tipClose) }
        }
        }
    }
}

@Composable
private fun Finding(level: Level, text: String) {
    Row(modifier = Modifier.padding(vertical = 4.dp)) {
        Text("●  ", color = levelColor(level), fontSize = 14.sp)
        Text(text, style = MaterialTheme.typography.bodyMedium)
    }
}

@Composable
private fun Section(title: String) {
    Text(title.uppercase(), fontFamily = FontFamily.Monospace, fontSize = 11.sp,
        color = MaterialTheme.colorScheme.primary, modifier = Modifier.padding(top = 14.dp, bottom = 2.dp))
}

@Composable
private fun ApkReportView(s: S, r: ApkReport) {
    val muted = MaterialTheme.colorScheme.onSurfaceVariant
    Text(r.label, style = MaterialTheme.typography.titleMedium)
    Text(r.pkg, fontFamily = FontFamily.Monospace, fontSize = 12.sp, color = muted)
    if (r.version.isNotEmpty()) Text(s.apkVersion(r.version), fontSize = 12.sp, color = muted)

    Section(s.apkSigTitle)
    when (r.sigNote) {
        SigNote.TEST -> Finding(Level.ALERT, s.apkSigTest)
        SigNote.LEAKED -> Finding(Level.ALERT, s.apkSigLeaked)
        SigNote.DEBUG -> Finding(Level.WARN, s.apkSigDebug)
        SigNote.NONE -> {}
    }
    if (r.installedLabel != null) {
        when (r.installedSameSigner) {
            true -> Finding(Level.OK, s.apkSigSame(r.installedLabel))
            false -> Finding(Level.ALERT, s.apkSigOther(r.installedLabel))
            null -> Finding(Level.INFO, s.apkSigUnknown(r.installedLabel))
        }
    }
    if (r.twinOf != null) Finding(Level.ALERT, s.apkTwin(r.twinOf))
    r.sha?.let { Text(groupHex(it), fontFamily = FontFamily.Monospace, fontSize = 11.sp, color = muted,
        modifier = Modifier.padding(top = 4.dp)) }

    Section(s.apkCapTitle)
    if (r.a11y && (r.overlay || r.sms)) Finding(Level.ALERT, s.apkCombo)
    if (r.a11y) Finding(Level.WARN, s.apkA11y)
    if (r.notif) Finding(Level.WARN, s.apkNotif)
    if (r.ime) Finding(Level.WARN, s.apkIme)
    if (r.admin) Finding(Level.WARN, s.apkAdmin)
    if (r.installs) Finding(Level.INFO, s.apkInstall)
    if (r.overlay) Finding(Level.INFO, s.apkOverlay)
    if (r.sensitiveGroups.isEmpty()) Finding(Level.OK, s.apkPermsNone)
    else Finding(Level.INFO, s.apkPerms(r.sensitiveGroups.joinToString(", ")))

    Section(s.apkTrackersTitle)
    val t = r.trackers
    when {
        !r.codeReadable || t == null -> Finding(Level.INFO, s.apkNoCode)
        t.isEmpty() -> Finding(Level.OK, s.apkTrackersNone)
        else -> Finding(
            if (t.any { it.kind == TrackerKind.ADS }) Level.WARN else Level.INFO,
            s.apkTrackers(t.joinToString(", ") { it.name })
        )
    }
}
