package app.plainkit.audit

import android.content.Context
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.systemBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.TransformOrigin
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import kotlinx.coroutines.delay

/*
 * v2.9: novinky s robotom (Zdenko, 16. 12. 2026). Po aktualizácii sa ukážu raz samy (dá sa preskočiť),
 * potom sú v Nastaveniach pod „Novinky". Robot sa pohupuje, text v bubline sa píše po písmenkách.
 * Offline, bez povolení. PRI KAŽDOM VYDANÍ prepísať reťazec news_text v gen_strings.py + strings_zh.py
 * (odseky oddelené prázdnym riadkom = jednotlivé bubliny).
 */

/** Otvorenie z Nastavení (rovnaký princíp ako HolidayPreview). */
object NewsPreview { var open by mutableStateOf(false) }

private const val NEWS_PREFS = "audit_prefs"
private const val KEY_NEWS_SEEN = "news_seen_code"

private val N_ACCENT = Color(0xFF00D4E8)
private val N_BG = Color(0xFF0A0F14)
private val N_BUBBLE = Color(0xFF101A22)
private val N_LINE = Color(0x5500D4E8)

@Suppress("DEPRECATION")
private fun versionCodeOf(ctx: Context): Long = runCatching {
    val pi = ctx.packageManager.getPackageInfo(ctx.packageName, 0)
    if (android.os.Build.VERSION.SDK_INT >= 28) pi.longVersionCode else pi.versionCode.toLong()
}.getOrDefault(0L)

private fun versionNameOf(ctx: Context): String = runCatching {
    ctx.packageManager.getPackageInfo(ctx.packageName, 0).versionName
}.getOrNull()?.substringBefore('-') ?: ""

/**
 * Ukázať novinky samy? Len raz po aktualizácii. Pri čerstvej inštalácii nie (človek práve prešiel úvodom),
 * len si zapamätá verziu. Pozná sa podľa firstInstallTime == lastUpdateTime.
 */
private fun newsAutoShow(ctx: Context): Boolean {
    val code = versionCodeOf(ctx)
    val p = ctx.getSharedPreferences(NEWS_PREFS, Context.MODE_PRIVATE)
    if (p.getLong(KEY_NEWS_SEEN, -1L) == code) return false
    p.edit().putLong(KEY_NEWS_SEEN, code).apply()
    val fresh = runCatching {
        val pi = ctx.packageManager.getPackageInfo(ctx.packageName, 0)
        pi.firstInstallTime == pi.lastUpdateTime
    }.getOrDefault(true)
    return !fresh
}

@Composable
fun NewsOverlay(s: S) {
    val ctx = LocalContext.current
    var auto by rememberSaveable { mutableStateOf(false) } // v2.14: prežije otočenie
    LaunchedEffect(Unit) {
        if (newsAutoShow(ctx)) {
            // pri sviatočnom pozdrave počkať, kým dobehne (~3 s)
            if (holidayToday() != null) delay(3300)
            auto = true
        }
    }
    if (auto || NewsPreview.open) {
        NewsDialog(s) { auto = false; NewsPreview.open = false }
    }
}

@Composable
private fun NewsDialog(s: S, onClose: () -> Unit) {
    val ctx = LocalContext.current
    val still = remember { animationsOff(ctx) }
    val panels = remember(s) {
        listOf(s.newsHello) + s.newsText.split("\n\n").map { it.trim() }.filter { it.isNotEmpty() }
    }
    var page by rememberSaveable { mutableStateOf(0) }
    var shown by remember { mutableStateOf(0) }
    val full = panels[page]
    val typing = !still && shown < full.length
    LaunchedEffect(page) {
        shown = 0
        if (still) { shown = full.length; return@LaunchedEffect }
        while (shown < full.length) {
            delay(if (full[shown] in ".,:!?") 120L else 22L)
            shown++
        }
    }
    val last = page == panels.lastIndex
    val advance: () -> Unit = {
        if (typing) {
            shown = full.length
        } else if (!last) {
            page += 1
        } else {
            onClose()
        }
    }

    val inf = rememberInfiniteTransition(label = "robot")
    // Plynulé sínusové fázy s rôznou dĺžkou (4,6 s / 2,8 s / 7,4 s) — pohyb sa neopakuje mechanicky.
    val TWO_PI = (2 * Math.PI).toFloat()
    val pSway by inf.animateFloat(
        0f, TWO_PI, infiniteRepeatable(tween(4600, easing = LinearEasing), RepeatMode.Restart), label = "sway"
    )
    val pBreath by inf.animateFloat(
        0f, TWO_PI, infiniteRepeatable(tween(2800, easing = LinearEasing), RepeatMode.Restart), label = "breath"
    )
    val pDrift by inf.animateFloat(
        0f, TWO_PI, infiniteRepeatable(tween(7400, easing = LinearEasing), RepeatMode.Restart), label = "drift"
    )
    val glow by inf.animateFloat(
        0.35f, 0.7f, infiniteRepeatable(tween(1300, easing = FastOutSlowInEasing), RepeatMode.Reverse), label = "glow"
    )

    Dialog(
        onDismissRequest = onClose,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(N_BG)
                .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) { advance() }
        ) {
            // „obvody" v pozadí + žiara za robotom
            Canvas(modifier = Modifier.fillMaxSize()) {
                val w = 1.dp.toPx()
                val ys = listOf(0.62f, 0.70f, 0.80f)
                ys.forEachIndexed { k, f ->
                    val y = size.height * f
                    val x1 = size.width * (0.55f + 0.08f * k)
                    drawLine(N_LINE, Offset(size.width, y), Offset(x1, y), w)
                    drawLine(N_LINE, Offset(x1, y), Offset(x1 - 24.dp.toPx(), y + 24.dp.toPx()), w)
                    drawCircle(N_ACCENT, 2.5.dp.toPx(), Offset(x1 - 24.dp.toPx(), y + 24.dp.toPx()))
                }
                val c = Offset(size.width * 0.5f, size.height * 0.72f)
                val g = if (still) 0.5f else glow
                drawCircle(
                    Brush.radialGradient(listOf(N_ACCENT.copy(alpha = 0.22f * g), Color.Transparent), c, size.width * 0.55f),
                    size.width * 0.55f, c
                )
            }

            Column(modifier = Modifier.fillMaxSize().systemBarsPadding().padding(16.dp)) {
                Text(
                    s.newsButton.uppercase() + " · v" + versionNameOf(ctx),
                    fontFamily = FontFamily.Monospace,
                    fontSize = 12.sp,
                    color = N_ACCENT
                )

                // bublina ako v komikse, chvost smeruje dole k hlave robota
                Box(modifier = Modifier.fillMaxWidth().padding(top = 18.dp, start = 18.dp)) {
                    Column(
                        modifier = Modifier
                            .fillMaxWidth()
                            .clip(RoundedCornerShape(18.dp))
                            .background(N_BUBBLE)
                            .border(1.5.dp, N_ACCENT, RoundedCornerShape(18.dp))
                            .heightIn(min = 120.dp, max = 300.dp)
                            .verticalScroll(rememberScrollState())
                            .padding(horizontal = 18.dp, vertical = 16.dp)
                    ) {
                        Text(
                            // neviditeľný zvyšok drží výšku bubliny, aby neposkakovala
                            buildBubbleText(full, if (typing) shown else full.length),
                            fontSize = 17.sp,
                            lineHeight = 24.sp,
                            color = Color.White
                        )
                    }
                }
                Canvas(modifier = Modifier.fillMaxWidth().padding(start = 18.dp).heightIn(min = 22.dp, max = 22.dp)) {
                    val x = size.width * 0.42f
                    val p = Path().apply {
                        moveTo(x, -2f); lineTo(x + 26.dp.toPx(), -2f); lineTo(x - 6.dp.toPx(), size.height); close()
                    }
                    drawPath(p, N_BUBBLE)
                    drawLine(N_ACCENT, Offset(x, 0f), Offset(x - 6.dp.toPx(), size.height), 1.5.dp.toPx(), StrokeCap.Round)
                    drawLine(N_ACCENT, Offset(x + 26.dp.toPx(), 0f), Offset(x - 6.dp.toPx(), size.height), 1.5.dp.toPx(), StrokeCap.Round)
                }

                Box(
                    modifier = Modifier.weight(1f).fillMaxWidth().padding(horizontal = 12.dp, vertical = 4.dp),
                    contentAlignment = Alignment.BottomCenter
                ) {
                    Image(
                        painter = painterResource(R.drawable.news_robot),
                        contentDescription = s.newsRobotDesc,
                        contentScale = ContentScale.Fit,
                        // celý robot sa zmestí: pomer strán obrázka v rámci voľného miesta (šírka aj výška)
                        modifier = Modifier
                            .aspectRatio(467f / 600f)
                            .graphicsLayer {
                                // chodidlá stoja na mieste: prenášanie váhy, dýchanie a mierny nádych hore
                                if (!still) {
                                    val sway = kotlin.math.sin(pSway) * 0.8f + kotlin.math.sin(pDrift) * 0.35f
                                    val breath = (1f - kotlin.math.cos(pBreath)) / 2f
                                    rotationZ = sway
                                    scaleY = 1f + breath * 0.010f
                                    scaleX = 1f - breath * 0.003f
                                    transformOrigin = TransformOrigin(0.45f, 0.99f)
                                }
                            }
                    )
                }

                Row(
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically,
                    modifier = Modifier.fillMaxWidth().padding(top = 8.dp)
                ) {
                    FxTextButton(onClick = onClose) {
                        Text(
                            if (last && !typing) s.tipClose else s.newsSkip,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            fontSize = 14.sp
                        )
                    }
                    Text(
                        "${page + 1} / ${panels.size}",
                        fontFamily = FontFamily.Monospace,
                        fontSize = 12.sp,
                        color = N_LINE
                    )
                    FxTextButton(onClick = { advance() }) {
                        Text(
                            if (last && !typing) s.tipClose + " ▸" else s.newsNext + " ▸",
                            color = N_ACCENT,
                            fontSize = 14.sp
                        )
                    }
                }
            }
        }
    }
}

private fun buildBubbleText(full: String, n: Int) = androidx.compose.ui.text.buildAnnotatedString {
    append(full.substring(0, n.coerceIn(0, full.length)))
    if (n < full.length) {
        pushStyle(androidx.compose.ui.text.SpanStyle(color = Color.Transparent))
        append(full.substring(n))
        pop()
    }
}
