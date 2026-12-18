package app.plainkit.audit

import android.content.Context
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import android.graphics.Typeface
import android.graphics.pdf.PdfDocument
import android.os.Build
import android.text.StaticLayout
import android.text.TextPaint
import java.io.OutputStream
import java.text.DateFormat
import java.util.Date
import java.util.Locale

/*
 * v2.7: report do PDF (rozhodnuté 12. 12. 2026, variant A — súhrn na 1 až 3 strany).
 * Vstavaný PdfDocument, žiadna knižnica, žiadne povolenie; súbor vyberie používateľ
 * v systémovom okne „Uložiť ako" a nič sa neodosiela.
 * Obsah: Kontrola telefónu, „Môže ma niekto sledovať?" (len nesystémové appky), oskenované
 * appky so stavom POZOR / VŠIMNI SI s dôvodom, „Čo s tým", súhrn, QR a odtlačok podpisu.
 * Čestnosť: odtlačok je len informácia — PDF sa dá upraviť, report teda nie je „overený".
 * Úplný zoznam všetkých appiek sa zámerne NEdáva (desiatky strán a zbytočne veľa údajov).
 */

private const val PAGE_W = 595   // A4 v bodoch (1/72 palca)
private const val PAGE_H = 842
private const val MARGIN = 44f
private const val FOOT = 26f

// Tlač: biely papier. Značková tyrkysová #00D4E8 je na bielom nečitateľná → tmavší odtieň na text.
private val C_TEXT = 0xFF1A1F24.toInt()
private val C_MUTED = 0xFF5F6B76.toInt()
private val C_ACCENT = 0xFF00838F.toInt()
private val C_DARK = 0xFF0A0F14.toInt()
private val C_ALERT = 0xFFC62828.toInt()
private val C_WARN = 0xFFD98A00.toInt()
private val C_OK = 0xFF2E9E62.toInt()
private val C_NOTE_BG = 0xFFFFF4DC.toInt()
private val C_RULE = 0xFFD5DADF.toInt()

private fun levelArgb(l: Level?) = when (l) {
    Level.ALERT -> C_ALERT
    Level.WARN -> C_WARN
    Level.INFO -> C_ACCENT
    Level.OK -> C_OK
    null -> C_RULE
}

/**
 * QR kód s adresou https://plainkit.app/audit (verzia 2, oprava chýb M, bez okraja).
 * Vygenerovaný vopred knižnicou qrcode (Python) a overený dekódovaním (OpenCV) 12. 12. 2026,
 * aby appka nepotrebovala knižnicu na QR. Adresa sa nemení.
 */
private val QR_ROWS = listOf(
    "1111111000000011001111111",
    "1000001010011101001000001",
    "1011101001011001001011101",
    "1011101001011010001011101",
    "1011101011101001101011101",
    "1000001001010101001000001",
    "1111111010101010101111111",
    "0000000001110101100000000",
    "1010101000000100000010010",
    "0100000110001110111000001",
    "0110011000011010010010111",
    "0100100010000101010100010",
    "0011101011111111111101011",
    "0001000001010000111001001",
    "1000111110001100001100111",
    "0110000001111110000010010",
    "1011011110100101111111000",
    "0000000010101101100011011",
    "1111111001000011101011011",
    "1000001001010110100011011",
    "1011101010111100111111000",
    "1011101001101111100111100",
    "1011101010101001000010001",
    "1000001001111111111011010",
    "1111111011001101111100011"
)

/** Údaje pre report — kópia stavu z hlavnej obrazovky (report sa kreslí mimo hlavného vlákna). */
internal class ReportData(
    val apps: List<AppEntry>,
    val scanned: Map<String, List<Tracker>>,
    val noCode: Set<String>,
    val jsCode: Set<String>,
    val unwired: Map<String, Set<String>>
)

private class PdfWriter(private val ctx: Context, private val footer: String) {
    val doc = PdfDocument()
    private var page: PdfDocument.Page? = null
    lateinit var canvas: Canvas
    var y = 0f
    private var pageNo = 0
    val left = MARGIN
    val width = PAGE_W - 2 * MARGIN
    private val bottom = PAGE_H - MARGIN - FOOT

    fun newPage() {
        finishPage()
        pageNo++
        val p = doc.startPage(PdfDocument.PageInfo.Builder(PAGE_W, PAGE_H, pageNo).create())
        page = p
        canvas = p.canvas
        y = MARGIN
    }

    fun finishPage() {
        val p = page ?: return
        val fp = paint(7.5f, C_MUTED)
        val base = PAGE_H - MARGIN + 6f
        canvas.drawLine(left, base - 12f, left + width, base - 12f, Paint().apply { color = C_RULE; strokeWidth = 0.5f })
        canvas.drawText(footer, left, base, fp)
        val n = pageNo.toString()
        canvas.drawText(n, left + width - fp.measureText(n), base, fp)
        doc.finishPage(p)
        page = null
    }

    /** Ak sa výška h nezmestí na zvyšok strany, začne novú. */
    fun ensure(h: Float) { if (y + h > bottom) newPage() }
    fun space(h: Float) { y += h }

    fun paint(size: Float, color: Int, bold: Boolean = false, mono: Boolean = false) =
        TextPaint(Paint.ANTI_ALIAS_FLAG).apply {
            textSize = size
            this.color = color
            typeface = Typeface.create(if (mono) Typeface.MONOSPACE else Typeface.DEFAULT,
                if (bold) Typeface.BOLD else Typeface.NORMAL)
        }

    fun layout(text: String, p: TextPaint, w: Float): StaticLayout =
        StaticLayout.Builder.obtain(text, 0, text.length, p, w.toInt().coerceAtLeast(10))
            .setLineSpacing(0f, 1.15f)
            .setIncludePad(false)
            .build()

    /** Odsek. Dlhý sa po riadkoch rozdelí na viac strán. */
    fun para(text: String, p: TextPaint, indent: Float = 0f, after: Float = 3f) {
        if (text.isBlank()) return
        val lay = layout(text, p, width - indent)
        var line = 0
        while (line < lay.lineCount) {
            val top = lay.getLineTop(line)
            if (y + (lay.getLineBottom(line) - top) > bottom) newPage()
            var last = line
            while (last + 1 < lay.lineCount && y + (lay.getLineBottom(last + 1) - top) <= bottom) last++
            canvas.save()
            canvas.translate(left + indent, y - top)
            canvas.clipRect(0f, top.toFloat(), lay.width.toFloat(), lay.getLineBottom(last).toFloat())
            lay.draw(canvas)
            canvas.restore()
            y += (lay.getLineBottom(last) - top).toFloat()
            line = last + 1
        }
        y += after
    }

    /** Riadok s farebnou bodkou (ako v appke). */
    fun dotPara(color: Int, text: String, p: TextPaint, after: Float = 5f) {
        val first = layout(text, p, width - 14f)
        ensure((first.getLineBottom(0) - first.getLineTop(0)).toFloat())
        val cy = y + (first.getLineBaseline(0) - first.getLineTop(0)) - p.textSize * 0.33f
        canvas.drawCircle(left + 4f, cy, 3.2f, Paint(Paint.ANTI_ALIAS_FLAG).apply { this.color = color })
        para(text, p, indent = 14f, after = after)
    }

    /** Nadpis sekcie; neostane osamotený na konci strany. */
    fun heading(text: String) {
        ensure(60f)
        space(8f)
        val p = paint(9.5f, C_ACCENT, bold = true, mono = true)
        y += p.textSize
        canvas.drawText(text.uppercase(), left, y, p)
        y += 4f
        canvas.drawLine(left, y, left + width, y, Paint().apply { color = C_RULE; strokeWidth = 0.6f })
        y += 8f
    }

    /** Rámček s pozadím okolo textu (upozornenie navrchu). */
    fun noteBox(text: String, p: TextPaint) {
        val pad = 7f
        val lay = layout(text, p, width - 2 * pad)
        val h = lay.height + 2 * pad
        ensure(h)
        canvas.drawRoundRect(RectF(left, y, left + width, y + h), 4f, 4f,
            Paint(Paint.ANTI_ALIAS_FLAG).apply { color = C_NOTE_BG })
        canvas.drawRect(RectF(left, y, left + 3f, y + h), Paint().apply { color = C_WARN })
        canvas.save()
        canvas.translate(left + pad + 2f, y + pad)
        lay.draw(canvas)
        canvas.restore()
        y += h + 8f
    }

    /** Ikona appky (lupa) na tmavom štvorci, ako na ploche. */
    fun icon(x: Float, top: Float, size: Float) {
        val r = RectF(x, top, x + size, top + size)
        canvas.drawRoundRect(r, size * 0.22f, size * 0.22f, Paint(Paint.ANTI_ALIAS_FLAG).apply { color = C_DARK })
        val d = runCatching { ctx.getDrawable(R.drawable.ic_launcher_foreground) }.getOrNull() ?: return
        // adaptívna ikona: popredie 108 jednotiek, viditeľný stred 72 → zväčšiť 1,5×
        val full = size * 1.5f
        val off = (full - size) / 2f
        canvas.save()
        canvas.clipPath(Path().apply { addRoundRect(r, size * 0.22f, size * 0.22f, Path.Direction.CW) })
        d.setBounds((x - off).toInt(), (top - off).toInt(), (x - off + full).toInt(), (top - off + full).toInt())
        d.draw(canvas)
        canvas.restore()
    }

    fun qr(x: Float, top: Float, size: Float) {
        val n = QR_ROWS.size
        val quiet = 2f                      // tichá zóna v moduloch (biely papier, aspoň 2)
        val cell = size / (n + 2 * quiet)
        val black = Paint().apply { color = 0xFF000000.toInt(); isAntiAlias = false }
        // súvislé úseky v riadku ako jeden obdĺžnik — inak niektoré prehliadače PDF ukážu
        // medzi susednými modulmi tenké biele čiary
        for ((row, line) in QR_ROWS.withIndex()) {
            var col = 0
            while (col < line.length) {
                if (line[col] != '1') { col++; continue }
                var end = col
                while (end + 1 < line.length && line[end + 1] == '1') end++
                val cy = top + (row + quiet) * cell
                canvas.drawRect(x + (col + quiet) * cell, cy, x + (end + 1 + quiet) * cell, cy + cell * 1.02f, black)
                col = end + 1
            }
        }
    }

    fun finish(out: OutputStream) {
        finishPage()
        try { doc.writeTo(out) } finally { doc.close() }
    }
}

private fun deviceName(): String {
    val maker = Build.MANUFACTURER.orEmpty().replaceFirstChar { it.titlecase(Locale.ROOT) }
    val model = Build.MODEL.orEmpty()
    return if (model.startsWith(maker, ignoreCase = true)) model else "$maker $model".trim()
}

/**
 * Nakreslí report a zapíše ho do [out]. Volať mimo hlavného vlákna (Kontrola telefónu
 * číta podpisy všetkých appiek).
 */
internal fun writePdfReport(ctx: Context, out: OutputStream, d: ReportData, s: S) {
    val version = runCatching { ctx.packageManager.getPackageInfo(ctx.packageName, 0).versionName }
        .getOrNull() ?: ""
    val w = PdfWriter(ctx, s.pdfFooter("v$version"))
    val body = w.paint(9.5f, C_TEXT)
    val bodyBold = w.paint(9.5f, C_TEXT, bold = true)
    val small = w.paint(8.5f, C_MUTED)
    val locale = Locale.forLanguageTag(s.lang.tag)

    w.newPage()

    // ── hlavička ──
    val iconSize = 38f
    w.icon(w.left, w.y, iconSize)
    val brand = w.paint(18f, C_ACCENT, bold = true)
    val brand2 = w.paint(18f, C_TEXT)
    val bx = w.left + iconSize + 10f
    val by = w.y + 16f
    w.canvas.drawText("plainkit.", bx, by, brand)
    w.canvas.drawText(" audit", bx + brand.measureText("plainkit."), by, brand2)
    w.canvas.drawText(s.pdfTitle, bx, by + 16f, w.paint(10.5f, C_TEXT, bold = true))
    w.y += iconSize + 10f
    val date = DateFormat.getDateTimeInstance(DateFormat.LONG, DateFormat.SHORT, locale).format(Date())
    w.para(listOf(date, deviceName(), "Android ${Build.VERSION.RELEASE}").joinToString("  ·  "), small, after = 8f)
    w.noteBox(s.pdfPrivacy, w.paint(9f, C_TEXT))
    w.para(s.checkNote, small, after = 2f)

    // ── Kontrola telefónu ──
    w.heading(s.checkTitle)
    for (item in phoneChecks(ctx, d.apps, s) {}) {
        w.dotPara(levelArgb(item.level), item.text, body)
    }

    // ── Môže ma niekto sledovať? (nesystémové; systémové len počtom, ako v appke) ──
    w.heading(s.spyTitle)
    w.para(s.spyNote, small, after = 6f)
    val spy = spyRows(ctx, d.apps, s)
    val userSpy = spy.filter { !it.inPhoneGroup }
    val sysSpy = spy.count { it.inPhoneGroup }
    if (spy.isEmpty()) w.para(s.spyNone, body)
    else if (userSpy.isEmpty()) w.para(s.pdfSpyOnlySystem, body)
    for (r in userSpy) {
        val color = if (!r.flagged) C_RULE else levelArgb(if (r.severe) Level.ALERT else Level.WARN)
        w.dotPara(color, r.app.label, bodyBold, after = 1f)
        w.para(r.powers.joinToString(" · "), small, indent = 14f, after = 1f)
        val marks = listOfNotNull(s.spyNoIcon.takeIf { r.noIcon }, s.spyNonPlay.takeIf { r.nonPlay })
        if (marks.isNotEmpty()) w.para(marks.joinToString(" · "), w.paint(8.5f, C_WARN), indent = 14f, after = 1f)
        if (r.combo) w.para(s.spyCombo, w.paint(8.5f, if (r.severe) C_ALERT else C_WARN), indent = 14f, after = 1f)
        w.space(4f)
    }
    if (sysSpy > 0) w.para(s.spySystem(sysSpy), small)

    // ── appky na preverenie ──
    class Row(val app: AppEntry, val level: Level, val findings: List<Finding>, val steps: List<String>)
    val generic = setOf(s.todoLocation, s.todoAdId, s.todoCaps, s.todoTooMany)
    val rows = d.apps.mapNotNull { app ->
        val trackers = d.scanned[app.packageName] ?: return@mapNotNull null
        val f = buildFindings(app.permissions, app.granted, trackers, s,
            app.packageName !in d.noCode, app.sharedNet, app.caps, app.isWebApk,
            app.packageName in d.jsCode, d.unwired[app.packageName].orEmpty())
        Row(app, worstLevel(f), f, todoSteps(f, app.permissions, app.granted, app.isSystem, s))
    }
    val flagged = rows.filter { it.level == Level.ALERT || it.level == Level.WARN }
        .sortedWith(compareByDescending<Row> { it.level.ordinal }
            .thenBy { it.app.isSystem }
            .thenBy { it.app.label.lowercase(locale) })
    val unscanned = d.apps.count { it.packageName !in d.scanned }

    w.heading(s.pdfSecApps)
    if (unscanned > 0) w.para(s.filterUnscanned(unscanned), w.paint(9f, C_WARN), after = 6f)
    // bez jediného skenu by veta „žiadna oskenovaná appka nemá POZOR“ len mýlila
    if (flagged.isEmpty() && rows.isNotEmpty()) {
        w.para(s.pdfAppsNone(s.level(Level.ALERT), s.level(Level.WARN)), body)
    }
    // podrobne len appky, ktoré si človek nainštaloval sám; predinštalované (často sa dajú
    // len vypnúť) stručne menami — inak má report na bežnom telefóne 5 a viac strán
    for (r in flagged.filter { !it.app.isSystem }) {
        w.dotPara(levelArgb(r.level), r.app.label + "  —  " + s.level(r.level), bodyBold, after = 1f)
        for (f in r.findings.filter { it.level == Level.ALERT || it.level == Level.WARN }) {
            w.para(f.text, small, indent = 14f, after = 1f)
        }
        for (step in r.steps.filter { it !in generic }) {
            w.para("→ $step", w.paint(8.5f, C_TEXT), indent = 14f, after = 1f)
        }
        w.space(5f)
    }

    val pre = flagged.filter { it.app.isSystem }
    if (pre.isNotEmpty()) {
        w.space(4f)
        w.para(s.pdfPreinstalled, w.paint(9.5f, C_TEXT, bold = true), after = 4f)
        for (l in listOf(Level.ALERT, Level.WARN)) {
            val names = pre.filter { it.level == l }.joinToString(", ") { it.app.label }
            if (names.isNotEmpty()) w.dotPara(levelArgb(l), s.level(l) + ": " + names, small, after = 4f)
        }
    }

    // ── čo s tým (všeobecné kroky raz, nie pri každej appke) ──
    val steps = flagged.flatMap { it.steps }.filter { it in generic }.distinct().toMutableList()
    val ads = flagged.any { r -> r.findings.any { it.rule == Rule.ADS || it.rule == Rule.ADS_GRANTED } }
    if (ads) {
        when (privateDnsActive(ctx)) {
            true -> steps.add(s.todoDnsOn)
            false -> steps.add(s.todoDns + " " + s.dnsSearch)
            null -> Unit
        }
    }
    if (steps.isNotEmpty()) {
        w.heading(s.todoTitle)
        for (step in steps) w.para("•  $step", body, after = 4f)
    }

    // ── súhrn ──
    w.heading(s.pdfSecSummary)
    val sys = d.apps.count { it.isSystem }
    w.para(s.pdfSumApps(d.apps.size, sys), body, after = 2f)
    w.para(s.pdfSumScanned(rows.size, rows.count { d.scanned[it.app.packageName].orEmpty().isNotEmpty() }), body, after = 2f)
    val levels = listOf(Level.ALERT, Level.WARN, Level.INFO, Level.OK)
        .joinToString("  ·  ") { l -> s.level(l) + " " + rows.count { it.level == l } }
    w.para(levels, body, after = 8f)

    // ── päta reportu: QR, odkaz, odtlačok ──
    val qrSize = 78f
    w.ensure(qrSize + 10f)
    w.space(6f)
    val top = w.y
    w.qr(w.left + w.width - qrSize, top, qrSize)
    val textW = w.width - qrSize - 12f
    var ty = top
    fun col(text: String, p: TextPaint) {
        val lay = w.layout(text, p, textW)
        w.canvas.save(); w.canvas.translate(w.left, ty); lay.draw(w.canvas); w.canvas.restore()
        ty += lay.height + 4f
    }
    col(s.pdfQr, bodyBold)
    col("plainkit.app/audit", w.paint(9.5f, C_ACCENT, mono = true))
    val sha = ownCertSha(ctx)
    if (sha != null) col(s.pdfFingerprint(groupHex(sha)), w.paint(7.5f, C_MUTED))
    w.y = maxOf(ty, top + qrSize) + 4f

    w.finish(out)
}
