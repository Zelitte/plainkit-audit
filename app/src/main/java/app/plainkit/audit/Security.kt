package app.plainkit.audit

import android.content.Context
import android.content.pm.PackageManager
import android.os.Build
import java.io.ByteArrayInputStream
import java.security.KeyStore
import java.security.MessageDigest
import java.security.cert.CertificateFactory
import java.security.cert.X509Certificate
import javax.security.auth.x500.X500Principal

/*
 * v2.6: kontroly „proti útočníkom" — všetko offline, bez nového povolenia.
 *
 * 1. Podpisové kľúče: verejné testovacie kľúče AOSP a platform kľúče výrobcov, ktoré
 *    unikli. Appka podpísaná takým kľúčom môže pochádzať od kohokoľvek; systém podpísaný
 *    takým kľúčom prijme cudziu appku s rovnakým podpisom ako svoju (android.uid.system).
 * 2. Certifikáty CA pridané používateľom (môžu slúžiť na odpočúvanie šifrovanej prevádzky).
 */

/**
 * Verejné testovacie certifikáty AOSP: build/target/product/security/<meno>.x509.pem,
 * SHA-256 z DER. Spočítané 9. 12. 2026 z aosp-mirror/platform_build (vetva main);
 * testkey a platform nezávisle potvrdené vo verejných vydaniach appiek, ktoré nimi
 * podpisujú (GitHub, 9. 12. 2026).
 */
internal val AOSP_TEST_CERTS: Map<String, String> = mapOf(
    "a40da80a59d170caa950cf15c18c454d47a39b26989d8b640ecd745ba71bf5dc" to "testkey",
    "c8a2e9bccf597c2fb6dc66bee293fc13f2fc47ec77bc6b2b0d52c11f51192ab8" to "platform",
    "28bbfe4a7b97e74681dc55c2fbb6ccb8d6c74963733f6af6ae74d8c3a6e879fd" to "shared",
    "465983f7791f2abeb43ea2cbdc7f21a8260b72bc08a55c839fc1a43bc741a81e" to "media",
    "e1dbadce60dc080d15b58a014b0dcf9400e24de23fa00b287a5a982bfebda2ee" to "networkstack",
    "abf21f9e2af1d881cc673fddcefa6ed9c269a437bd64b279cf45844cfd589126" to "sdk_sandbox",
    "a6ccc500ff0e7421200eb66a7fe174ef1b00e52ca91727070cbedf061ff76c35" to "bluetooth",
    "fae9122a8721d6e2a196d2224dffcf773c9127e2bb956cbddb40b009192ffdfd" to "nfc",
    // v2.8: CTS test oprávnení operátora cez SIM; .pk8 je verejný vedľa neho (overené 14. 12. 2026 2× nezávisle)
    "ce7b2b47ae2b7552c8f92cc29124279883041fb623a5f194a82c9bf15d492aa0" to "cts_uicc_2021"
)

/**
 * Platform certifikáty výrobcov, ktorými Google (Ł. Siewierski, APVI, zverejnené
 * 30. 11. 2022) našiel podpísaný malvér — vlastník kľúča ho teda nemá pod kontrolou.
 * Zoznam 10 odtlačkov overený 9. 12. 2026 v dvoch nezávislých zdrojoch so zhodou
 * všetkých 10: mvt-project/mvt-indicators issue #17 a cybersecuritynews.com
 * („Hackers Sign Android Malware…"). Pozn.: aspoň jeden (Samsung, 34df…) sa podľa
 * APKMirror používa na podpis Samsung appiek aj v roku 2026 — preto sa kontroluje len
 * systém (balík „android") a NEsystémové appky, nie predinštalované appky výrobcu.
 */
internal val LEAKED_PLATFORM_CERTS: Set<String> = setOf(
    "2464ddfefa071f268ea7667123df05ead2293272ff2a64d9cee021c38b46c6af",
    "2bfa22964760a25d99ab9a14910e44fe2063b51d5b4ac2e4282573ce94996aa3",
    "34df0e7a9f1cf1892e45c056b4973cd81ccf148a4050d11aea4ac5a65f900a42",
    "369c38b18401ea16785f11720e37d7a2bc5a4d209e76955c0858ea469ad62fdf",
    "4274243d7a954ac6482866f0cc67ca1843ca94d68a0ee53f837d6740a8134421",
    "5304915c4bb7baca28776231993996fde1baffcbbe6500fb0fc7f2d3a2888cb7",
    "9200c550f2374706eff37e3a8674bc03aeba8b25c052de638972ab94365af0a2",
    "9fc510e167d8d312e758273285414e77edac9fed944741f5682be92501f095d4",
    "a7a0e10a61a5af93624376df60e9def9436358f50aa6174e5423633b856e2be1",
    "b01dcea669eefdd991fc6a24678a8b6e6a6d0ad8986950328c69d0eea1dec0d5"
)

internal enum class KeyKind { TEST, LEAKED }

internal fun keyKind(sha: String): KeyKind? = when (sha) {
    in AOSP_TEST_CERTS -> KeyKind.TEST
    in LEAKED_PLATFORM_CERTS -> KeyKind.LEAKED
    else -> null
}

internal fun sha256Hex(bytes: ByteArray): String = sha256(bytes)

private fun sha256(bytes: ByteArray): String =
    MessageDigest.getInstance("SHA-256").digest(bytes).joinToString("") { "%02x".format(it) }

/**
 * SÚČASNÉ podpisové certifikáty balíka (DER). Pri rotácii kľúča (APK Signature Scheme v3)
 * len posledný v histórii — podľa dokumentácie SigningInfo je pôvodný na indexe 0 a súčasný
 * na poslednom. Pri viacerých podpisovateľoch všetci. Chyba → prázdne.
 */
internal fun signerCerts(pm: PackageManager, pkg: String): List<ByteArray> = runCatching {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
        val si = pm.getPackageInfo(pkg, PackageManager.GET_SIGNING_CERTIFICATES).signingInfo
            ?: return@runCatching emptyList()
        val certs = if (si.hasMultipleSigners()) si.apkContentsSigners?.toList().orEmpty()
                    else listOfNotNull(si.signingCertificateHistory?.lastOrNull())
        certs.map { it.toByteArray() }
    } else {
        @Suppress("DEPRECATION")
        pm.getPackageInfo(pkg, PackageManager.GET_SIGNATURES).signatures
            ?.map { it.toByteArray() }.orEmpty()
    }
}.getOrDefault(emptyList())

/** SHA-256 súčasných podpisových certifikátov balíka (viď signerCerts). */
internal fun signerShas(pm: PackageManager, pkg: String): List<String> =
    signerCerts(pm, pkg).map { sha256(it) }

/**
 * v2.7: vývojársky testovací (debug) certifikát. Android Studio / SDK ho vytvorí každému
 * vývojárovi zvlášť (~/.android/debug.keystore), preto ho nespoznáme podľa odtlačku, ale
 * podľa mena v certifikáte: štandardne „CN=Android Debug, O=Android, C=US". Google Play
 * appky podpísané v režime ladenia neprijíma, takže taká appka prišla mimo Play a nevieme,
 * kto ju vytvoril. Chyba pri čítaní → false (radšej nič nehlásiť).
 */
internal fun isDebugCert(der: ByteArray): Boolean = runCatching {
    val cert = CertificateFactory.getInstance("X.509")
        .generateCertificate(ByteArrayInputStream(der)) as X509Certificate
    // RFC 2253: „CN=Android Debug,O=Android,C=US" — porovnávame celé CN, nie podreťazec
    cert.subjectX500Principal.getName(X500Principal.RFC2253)
        .split(',').any { it.trim() == "CN=Android Debug" }
}.getOrDefault(false)

/** Odtlačok podpisu tejto kópie auditu (Nastavenia) — na porovnanie s webom. */
internal fun ownCertSha(ctx: Context): String? =
    signerShas(ctx.packageManager, ctx.packageName).firstOrNull()

/** Odtlačok v skupinách po 4 znakoch, nech sa dá porovnávať okom. */
internal fun groupHex(sha: String): String = sha.chunked(4).joinToString(" ")

/**
 * Počet certifikátov CA pridaných používateľom (alebo správcom). Systémový úložný
 * priestor „AndroidCAStore" ich vedie pod aliasmi „user:…", systémové pod „system:…".
 * Nepotrebuje povolenie. null = nedá sa zistiť.
 */
internal fun userCaCount(): Int? = runCatching {
    val ks = KeyStore.getInstance("AndroidCAStore")
    ks.load(null)
    ks.aliases().toList().count { it.startsWith("user:") }
}.getOrNull()
