package app.plainkit.audit

// v2.0: MARKETING = push a marketingové správy (predtým chybne ATTRIBUTION)
enum class TrackerKind { ADS, ANALYTICS, CRASH, ATTRIBUTION, FRAUD, MARKETING }

data class Tracker(val name: String, val prefix: String, val kind: TrackerKind)

val TRACKERS = listOf(
    // ── Reklamné siete ────────────────────────────────────────────────
    Tracker("Google AdMob", "Lcom/google/android/gms/ads/", TrackerKind.ADS),
    // v2.5: nové „Next-Gen" SDK (Google ho od 7/2026 odporúča; staré play-services-ads
    // sa pri prechode odstraňuje, takže appka nemusí mať gms/ads/ vôbec). Musí byť ZA
    // starým prefixom: distinctBy(name) si nechá prvý → pri oboch sa kontroluje manifest.
    Tracker("Google AdMob", "Lcom/google/android/libraries/ads/mobile/sdk/", TrackerKind.ADS),
    // v2.14: Google IMA — reklamy vo videu (O2 TV: 218 tried, AD_ID); samostatný balík, prefix AdMob ho nechytí
    Tracker("Google IMA", "Lcom/google/ads/interactivemedia/", TrackerKind.ADS),
    Tracker("Meta Audience Network", "Lcom/facebook/ads/", TrackerKind.ADS),
    Tracker("Unity Ads", "Lcom/unity3d/ads/", TrackerKind.ADS),
    Tracker("Unity Mediation", "Lcom/unity3d/mediation/", TrackerKind.ADS),
    Tracker("AppLovin", "Lcom/applovin/", TrackerKind.ADS),
    Tracker("ironSource", "Lcom/ironsource/", TrackerKind.ADS),
    // v2.11: poistka — novší LevelPlay má časť tried v com.unity3d.ironsourceads (prieskum 21. 12. 2026)
    Tracker("ironSource", "Lcom/unity3d/ironsourceads/", TrackerKind.ADS),
    // v2.11: PubMatic OpenWrap SDK (Google AdMob mediácia: triedy com.pubmatic.sdk; overené aj v adaptéri AppLovin)
    Tracker("PubMatic", "Lcom/pubmatic/sdk/", TrackerKind.ADS),
    // v2.11: MobileFuse (Maven com.mobilefuse.sdk; balík tried overený v adaptéri AppLovin)
    Tracker("MobileFuse", "Lcom/mobilefuse/sdk/", TrackerKind.ADS),
    Tracker("Vungle", "Lcom/vungle/", TrackerKind.ADS),
    Tracker("Chartboost", "Lcom/chartboost/", TrackerKind.ADS),
    Tracker("AdColony", "Lcom/adcolony/", TrackerKind.ADS),
    Tracker("InMobi", "Lcom/inmobi/", TrackerKind.ADS),
    Tracker("Fyber", "Lcom/fyber/", TrackerKind.ADS),
    Tracker("Smaato", "Lcom/smaato/", TrackerKind.ADS),
    Tracker("MoPub", "Lcom/mopub/", TrackerKind.ADS),
    Tracker("Tapjoy", "Lcom/tapjoy/", TrackerKind.ADS),
    Tracker("ByteDance Pangle", "Lcom/bytedance/sdk/openadsdk/", TrackerKind.ADS),
    Tracker("Mintegral", "Lcom/mbridge/msdk/", TrackerKind.ADS),
    Tracker("Digital Turbine", "Lcom/digitalturbine/", TrackerKind.ADS),
    Tracker("StartApp", "Lcom/startapp/", TrackerKind.ADS),
    Tracker("PubNative", "Lnet/pubnative/", TrackerKind.ADS),
    Tracker("Criteo", "Lcom/criteo/publisher/", TrackerKind.ADS),
    Tracker("Yandex Ads", "Lcom/yandex/mobile/ads/", TrackerKind.ADS),
    Tracker("Amazon Ads", "Lcom/amazon/device/ads/", TrackerKind.ADS),
    Tracker("Huawei Ads", "Lcom/huawei/hms/ads/", TrackerKind.ADS),
    Tracker("AdMost", "Lcom/admost/sdk/", TrackerKind.ADS),
    // v2.8: triedy SDK sú v admost.sdk / admost.adserver (keep pravidlá výrobcu), com.admost.sdk je len Maven groupId
    Tracker("AdMost", "Ladmost/", TrackerKind.ADS),
    Tracker("BidMachine", "Lio/bidmachine/", TrackerKind.ADS),
    Tracker("Ogury", "Lcom/ogury/", TrackerKind.ADS),
    Tracker("Teads", "Ltv/teads/", TrackerKind.ADS),
    Tracker("Appodeal", "Lcom/appodeal/ads/", TrackerKind.ADS),
    Tracker("VK myTarget", "Lcom/my/target/", TrackerKind.ADS),
    Tracker("Verizon/Yahoo Ads", "Lcom/verizon/ads/", TrackerKind.ADS),
    Tracker("Adform", "Lcom/adform/sdk/", TrackerKind.ADS),
    Tracker("Nend", "Lnet/nend/android/", TrackerKind.ADS),
    Tracker("Liftoff", "Lcom/liftoff/", TrackerKind.ADS),
    Tracker("Bigo Ads", "Lsg/bigo/ads/", TrackerKind.ADS),

    // ── Atribúcia a marketingová automatizácia ────────────────────────
    Tracker("AppsFlyer", "Lcom/appsflyer/", TrackerKind.ATTRIBUTION),
    Tracker("Adjust", "Lcom/adjust/sdk/", TrackerKind.ATTRIBUTION),
    Tracker("Branch", "Lio/branch/referral/", TrackerKind.ATTRIBUTION),
    Tracker("Kochava", "Lcom/kochava/", TrackerKind.ATTRIBUTION),
    Tracker("Singular", "Lcom/singular/sdk/", TrackerKind.ATTRIBUTION),
    // v2.8: Appstack (docs.appstack.tech, Maven tech.appstack.android-sdk)
    Tracker("Appstack", "Lcom/appstack/attribution/", TrackerKind.ATTRIBUTION),
    // v2.11: Linkrunner (docs.linkrunner.io: import io.linkrunner.sdk.LinkRunner; Maven io.linkrunner:android-sdk)
    Tracker("Linkrunner", "Lio/linkrunner/sdk/", TrackerKind.ATTRIBUTION),
    Tracker("Tenjin", "Lcom/tenjin/", TrackerKind.ATTRIBUTION),
    Tracker("Airbridge", "Lco/ab180/airbridge/", TrackerKind.ATTRIBUTION),
    Tracker("Braze", "Lcom/braze/", TrackerKind.MARKETING),
    Tracker("Braze", "Lcom/appboy/", TrackerKind.MARKETING),
    Tracker("OneSignal", "Lcom/onesignal/", TrackerKind.MARKETING),
    Tracker("Leanplum", "Lcom/leanplum/", TrackerKind.MARKETING),
    Tracker("CleverTap", "Lcom/clevertap/android/sdk/", TrackerKind.MARKETING),
    Tracker("Iterable", "Lcom/iterable/iterableapi/", TrackerKind.MARKETING),
    Tracker("Airship", "Lcom/urbanairship/", TrackerKind.MARKETING),
    Tracker("MoEngage", "Lcom/moengage/", TrackerKind.MARKETING),
    Tracker("Batch", "Lcom/batch/android/", TrackerKind.MARKETING),
    Tracker("Pushwoosh", "Lcom/pushwoosh/", TrackerKind.MARKETING),
    Tracker("Insider", "Lcom/useinsider/insider/", TrackerKind.MARKETING),
    Tracker("Emarsys", "Lcom/emarsys/", TrackerKind.MARKETING),
    Tracker("Salesforce Marketing Cloud", "Lcom/salesforce/marketingcloud/", TrackerKind.MARKETING),
    Tracker("Localytics", "Lcom/localytics/", TrackerKind.ATTRIBUTION),
    Tracker("Swrve", "Lcom/swrve/sdk/", TrackerKind.ATTRIBUTION),
    Tracker("Netmera", "Lcom/netmera/", TrackerKind.MARKETING),
    Tracker("Exponea / Bloomreach", "Lcom/exponea/sdk/", TrackerKind.MARKETING),
    Tracker("Dynamic Yield", "Lcom/dynamicyield/", TrackerKind.ANALYTICS),
    Tracker("Optimove", "Lcom/optimove/sdk/", TrackerKind.ATTRIBUTION),

    // ── Analytika správania ───────────────────────────────────────────
    Tracker("Firebase Analytics", "Lcom/google/firebase/analytics/", TrackerKind.ANALYTICS),
    Tracker("Google Analytics Services", "Lcom/google/android/gms/analytics/", TrackerKind.ANALYTICS),
    Tracker("Google Tag Manager", "Lcom/google/android/gms/tagmanager/", TrackerKind.ANALYTICS),
    Tracker("Firebase Performance", "Lcom/google/firebase/perf/", TrackerKind.ANALYTICS),
    Tracker("Meta App Events", "Lcom/facebook/appevents/", TrackerKind.ANALYTICS),
    Tracker("Amplitude", "Lcom/amplitude/", TrackerKind.ANALYTICS),
    Tracker("Mixpanel", "Lcom/mixpanel/", TrackerKind.ANALYTICS),
    Tracker("Segment", "Lcom/segment/analytics/", TrackerKind.ANALYTICS),
    Tracker("Flurry", "Lcom/flurry/", TrackerKind.ANALYTICS),
    Tracker("AppMetrica", "Lcom/yandex/metrica/", TrackerKind.ANALYTICS),
    Tracker("AppMetrica", "Lio/appmetrica/", TrackerKind.ANALYTICS),
    Tracker("Huawei Analytics", "Lcom/huawei/hms/analytics/", TrackerKind.ANALYTICS),
    Tracker("Umeng", "Lcom/umeng/", TrackerKind.ANALYTICS),
    Tracker("Tencent Stats", "Lcom/tencent/stat/", TrackerKind.ANALYTICS),
    Tracker("Matomo", "Lorg/matomo/", TrackerKind.ANALYTICS),
    Tracker("Matomo", "Lorg/piwik/sdk/", TrackerKind.ANALYTICS),
    Tracker("New Relic", "Lcom/newrelic/", TrackerKind.ANALYTICS),
    Tracker("Countly", "Lly/count/android/", TrackerKind.ANALYTICS),
    Tracker("Adobe Experience Platform", "Lcom/adobe/marketing/mobile/", TrackerKind.ANALYTICS),
    Tracker("Heap", "Lcom/heapanalytics/android/", TrackerKind.ANALYTICS),
    Tracker("mParticle", "Lcom/mparticle/", TrackerKind.ANALYTICS),
    Tracker("Snowplow", "Lcom/snowplowanalytics/", TrackerKind.ANALYTICS),
    Tracker("Microsoft App Center", "Lcom/microsoft/appcenter/", TrackerKind.ANALYTICS),
    Tracker("Datadog", "Lcom/datadog/android/", TrackerKind.ANALYTICS),
    Tracker("PostHog", "Lcom/posthog/", TrackerKind.ANALYTICS),
    Tracker("Optimizely", "Lcom/optimizely/ab/", TrackerKind.ANALYTICS),
    Tracker("Apptentive", "Lcom/apptentive/android/", TrackerKind.ANALYTICS),
    // v2.14: poistka — SDK 6+ (Kotlin) má hlavný kód v apptentive.com.android; staré triedy
    // com.apptentive.android.sdk zatiaľ obsahuje kvôli migrácii (zdrojový kód výrobcu, 11/2026)
    Tracker("Apptentive", "Lapptentive/com/android/", TrackerKind.ANALYTICS),
    Tracker("Smartlook", "Lcom/smartlook/", TrackerKind.ANALYTICS),
    Tracker("FullStory", "Lcom/fullstory/", TrackerKind.ANALYTICS),
    Tracker("UXCam", "Lcom/uxcam/", TrackerKind.ANALYTICS),
    Tracker("Contentsquare", "Lcom/contentsquare/android/", TrackerKind.ANALYTICS),
    Tracker("Quantcast", "Lcom/quantcast/", TrackerKind.ANALYTICS),
    Tracker("comScore", "Lcom/comscore/", TrackerKind.ANALYTICS),
    Tracker("Nielsen", "Lcom/nielsen/app/sdk/", TrackerKind.ANALYTICS),
    Tracker("Mapbox Telemetry", "Lcom/mapbox/android/telemetry/", TrackerKind.ANALYTICS),
    Tracker("Taboola", "Lcom/taboola/android/", TrackerKind.ADS),
    Tracker("Pendo", "Lsdk/pendo/io/", TrackerKind.ANALYTICS),
    Tracker("Apptimize", "Lcom/apptimize/", TrackerKind.ANALYTICS),

    // ── Detekcia podvodov a zneužitia ─────────────────────────────────
    Tracker("Sift", "Lsiftscience/android/", TrackerKind.FRAUD),
    Tracker("Kount", "Lcom/kount/", TrackerKind.FRAUD),
    Tracker("Arkose Labs", "Lcom/arkoselabs/", TrackerKind.FRAUD),
    Tracker("Incognia", "Lcom/incognia/", TrackerKind.FRAUD),

    // ── Hlásenie pádov a diagnostika ──────────────────────────────────
    Tracker("Firebase Crashlytics", "Lcom/google/firebase/crashlytics/", TrackerKind.CRASH),
    Tracker("Fabric Crashlytics", "Lcom/crashlytics/android/", TrackerKind.CRASH),
    Tracker("Firebase Crash Reporting", "Lcom/google/firebase/crash/", TrackerKind.CRASH),
    Tracker("Sentry", "Lio/sentry/", TrackerKind.CRASH),
    Tracker("Bugsnag", "Lcom/bugsnag/", TrackerKind.CRASH),
    Tracker("ACRA", "Lorg/acra/", TrackerKind.CRASH),
    Tracker("Instabug", "Lcom/instabug/", TrackerKind.CRASH),
    Tracker("Embrace", "Lio/embrace/android/", TrackerKind.CRASH),
    Tracker("Raygun", "Lcom/raygun/raygun4android/", TrackerKind.CRASH),
    Tracker("Bugfender", "Lcom/bugfender/sdk/", TrackerKind.CRASH),

    // ══ pribudlo vo v1.2 ══════════════════════════════════════════════
    // Riziko je asymetrické: zlý alebo zastaraný prefix sa jednoducho netrafí
    // (tichá strata). Nebezpečný by bol len príliš široký prefix, ktorý by
    // hlásil nezmysly — taký tu nie je, všetky sú vlastné namespace knižníc.

    // ── Reklamné siete ────────────────────────────────────────────────
    Tracker("Moloco", "Lcom/moloco/sdk/", TrackerKind.ADS),
    Tracker("Tappx", "Lcom/tappx/", TrackerKind.ADS),
    Tracker("Kakao AdFit", "Lcom/kakao/adfit/", TrackerKind.ADS),
    Tracker("Snap Ad Kit", "Lcom/snap/adkit/", TrackerKind.ADS),
    Tracker("Tencent GDT", "Lcom/qq/e/", TrackerKind.ADS),
    Tracker("HyprMX", "Lcom/hyprmx/", TrackerKind.ADS),
    Tracker("FIVE", "Lcom/five_corp/ad/", TrackerKind.ADS),
    Tracker("Outbrain", "Lcom/outbrain/", TrackerKind.ADS),
    Tracker("Verve", "Lnet/verve/", TrackerKind.ADS),
    Tracker("Kidoz", "Lcom/kidoz/", TrackerKind.ADS),
    Tracker("SuperAwesome", "Ltv/superawesome/", TrackerKind.ADS),
    Tracker("MobFox", "Lcom/mobfox/", TrackerKind.ADS),
    Tracker("Yieldmo", "Lcom/yieldmo/", TrackerKind.ADS),
    Tracker("AdTiming", "Lcom/adtiming/", TrackerKind.ADS),

    // ── Marketingová automatizácia ────────────────────────────────────
    Tracker("Klaviyo", "Lcom/klaviyo/", TrackerKind.MARKETING),
    Tracker("VWO", "Lcom/vwo/", TrackerKind.ANALYTICS),
    Tracker("Blueshift", "Lcom/blueshift/", TrackerKind.MARKETING),
    Tracker("Taplytics", "Lcom/taplytics/", TrackerKind.ANALYTICS),

    // ── Analytika a meranie výkonu ────────────────────────────────────
    Tracker("Tealium", "Lcom/tealium/", TrackerKind.ANALYTICS),
    Tracker("RudderStack", "Lcom/rudderstack/", TrackerKind.ANALYTICS),
    Tracker("Treasure Data", "Lcom/treasuredata/android/", TrackerKind.ANALYTICS),
    Tracker("Instana", "Lcom/instana/", TrackerKind.ANALYTICS),
    Tracker("AppDynamics", "Lcom/appdynamics/", TrackerKind.ANALYTICS),
    Tracker("Dynatrace", "Lcom/dynatrace/", TrackerKind.ANALYTICS),
    Tracker("Elastic APM", "Lco/elastic/apm/", TrackerKind.ANALYTICS),
    // v2.14: nový EDOT Android SDK (OpenTelemetry) má triedy len v co.elastic.otel.android
    Tracker("Elastic APM", "Lco/elastic/otel/", TrackerKind.ANALYTICS),
    // v2.14: NPAW (Youbora) — analytika prehrávania videa; Exodus pozná len starý youbora,
    // nové SDK je v com.npaw.analytics (O2 TV: 233 tried)
    Tracker("NPAW Youbora", "Lcom/npaw/youbora/", TrackerKind.ANALYTICS),
    Tracker("NPAW Youbora", "Lcom/npaw/analytics/", TrackerKind.ANALYTICS),
    Tracker("GameAnalytics", "Lcom/gameanalytics/", TrackerKind.ANALYTICS),
    Tracker("Crittercism", "Lcom/crittercism/", TrackerKind.ANALYTICS),

    // Záznam relácie — nahrávajú obrazovku, nie len udalosti. Vlastná
    // kategória je v pláne (v1.3); dovtedy sú vedené ako analytika.
    Tracker("Glassbox", "Lcom/glassbox/", TrackerKind.ANALYTICS),
    Tracker("LogRocket", "Lcom/logrocket/", TrackerKind.ANALYTICS),

    // ── Identifikácia zariadenia a detekcia podvodov ──────────────────
    Tracker("ThreatMetrix", "Lcom/threatmetrix/", TrackerKind.FRAUD),
    Tracker("DataDome", "Lco/datadome/", TrackerKind.FRAUD),
    Tracker("HUMAN Security", "Lcom/perimeterx/", TrackerKind.FRAUD),
    Tracker("HUMAN Security", "Lcom/humansecurity/", TrackerKind.FRAUD),

    // ── Hlásenie pádov ────────────────────────────────────────────────
    Tracker("Rollbar", "Lcom/rollbar/", TrackerKind.CRASH),
    // v2.8: výrobca používa balík backtraceio.library (docs.saucelabs.com); starý prefix nič nenašiel
    Tracker("Backtrace", "Lbacktraceio/", TrackerKind.CRASH),
    Tracker("HockeyApp", "Lcom/microsoft/hockeyapp/", TrackerKind.CRASH)
)

/**
 * Verzia zoznamu signatúr. Zvýš ju pri KAŽDOM pridaní, odobraní alebo premenovaní
 * signatúry a pri každej zmene spôsobu, akým skener knižnice hľadá.
 *
 * Prečo: po rozšírení zoznamu by appka pri najbližšom skene nahlásila
 * „pribudli trackery" u desiatok aplikácií, ktoré sa vôbec nezmenili.
 * Nepribudla im knižnica — pribudla signatúra, ktorá ju konečne vidí.
 * Je to ten istý druh klamstva ako falošné „ubudli trackery" z v1.0,
 * len opačným smerom. Prefs si podľa tejto verzie ustráži, ktorým appkám
 * sa po zmene zoznamu obnovuje základňa, a prírastky trackerov v tom
 * jednom skene do logu zmien nezapíše.
 *
 * 1 = v1.0 a v1.1 (112 signatúr)
 * 2 = v1.2 (148 signatúr)
 * 3 = v1.3.1 (počítajú sa len triedy, ktoré APK naozaj obsahuje; mená bez zátvoriek)
 * 4 = v1.3.2 (gms/ads/identifier/ a hms/ads/identifier/ sa už nepovažujú za AdMob / Huawei Ads)
 * 5 = v1.4 (firebase/analytics/connector/ sa už nepovažuje za Firebase Analytics)
 * 6 = v2.0 (zlúčené duplicity: Yandex Metrica→AppMetrica, Appboy→Braze, Piwik→Matomo, PerimeterX→HUMAN Security)
 * 7 = v2.5 (nové AdMob SDK libraries/ads/mobile/sdk/, 149 signatúr; skener číta prefixy do hĺbky 7)
 * 8 = v2.8 (Backtrace backtraceio/ namiesto com/backtraceio/, AdMost aj admost/, nový Appstack; 151 signatúr)
 * 9 = v2.11 (PubMatic, MobileFuse, ironSource poistka, Linkrunner…; 155 signatúr)
 * 10 = v2.14 (Google IMA, NPAW Youbora, Elastic EDOT, Apptentive SDK 6+; 160 signatúr)
 */
const val TRACKER_DB_VERSION = 10

/** `res` = id textu v strings.xml. SK je v 3. páde, pretože veta znie „prístup k …". */
data class PermGroup(val res: Int, val permissions: Set<String>) {
    fun label(s: S) = s.str(res)
}

val SENSITIVE = listOf(
    PermGroup(R.string.group_location, setOf(
        "android.permission.ACCESS_FINE_LOCATION",
        "android.permission.ACCESS_COARSE_LOCATION",
        "android.permission.ACCESS_BACKGROUND_LOCATION")),
    PermGroup(R.string.group_contacts, setOf(
        "android.permission.READ_CONTACTS",
        "android.permission.WRITE_CONTACTS",
        "android.permission.GET_ACCOUNTS")),
    PermGroup(R.string.group_microphone, setOf("android.permission.RECORD_AUDIO")),
    PermGroup(R.string.group_camera, setOf("android.permission.CAMERA")),
    PermGroup(R.string.group_sms, setOf(
        "android.permission.READ_SMS",
        "android.permission.RECEIVE_SMS",
        "android.permission.SEND_SMS")),
    PermGroup(R.string.group_call_log, setOf(
        "android.permission.READ_CALL_LOG",
        "android.permission.WRITE_CALL_LOG")),
    PermGroup(R.string.group_calendar, setOf(
        "android.permission.READ_CALENDAR",
        "android.permission.WRITE_CALENDAR")),
    PermGroup(R.string.group_phone, setOf(
        "android.permission.READ_PHONE_STATE",
        "android.permission.READ_PHONE_NUMBERS")),
    PermGroup(R.string.group_media, setOf(
        "android.permission.READ_EXTERNAL_STORAGE",
        "android.permission.READ_MEDIA_IMAGES",
        "android.permission.READ_MEDIA_VIDEO")),
    PermGroup(R.string.group_activity, setOf(
        "android.permission.ACTIVITY_RECOGNITION",
        "android.permission.BODY_SENSORS")),
    // v1.6: „prístup ku všetkým súborom". Do `granted` sa dostane, len ak
    // AppOps potvrdí, že je naozaj zapnutý (viď toEntry).
    PermGroup(R.string.group_files, setOf("android.permission.MANAGE_EXTERNAL_STORAGE"))
)

fun isSensitive(permission: String): Boolean =
    SENSITIVE.any { permission in it.permissions }

enum class Level { OK, INFO, WARN, ALERT }

/** v2.4: pravidlo, ktoré zvýšilo úroveň (pre vysvetlivku pri štítku); arg = udelené skupiny. */
enum class Rule { ADS_GRANTED, ADS, ANALYTICS_GRANTED, CAPS, TOO_MANY }

data class Finding(val level: Level, val text: String, val rule: Rule? = null, val arg: String = "")

/**
 * @param codeReadable false = v APK nebol žiadny kód (classes*.dex), takže
 *        „0 trackerov" neznamená „čistá", ale „nevieme".
 * @param jsCode časť kódu je v JavaScripte (React Native, Cordova, Capacitor),
 *        ktorý skener nečíta.
 * @param sharedNet meno appky, s ktorou táto zdieľa identitu (sharedUserId)
 *        a ktorá má INTERNET; null = nič také.
 */
fun buildFindings(
    permissions: List<String>,
    granted: Set<String>,
    trackers: List<Tracker>,
    s: S,
    codeReadable: Boolean = true,
    sharedNet: String? = null,
    caps: Set<Cap> = emptySet(),
    isWebApk: Boolean = false,
    jsCode: Boolean = false,
    unwiredAds: Set<String> = emptySet()
): List<Finding> {
    val out = mutableListOf<Finding>()

    // v1.7: stránka uložená na plochu cez Chrome. Samotný balík je prázdny obal
    // bez INTERNET, stránka však beží v Chrome — zelené „nemôže sa pripojiť"
    // by zavádzalo. Audit stránku posúdiť nevie, len to povie.
    if (isWebApk) {
        out.add(Finding(Level.INFO, s.webapkNote))
        return out
    }

    // v1.7: služba dostupnosti a prístup k notifikáciám — najčastejšie cesty
    // krádeže hesiel a SMS kódov. Klávesnica a správca zariadenia sa ukazujú
    // len v detaile (klávesnicu má každý telefón, správcu napr. Nájsť zariadenie).
    val strongCaps = buildList {
        if (Cap.A11Y in caps) add(s.capA11yShort)
        if (Cap.NOTIF in caps) add(s.capNotifShort)
    }
    if (strongCaps.isNotEmpty()) out.add(Finding(Level.WARN, s.capsWarn(strongCaps.joinToString(", ")), Rule.CAPS))

    if ("android.permission.INTERNET" !in permissions) {
        if (sharedNet == null) {
            out.add(Finding(Level.OK, s.noInternet))
            return out
        }
        // Sama internet nemá, ale zdieľa povolenia s appkou, ktorá ho má —
        // posudzuje sa preto ako appka s internetom.
        out.add(Finding(Level.INFO, s.sharedNet(sharedNet)))
    }

    val grantedGroups = SENSITIVE.filter { g ->
        permissions.any { it in g.permissions && it in granted }
    }
    val pendingGroups = SENSITIVE.filter { g ->
        permissions.any { it in g.permissions } && g !in grantedGroups
    }
    val grantedText = grantedGroups.joinToString(", ") { it.label(s) }
    val pendingText = pendingGroups.joinToString(", ") { it.label(s) }

    val marketing = trackers.filter {
        it.kind == TrackerKind.ADS || it.kind == TrackerKind.ATTRIBUTION || it.kind == TrackerKind.MARKETING
    }
    val analytics = trackers.filter { it.kind == TrackerKind.ANALYTICS }
    val crash = trackers.filter { it.kind == TrackerKind.CRASH }
    val fraud = trackers.filter { it.kind == TrackerKind.FRAUD }

    fun names(list: List<Tracker>) = list.joinToString(", ") { it.name }

    // v2.3: overené reklamné knižnice bez stopy v manifeste sa hodnotia mierne (INFO),
    // ostatné ako doteraz. Chýbajúca stopa nie je dôkaz — preto „je možné".
    val unwired = marketing.filter { it.name in unwiredAds }
    val active = marketing.filter { it.name !in unwiredAds }
    if (active.isNotEmpty()) {
        if (grantedGroups.isNotEmpty()) {
            out.add(Finding(Level.ALERT, s.marketingWithGranted(grantedText, names(active)), Rule.ADS_GRANTED, grantedText))
        } else {
            out.add(Finding(Level.WARN, s.marketingOnly(names(active)), Rule.ADS))
        }
    }
    if (unwired.isNotEmpty()) {
        out.add(Finding(Level.INFO, s.adsUnwired(names(unwired))))
    }

    // v1.5: reklamné siete predávajú miesto v aukcii v reálnom čase (RTB).
    // Týmto kanálom bol v 2026 doručovaný spyware bez kliknutia (Citizen Lab,
    // „AdFection"). Appka útok zistiť nevie — len upozorní na kanál.
    if (trackers.any { it.kind == TrackerKind.ADS && it.name !in unwiredAds }) {
        out.add(Finding(Level.INFO, s.rtbNote))
    }

    if (analytics.isNotEmpty()) {
        if (grantedGroups.isNotEmpty()) {
            out.add(Finding(Level.WARN, s.analyticsWithGranted(names(analytics), grantedText), Rule.ANALYTICS_GRANTED, grantedText))
        } else {
            out.add(Finding(Level.INFO, s.analyticsOnly(names(analytics))))
        }
    }

    if (fraud.isNotEmpty()) {
        out.add(Finding(Level.INFO, s.fraud(names(fraud))))
    }

    // v2.13 (Muse): „len hlásenie pádov" neplatí, ak je tam aj fraud knižnica
    if (crash.isNotEmpty() && marketing.isEmpty() && analytics.isEmpty() && fraud.isEmpty()) {
        out.add(Finding(Level.INFO, s.crashOnly(names(crash))))
    }

    if (marketing.size + analytics.size >= 6) {
        out.add(Finding(Level.WARN, s.tooMany(marketing.size + analytics.size, trackers.size), Rule.TOO_MANY))
    }

    if (trackers.isEmpty() && !codeReadable) {
        out.add(Finding(Level.INFO, s.noCode))
    } else if (trackers.isEmpty()) {
        // v1.9: pri kóde v JavaScripte „žiadne známe trackery" platí len pre
        // časť, ktorú skener vidí — preto nie zelené OK.
        out.add(Finding(
            if (grantedGroups.isEmpty() && !jsCode) Level.OK else Level.INFO,
            // v2.14: veta o vlastnom kóde firmy — v tom istom náleze, aby sa nezmenila úroveň
            (if (grantedGroups.isEmpty()) s.noTrackers else s.noTrackersButGranted(grantedText)) + " " + s.noTrackersOwnCode
        ))
    }

    // v1.9: skener číta len dex; trackery napísané v JavaScripte nevidí.
    if (jsCode && codeReadable) {
        out.add(Finding(Level.INFO, s.jsCode))
    }

    if (pendingGroups.isNotEmpty()) {
        out.add(Finding(Level.INFO, s.pending(pendingText)))
    }

    return out
}

/** v2.4: vysvetlivka k štítku — prečo má appka práve túto úroveň. */
fun whyText(findings: List<Finding>, s: S): String {
    val worst = worstLevel(findings)
    val head = s.whyTitle(s.level(worst))
    val body = when (worst) {
        Level.ALERT, Level.WARN -> findings.filter { it.level == worst && it.rule != null }
            .map { f ->
                when (f.rule!!) {
                    Rule.ADS_GRANTED -> s.whyAdsGranted(f.arg)
                    Rule.ADS -> s.whyAds
                    Rule.ANALYTICS_GRANTED -> s.whyAnalyticsGranted(f.arg)
                    Rule.CAPS -> s.whyCaps
                    Rule.TOO_MANY -> s.whyTooMany
                }
            }.distinct().joinToString("\n") { "• $it" }
        Level.INFO -> s.whyInfo
        Level.OK -> s.whyOk
    }
    val scale = s.whyScale(s.level(Level.ALERT), s.level(Level.WARN), s.level(Level.INFO), s.level(Level.OK))
    return "$head\n$body\n\n$scale"
}

/**
 * v2.5: „Čo s tým" — praktické kroky k nálezom. Len to, čo človek naozaj vie urobiť
 * a čo sa dá overiť; žiadne „zablokuj tracker". Prázdny zoznam = sekcia sa neukáže.
 */
fun todoSteps(findings: List<Finding>, permissions: List<String>, granted: Set<String>, isSystem: Boolean, s: S): List<String> {
    val rules = findings.mapNotNull { it.rule }.toSet()
    val grantedGroups = SENSITIVE.filter { g -> permissions.any { it in g.permissions && it in granted } }
    val out = mutableListOf<String>()
    if ((Rule.ADS_GRANTED in rules || Rule.ANALYTICS_GRANTED in rules) && grantedGroups.isNotEmpty()) {
        out += s.todoRevoke(grantedGroups.joinToString(", ") { it.label(s) })
        if (grantedGroups.any { it.res == R.string.group_location }) out += s.todoLocation
    }
    if (Rule.ADS in rules || Rule.ADS_GRANTED in rules) out += s.todoAdId
    if (Rule.CAPS in rules) out += s.todoCaps
    if (Rule.TOO_MANY in rules && !isSystem) out += s.todoTooMany
    return out
}

fun worstLevel(findings: List<Finding>): Level =
    findings.maxByOrNull { it.level.ordinal }?.level ?: Level.OK