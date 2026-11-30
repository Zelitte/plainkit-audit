package app.plainkit.audit

/**
 * v2.5: export zoznamu do CSV. Súbor vyberie používateľ v systémovom okne „Uložiť ako"
 * (Storage Access Framework) — appka na to nepotrebuje žiadne povolenie a nič neodosiela.
 *
 * Hlavičky sú anglické a hodnoty povolení surové (android.permission.…), aby sa súbor dal
 * spracovať strojovo a porovnávať medzi telefónmi; úroveň je v jazyku appky, ako na obrazovke.
 * Neoskenované appky majú prázdnu úroveň aj trackery (nie „0" — to by klamalo).
 */
internal fun exportCsv(
    apps: List<AppEntry>,
    scanned: Map<String, List<Tracker>>,
    noCode: Set<String>,
    jsCode: Set<String>,
    unwired: Map<String, Set<String>>,
    s: S
): String {
    val sb = StringBuilder("﻿") // BOM — Excel inak pokazí diakritiku
    sb.append(listOf(
        "app", "package", "system", "scanned", "level", "trackers",
        "granted_sensitive", "requested_sensitive_not_granted", "special_access",
        "permissions_total", "version_code"
    ).joinToString(",")).append("\r\n")
    for (app in apps) {
        val trackers = scanned[app.packageName]
        val level = trackers?.let {
            worstLevel(buildFindings(app.permissions, app.granted, it, s,
                app.packageName !in noCode, app.sharedNet, app.caps, app.isWebApk,
                app.packageName in jsCode, unwired[app.packageName].orEmpty()))
        }
        val sensitive = app.permissions.filter { isSensitive(it) }
        val row = listOf(
            app.label,
            app.packageName,
            if (app.isSystem) "yes" else "no",
            if (trackers != null) "yes" else "no",
            level?.let { s.level(it) } ?: "",
            trackers?.joinToString("; ") { "${it.name} [${it.kind}]" } ?: "",
            sensitive.filter { it in app.granted }.joinToString("; "),
            sensitive.filter { it !in app.granted }.joinToString("; "),
            app.caps.joinToString("; ") { capKey(it) },
            app.permissions.size.toString(),
            app.versionCode.toString()
        )
        sb.append(row.joinToString(",") { csvField(it) }).append("\r\n")
    }
    return sb.toString()
}

private fun capKey(c: Cap) = when (c) {
    Cap.A11Y -> "accessibility"
    Cap.NOTIF -> "notification_access"
    Cap.IME -> "keyboard"
    Cap.ADMIN -> "device_admin"
}

/** RFC 4180: pole v úvodzovkách, úvodzovky zdvojené. Vzorce (=, +, -, @) neutralizuje apostrof. */
private fun csvField(v: String): String {
    val safe = if (v.isNotEmpty() && v[0] in "=+-@") "'$v" else v
    return "\"" + safe.replace("\"", "\"\"") + "\""
}
