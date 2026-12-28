package app.plainkit.audit

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog

/*
 * v2.8: tipy na bezpečnosť (Zdenko, 14. 12. 2026). Offline, bez povolení. Len rady, ktoré appka
 * sama nevie skontrolovať; zdroje sú v claude/audit-tipy.md. v2.13: pod tipom riadok „Zdroj: …“ (TIP_SRC).
 * V každej aktualizácii pridať aspoň jeden nový tip — stačí nový pár textov a riadok nižšie.
 */

/** Pary (nadpis, text) — poradie = poradie v okne. */
internal val TIP_RES: List<Pair<Int, Int>> = listOf(
    R.string.tip_01_t to R.string.tip_01_b,
    R.string.tip_02_t to R.string.tip_02_b,
    R.string.tip_03_t to R.string.tip_03_b,
    R.string.tip_04_t to R.string.tip_04_b,
    R.string.tip_05_t to R.string.tip_05_b,
    R.string.tip_06_t to R.string.tip_06_b,
    R.string.tip_07_t to R.string.tip_07_b,
    R.string.tip_08_t to R.string.tip_08_b,
    R.string.tip_09_t to R.string.tip_09_b,
    R.string.tip_10_t to R.string.tip_10_b,
    R.string.tip_11_t to R.string.tip_11_b,
    R.string.tip_12_t to R.string.tip_12_b,
    R.string.tip_13_t to R.string.tip_13_b,
    R.string.tip_14_t to R.string.tip_14_b,
    R.string.tip_15_t to R.string.tip_15_b,
    R.string.tip_16_t to R.string.tip_16_b,
    R.string.tip_17_t to R.string.tip_17_b,
    R.string.tip_18_t to R.string.tip_18_b,
    R.string.tip_19_t to R.string.tip_19_b,
    R.string.tip_20_t to R.string.tip_20_b,
    R.string.tip_21_t to R.string.tip_21_b,
    // v2.9
    R.string.tip_22_t to R.string.tip_22_b,
    R.string.tip_23_t to R.string.tip_23_b,
    // v2.10
    R.string.tip_24_t to R.string.tip_24_b,
    // v2.11
    R.string.tip_25_t to R.string.tip_25_b,
    // v2.12
    R.string.tip_26_t to R.string.tip_26_b,
    // v2.13
    R.string.tip_27_t to R.string.tip_27_b,
    // v2.14: predaj telefónu (Claude agent 28. 12.; hľadané slová overil Zdenko na Redmi a vivo)
    R.string.tip_28_t to R.string.tip_28_b
)

/**
 * v2.13 (Zdenko 24. 12., variant A): zdroj ku každému tipu — len názov, informačne.
 * Poradie = TIP_RES. Pri novom tipe pridať aj sem (kontroluje to require nižšie).
 */
internal val TIP_SRC: List<Int> = listOf(
    R.string.src_nsa,          // 1 reštart
    R.string.src_vendor,       // 2 plánované vypnutie
    R.string.src_google_notes, // 3 reštart po 3 dňoch
    R.string.src_google,       // 4 krádež
    R.string.src_google,       // 5 hľadanie zariadenia
    R.string.src_bsi,          // 6 PIN SIM
    R.string.src_google,       // 7 dvojstupňové overenie
    R.string.src_google,       // 8 kde si prihlásený
    R.string.src_eba,          // 9 kód z SMS
    R.string.src_google,       // 10 zamknutá obrazovka
    R.string.src_csirt,        // 11 rovnaké heslo
    R.string.src_skcert,       // 12 appky z obchodu
    R.string.src_google,       // 13 Play Protect
    R.string.src_skcert,       // 14 aktualizácie
    R.string.src_skcert,       // 15 nepoužívané appky
    R.string.src_google,       // 16 odoberanie povolení
    R.string.src_google,       // 17 zelená bodka
    R.string.src_google,       // 18 kamera a mikrofón
    R.string.src_skcert,       // 19 odkazy v SMS
    R.string.src_skcert,       // 20 verejná Wi-Fi
    R.string.src_skcert,       // 21 cudzia nabíjačka
    R.string.src_eba,          // 22 zdieľanie obrazovky
    R.string.src_google,       // 23 neznámy lokátor
    R.string.src_police,       // 24 rodinné heslo
    R.string.src_nbu,          // 25 karta k telefónu
    R.string.src_nbu,          // 26 číslo zo správy
    R.string.src_csirt,        // 27 QR kód
    R.string.src_google        // 28 predaj telefónu (Android Pomocník 6088915; NCSC, BSI)
).also { require(it.size == TIP_RES.size) { "TIP_SRC a TIP_RES musia mať rovnakú dĺžku" } }

private val T_ACCENT = Color(0xFF00D4E8)
private val T_BG = Color(0xFF0A0F14)
private val T_LINE = Color(0x5500D4E8)

/** Tip týždňa: každý týždeň iný, v rámci týždňa rovnaký (nič sa neukladá).
 * v2.14 (Muse 26. 12.): týždne od epochy, nie WEEK_OF_YEAR — tie sa pri prelome rokov
 * vracajú na 1 a jeden tip by sa preskočil alebo zopakoval. */
internal fun tipOfWeek(count: Int): Int =
    if (count <= 0) 0 else Math.floorMod((System.currentTimeMillis() / (7L * 24 * 60 * 60 * 1000)).toInt(), count)

/** Riadok na hlavnej obrazovke: výrazný, ale nie ako ďalšie veľké tlačidlo. */
@Composable
internal fun TipRow(s: S, modifier: Modifier = Modifier, onOpen: () -> Unit) {
    val idx = remember { tipOfWeek(TIP_RES.size) }
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(10.dp))
            .border(1.dp, T_LINE, RoundedCornerShape(10.dp))
            .clickable { onOpen() }
            .padding(horizontal = 12.dp, vertical = 9.dp)
    ) {
        Text("💡", fontSize = 16.sp)
        Column(modifier = Modifier.weight(1f).padding(start = 10.dp)) {
            Text(
                s.tipButton.uppercase(),
                fontFamily = FontFamily.Monospace,
                fontSize = 11.sp,
                color = T_ACCENT
            )
            Text(
                s.str(TIP_RES[idx].first),
                fontSize = 13.sp,
                maxLines = 1,
                overflow = androidx.compose.ui.text.style.TextOverflow.Ellipsis
            )
        }
        Text("▸", color = T_ACCENT, fontSize = 16.sp, modifier = Modifier.padding(start = 8.dp))
    }
}

/** Okno s tipmi: ďalší / predchádzajúci, dokola. */
@Composable
internal fun TipDialog(s: S, onClose: () -> Unit) {
    val n = TIP_RES.size
    var i by remember { mutableStateOf(tipOfWeek(n)) }
    Dialog(onDismissRequest = onClose) {
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(16.dp))
                .background(T_BG)
                .border(1.dp, T_ACCENT, RoundedCornerShape(16.dp))
        ) {
            // „obvody": rohové značky a dve stopy s bodkami — rovnaký jazyk ako zvyšok appky
            Canvas(modifier = Modifier.matchParentSize()) {
                val c = 18.dp.toPx(); val w = 2.dp.toPx(); val m = 8.dp.toPx()
                fun corner(x: Float, y: Float, dx: Float, dy: Float) {
                    drawLine(T_ACCENT, Offset(x, y), Offset(x + dx * c, y), w, StrokeCap.Round)
                    drawLine(T_ACCENT, Offset(x, y), Offset(x, y + dy * c), w, StrokeCap.Round)
                }
                corner(m, m, 1f, 1f); corner(size.width - m, m, -1f, 1f)
                corner(m, size.height - m, 1f, -1f); corner(size.width - m, size.height - m, -1f, -1f)
                val y1 = 44.dp.toPx()
                drawLine(T_LINE, Offset(size.width * 0.55f, y1), Offset(size.width - 3 * m, y1), 1.dp.toPx())
                drawLine(T_LINE, Offset(size.width - 3 * m, y1), Offset(size.width - 3 * m, y1 + 14.dp.toPx()), 1.dp.toPx())
                drawCircle(T_ACCENT, 2.5.dp.toPx(), Offset(size.width - 3 * m, y1 + 14.dp.toPx()))
                drawCircle(T_ACCENT, 2.5.dp.toPx(), Offset(size.width * 0.55f, y1))
            }
            Column(modifier = Modifier.padding(horizontal = 22.dp, vertical = 20.dp)) {
                Text(
                    "💡 " + s.tipCounter(i + 1, n).uppercase(),
                    fontFamily = FontFamily.Monospace,
                    fontSize = 12.sp,
                    color = T_ACCENT
                )
                Spacer(Modifier.padding(top = 14.dp))
                Column(
                    modifier = Modifier
                        .heightIn(min = 150.dp, max = 360.dp)
                        .verticalScroll(rememberScrollState())
                ) {
                    Text(
                        s.str(TIP_RES[i].first),
                        fontWeight = FontWeight.Bold,
                        fontSize = 18.sp,
                        color = Color.White
                    )
                    Text(
                        s.str(TIP_RES[i].second),
                        fontSize = 15.sp,
                        lineHeight = 21.sp,
                        color = Color(0xFFC9D4DD),
                        modifier = Modifier.padding(top = 10.dp)
                    )
                    Text(
                        s.tipSource(s.str(TIP_SRC[i])),
                        fontFamily = FontFamily.Monospace,
                        fontSize = 11.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.padding(top = 12.dp)
                    )
                }
                Row(
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically,
                    modifier = Modifier.fillMaxWidth().padding(top = 16.dp)
                ) {
                    FxTextButton(onClick = { i = (i - 1 + n) % n }) {
                        Text("◂ " + s.tipPrev, color = T_ACCENT, fontSize = 13.sp)
                    }
                    FxTextButton(onClick = onClose) {
                        Text(s.tipClose, color = MaterialTheme.colorScheme.onSurfaceVariant, fontSize = 13.sp)
                    }
                    FxTextButton(onClick = { i = (i + 1) % n }) {
                        Text(s.tipNext + " ▸", color = T_ACCENT, fontSize = 13.sp)
                    }
                }
            }
        }
    }
}
