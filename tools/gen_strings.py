# Generuje res/values*/strings.xml pre plainkit. audit.
# Poradie jazykov v každom riadku: sk, en, de, fr, es, it (čínština zvlášť v strings_zh.py)
import os, sys

LANGS = ["sk", "en", "de", "fr", "es", "it"]
# values/ (bez prípony) = záložný jazyk, keď by sa nič nenašlo -> angličtina
FOLDER = {"en": "values", "sk": "values-sk", "de": "values-de",
          "fr": "values-fr", "es": "values-es", "it": "values-it"}

S = {}
def s(key, *vals):
    assert len(vals) == 6, key
    S[key] = vals

# ── obrazovka so zoznamom ──
s("search_label", "Hľadať aplikáciu", "Search apps", "Apps durchsuchen", "Rechercher une app", "Buscar apps", "Cerca app")
s("clear", "Zrušiť", "Clear", "Löschen", "Effacer", "Borrar", "Cancella")
s("scan_all", "Skenovať všetky", "Scan all", "Alle scannen", "Tout analyser", "Analizar todas", "Analizza tutte")
s("scanning_one", "Skenujem…", "Scanning…", "Wird gescannt…", "Analyse…", "Analizando…", "Analisi in corso…")
s("scan_progress", "Skenujem %1$d/%2$d…", "Scanning %1$d/%2$d…", "Scanne %1$d/%2$d…", "Analyse %1$d/%2$d…", "Analizando %1$d/%2$d…", "Analisi %1$d/%2$d…")
s("scan_failed",
  "Appku sa nepodarilo prečítať. Skús to neskôr — výsledok sa neuložil.",
  "Could not read this app. Try again later — nothing was saved.",
  "Die App konnte nicht gelesen werden. Versuch es später — es wurde nichts gespeichert.",
  "Impossible de lire cette app. Réessaie plus tard — rien n'a été enregistré.",
  "No se pudo leer esta app. Inténtalo más tarde; no se ha guardado nada.",
  "Impossibile leggere questa app. Riprova più tardi — non è stato salvato nulla.")
s("tile_apps", "aplikácií", "apps", "Apps", "apps", "apps", "app")
s("tile_system", "systémových", "system", "System", "système", "sistema", "di sistema")
s("tile_all", "spolu", "total", "gesamt", "au total", "en total", "in totale")
s("tag_preinstalled", "PREDINŠTALOVANÁ", "PREINSTALLED", "VORINSTALLIERT", "PRÉINSTALLÉE", "PREINSTALADA", "PREINSTALLATA")
s("origin_title", "PÔVOD", "SOURCE", "HERKUNFT", "PROVENANCE", "ORIGEN", "PROVENIENZA")
s("origin_system",
  "prišla s telefónom (súčasť systému)",
  "came with the phone (part of the system)",
  "war auf dem Telefon vorinstalliert (Teil des Systems)",
  "fournie avec le téléphone (fait partie du système)",
  "venía con el teléfono (parte del sistema)",
  "fornita con il telefono (parte del sistema)")
s("origin_play", "z Obchodu Google Play", "from the Google Play Store", "aus dem Google Play Store", "depuis le Google Play Store", "de Google Play Store", "dal Google Play Store")
s("origin_manual",
  "nainštalovaná ručne mimo obchodu (súbor APK)",
  "installed manually outside a store (APK file)",
  "manuell außerhalb eines Stores installiert (APK-Datei)",
  "installée manuellement hors d'un store (fichier APK)",
  "instalada manualmente fuera de una tienda (archivo APK)",
  "installata manualmente fuori da uno store (file APK)")
s("origin_other", "z iného obchodu: %1$s", "from another store: %1$s", "aus einem anderen Store: %1$s", "depuis un autre store : %1$s", "de otra tienda: %1$s", "da un altro store: %1$s")
s("open_settings", "Otvoriť nastavenia aplikácie", "Open app settings", "App-Einstellungen öffnen", "Ouvrir les paramètres de l'app", "Abrir ajustes de la app", "Apri impostazioni dell'app")
s("how_to_remove", "Ako ju odstrániť", "How to remove it", "So entfernst du sie", "Comment la supprimer", "Cómo eliminarla", "Come rimuoverla")
s("remove_intro",
  "Systémovú aplikáciu často nejde odinštalovať v nastaveniach — najprv skús tlačidlo Vypnúť. Ak chýba, dá sa odstrániť pre tvojho používateľa z počítača cez ADB (ladenie USB). Je to vratné. Odstránenie nesprávnej systémovej služby môže narušiť funkcie telefónu; ak si nie si istý, čo appka robí, nechaj ju tak.",
  "A system app often cannot be uninstalled in Settings — try the Disable button first. If it is missing, you can remove it for your user from a computer via ADB (USB debugging). This is reversible. Removing the wrong system service can break phone features; if you are not sure what the app does, leave it alone.",
  "Eine System-App lässt sich in den Einstellungen oft nicht deinstallieren — versuch zuerst die Schaltfläche Deaktivieren. Fehlt sie, kannst du die App über ADB (USB-Debugging) vom Computer aus für deinen Nutzer entfernen. Das ist umkehrbar. Wer den falschen Systemdienst entfernt, kann Funktionen des Telefons beeinträchtigen; wenn du nicht sicher bist, was die App tut, lass sie in Ruhe.",
  "Une app système ne peut souvent pas être désinstallée dans les paramètres — essaie d'abord le bouton Désactiver. S'il manque, tu peux la supprimer pour ton utilisateur depuis un ordinateur via ADB (débogage USB). C'est réversible. Supprimer le mauvais service système peut casser des fonctions du téléphone ; si tu n'es pas sûr de ce que fait l'app, laisse-la.",
  "Una app del sistema a menudo no se puede desinstalar en los ajustes; prueba primero el botón Desactivar. Si no aparece, puedes eliminarla para tu usuario desde un ordenador mediante ADB (depuración USB). Es reversible. Eliminar el servicio del sistema equivocado puede romper funciones del teléfono; si no sabes con seguridad qué hace la app, déjala.",
  "Spesso un'app di sistema non si può disinstallare dalle impostazioni — prova prima il pulsante Disattiva. Se manca, puoi rimuoverla per il tuo utente da un computer tramite ADB (debug USB). È reversibile. Rimuovere il servizio di sistema sbagliato può compromettere funzioni del telefono; se non sei sicuro di cosa faccia l'app, lasciala stare.")
s("remove_cmd", "Odstrániť:", "Remove:", "Entfernen:", "Supprimer :", "Eliminar:", "Rimuovi:")
s("restore_cmd", "Vrátiť späť:", "Undo:", "Rückgängig:", "Annuler :", "Deshacer:", "Annulla:")
s("copy", "Kopírovať", "Copy", "Kopieren", "Copier", "Copiar", "Copia")
s("copied", "Skopírované", "Copied", "Kopiert", "Copié", "Copiado", "Copiato")
s("changes_title", "ČO SA ZMENILO", "WHAT CHANGED", "WAS SICH GEÄNDERT HAT", "CE QUI A CHANGÉ", "QUÉ HA CAMBIADO", "COSA È CAMBIATO")
s("permissions_title", "ČO APPKA MÔŽE", "WHAT THE APP CAN ACCESS", "WORAUF DIE APP ZUGREIFEN KANN", "CE À QUOI L'APP A ACCÈS", "A QUÉ PUEDE ACCEDER LA APP", "A COSA PUÒ ACCEDERE L'APP")
s("no_named_perms",
  "Nežiada nič, čo by sa dalo zrozumiteľne pomenovať.",
  "It requests nothing that can be named in plain language.",
  "Sie fordert nichts an, was sich verständlich benennen lässt.",
  "Elle ne demande rien qui puisse être nommé simplement.",
  "No solicita nada que pueda nombrarse de forma sencilla.",
  "Non richiede nulla che si possa descrivere in parole semplici.")
s("mark_granted", "UDELENÉ", "GRANTED", "ERTEILT", "ACCORDÉE", "CONCEDIDO", "CONCESSA")
s("mark_not_granted", "neudelené", "not granted", "nicht erteilt", "non accordée", "no concedido", "non concessa")
s("mark_install", "automaticky pri inštalácii", "automatic at install", "automatisch bei der Installation", "automatique à l'installation", "automático al instalar", "automatica all'installazione")
s("mark_special", "povoľuje sa zvlášť", "enabled separately", "wird separat erlaubt", "autorisée séparément", "se activa por separado", "si abilita separatamente")
s("hide_tech", "skryť technické povolenia", "hide technical permissions", "technische Berechtigungen ausblenden", "masquer les autorisations techniques", "ocultar permisos técnicos", "nascondi autorizzazioni tecniche")

# ── úrovne ──
s("level_alert", "POZOR", "WARNING", "WARNUNG", "ATTENTION", "ATENCIÓN", "ATTENZIONE")
s("level_warn", "VŠIMNI SI", "NOTICE", "HINWEIS", "À NOTER", "AVISO", "NOTA")
s("level_info", "INFO", "INFO", "INFO", "INFO", "INFO", "INFO")
s("level_ok", "OK", "OK", "OK", "OK", "OK", "OK")

# ── nálezy ──
s("no_internet",
  "Nežiada prístup na internet — sama sa naň pripojiť nemôže.",
  "Does not request internet access — it cannot connect to the internet on its own.",
  "Fordert keinen Internetzugriff an — sie kann sich nicht selbst mit dem Internet verbinden.",
  "Ne demande pas l'accès à Internet — elle ne peut pas s'y connecter elle-même.",
  "No solicita acceso a Internet: no puede conectarse por sí misma.",
  "Non richiede l'accesso a Internet: non può connettersi da sola.")
# %1$s = skupiny povolení, %2$s = názvy SDK
s("marketing_with_granted",
  "Má udelený prístup %1$s a zároveň obsahuje reklamné/marketingové SDK (%2$s). Práve tu môžu citlivé údaje skončiť v reklamnej sieti.",
  "Has been granted access to %1$s and also contains advertising/marketing SDKs (%2$s). This is where sensitive data can end up in an ad network.",
  "Hat Zugriff auf %1$s und enthält zugleich Werbe-/Marketing-SDKs (%2$s). Genau hier können sensible Daten in einem Werbenetzwerk landen.",
  "A accès à %1$s et contient aussi des SDK publicitaires/marketing (%2$s). C'est ici que des données sensibles peuvent finir dans un réseau publicitaire.",
  "Tiene acceso a %1$s y además contiene SDK de publicidad/marketing (%2$s). Aquí es donde los datos sensibles pueden acabar en una red publicitaria.",
  "Ha accesso a %1$s e contiene anche SDK pubblicitari/di marketing (%2$s). È qui che i dati sensibili possono finire in una rete pubblicitaria.")
s("marketing_only",
  "Obsahuje reklamné/marketingové SDK (%1$s). Tvoje správanie v appke sa spája s reklamným profilom.",
  "Contains advertising/marketing SDKs (%1$s). Your behaviour in the app is tied to an advertising profile.",
  "Enthält Werbe-/Marketing-SDKs (%1$s). Dein Verhalten in der App wird mit einem Werbeprofil verknüpft.",
  "Contient des SDK publicitaires/marketing (%1$s). Ton comportement dans l'app est relié à un profil publicitaire.",
  "Contiene SDK de publicidad/marketing (%1$s). Tu comportamiento en la app se vincula a un perfil publicitario.",
  "Contiene SDK pubblicitari/di marketing (%1$s). Il tuo comportamento nell'app viene collegato a un profilo pubblicitario.")
# %1$s = názvy SDK, %2$s = skupiny povolení
s("analytics_with_granted",
  "Obsahuje analytické SDK (%1$s) a má udelený prístup %2$s. Analytika tieto údaje sama neodosiela, ale appka ich má k dispozícii — kombinácia stojí za pozornosť.",
  "Contains analytics SDKs (%1$s) and has been granted access to %2$s. Analytics does not send this data by itself, but the app has it available — the combination is worth noticing.",
  "Enthält Analyse-SDKs (%1$s) und hat Zugriff auf %2$s. Die Analyse sendet diese Daten nicht von selbst, aber die App hat sie zur Verfügung — die Kombination verdient Aufmerksamkeit.",
  "Contient des SDK d'analyse (%1$s) et a accès à %2$s. L'analyse n'envoie pas ces données d'elle-même, mais l'app les a à disposition — la combinaison mérite attention.",
  "Contiene SDK de analítica (%1$s) y tiene acceso a %2$s. La analítica no envía estos datos por sí sola, pero la app los tiene a su alcance; la combinación merece atención.",
  "Contiene SDK di analisi (%1$s) e ha accesso a %2$s. L'analisi non invia questi dati da sola, ma l'app li ha a disposizione — la combinazione merita attenzione.")
s("analytics_only",
  "Obsahuje analytické SDK (%1$s). Odosiela, čo v appke robíš — nie nutne obsah, ale správanie.",
  "Contains analytics SDKs (%1$s). It reports what you do in the app — not necessarily the content, but the behaviour.",
  "Enthält Analyse-SDKs (%1$s). Sie melden, was du in der App tust — nicht unbedingt Inhalte, aber das Verhalten.",
  "Contient des SDK d'analyse (%1$s). Ils rapportent ce que tu fais dans l'app — pas forcément le contenu, mais le comportement.",
  "Contiene SDK de analítica (%1$s). Informan de lo que haces en la app: no necesariamente el contenido, pero sí el comportamiento.",
  "Contiene SDK di analisi (%1$s). Riferiscono cosa fai nell'app — non necessariamente i contenuti, ma il comportamento.")
s("fraud",
  "Obsahuje nástroje na detekciu podvodov (%1$s). Zbierajú signály o zariadení a správaní, ale účelom je ochrana účtu, nie reklama.",
  "Contains fraud-detection tools (%1$s). They collect device and behaviour signals, but the purpose is account protection, not advertising.",
  "Enthält Werkzeuge zur Betrugserkennung (%1$s). Sie sammeln Geräte- und Verhaltenssignale, dienen aber dem Kontoschutz, nicht der Werbung.",
  "Contient des outils de détection de fraude (%1$s). Ils collectent des signaux sur l'appareil et le comportement, mais servent à protéger le compte, pas à la publicité.",
  "Contiene herramientas de detección de fraude (%1$s). Recogen señales del dispositivo y del comportamiento, pero su fin es proteger la cuenta, no la publicidad.",
  "Contiene strumenti antifrode (%1$s). Raccolgono segnali sul dispositivo e sul comportamento, ma servono a proteggere l'account, non alla pubblicità.")
s("crash_only",
  "Obsahuje len hlásenie pádov (%1$s). Bežná vývojárska prax, nie sledovanie na reklamu.",
  "Contains only crash reporting (%1$s). Common development practice, not ad tracking.",
  "Enthält nur Absturzberichte (%1$s). Übliche Entwicklerpraxis, kein Werbe-Tracking.",
  "Contient uniquement des rapports de plantage (%1$s). Pratique courante des développeurs, pas du pistage publicitaire.",
  "Solo contiene informes de fallos (%1$s). Práctica habitual de desarrollo, no rastreo publicitario.",
  "Contiene solo la segnalazione dei crash (%1$s). Prassi comune degli sviluppatori, non tracciamento pubblicitario.")
s("too_many",
  "Obsahuje %1$d reklamných a analytických knižníc od rôznych firiem — nadpriemerne veľa.",
  "Contains %1$d advertising and analytics libraries from different companies — above average.",
  "Enthält %1$d Werbe- und Analysebibliotheken verschiedener Firmen — überdurchschnittlich viele.",
  "Contient %1$d bibliothèques publicitaires et d'analyse de différentes entreprises — plus que la moyenne.",
  "Contiene %1$d bibliotecas de publicidad y analítica de distintas empresas: más de lo habitual.",
  "Contiene %1$d librerie pubblicitarie e di analisi di aziende diverse — più della media.")
# v2.0: keď sú medzi trackermi aj iné (hlásenie pádov, ochrana pred podvodmi), počet v hlavičke je väčší —
# veta to musí povedať, inak „12 trackerov" vs. „11 knižníc" mätie
s("too_many_of",
  "Z %2$d knižníc je %1$d reklamných alebo analytických, od rôznych firiem — nadpriemerne veľa.",
  "Of %2$d libraries, %1$d are advertising or analytics, from different companies — above average.",
  "Von %2$d Bibliotheken sind %1$d Werbe- oder Analysebibliotheken verschiedener Firmen — überdurchschnittlich viele.",
  "Sur %2$d bibliothèques, %1$d sont publicitaires ou d'analyse, de différentes entreprises — plus que la moyenne.",
  "De %2$d bibliotecas, %1$d son de publicidad o analítica, de distintas empresas: más de lo habitual.",
  "Su %2$d librerie, %1$d sono pubblicitarie o di analisi, di aziende diverse — più della media.")
s("no_trackers", "Žiadne známe trackery.", "No known trackers.", "Keine bekannten Tracker.", "Aucun traceur connu.", "Ningún rastreador conocido.", "Nessun tracker noto.")
s("no_trackers_but_granted",
  "Má udelený prístup %1$s, ale neobsahuje žiadny známy tracker.",
  "Has been granted access to %1$s, but contains no known tracker.",
  "Hat Zugriff auf %1$s, enthält aber keinen bekannten Tracker.",
  "A accès à %1$s, mais ne contient aucun traceur connu.",
  "Tiene acceso a %1$s, pero no contiene ningún rastreador conocido.",
  "Ha accesso a %1$s, ma non contiene tracker noti.")
s("pending",
  "Žiada aj prístup %1$s, ten však zatiaľ udelený nemá. Ak mu ho povolíš, posúdenie sa zmení.",
  "It also requests access to %1$s, but has not been granted it. If you allow it, this assessment will change.",
  "Fordert auch Zugriff auf %1$s, hat ihn aber noch nicht erhalten. Wenn du ihn erlaubst, ändert sich die Bewertung.",
  "Demande aussi l'accès à %1$s, mais ne l'a pas encore obtenu. Si tu l'autorises, l'évaluation changera.",
  "También solicita acceso a %1$s, pero aún no lo tiene. Si lo permites, la valoración cambiará.",
  "Richiede anche l'accesso a %1$s, ma non l'ha ancora ottenuto. Se lo consenti, la valutazione cambierà.")

# ── log zmien ──
s("change_trackers_added", "pribudli trackery: %1$s", "trackers added: %1$s", "neue Tracker: %1$s", "traceurs ajoutés : %1$s", "rastreadores añadidos: %1$s", "tracker aggiunti: %1$s")
s("change_trackers_removed", "ubudli trackery: %1$s", "trackers removed: %1$s", "entfernte Tracker: %1$s", "traceurs retirés : %1$s", "rastreadores eliminados: %1$s", "tracker rimossi: %1$s")
s("change_perms_added", "pribudli povolenia: %1$s", "permissions added: %1$s", "neue Berechtigungen: %1$s", "autorisations ajoutées : %1$s", "permisos añadidos: %1$s", "autorizzazioni aggiunte: %1$s")
s("change_perms_removed", "ubudli povolenia: %1$s", "permissions removed: %1$s", "entfernte Berechtigungen: %1$s", "autorisations retirées : %1$s", "permisos eliminados: %1$s", "autorizzazioni rimosse: %1$s")
s("change_tech", "technické: %1$s", "technical: %1$s", "technisch: %1$s", "techniques : %1$s", "técnicos: %1$s", "tecniche: %1$s")

# ── nastavenia ──
s("settings", "Nastavenia", "Settings", "Einstellungen", "Paramètres", "Ajustes", "Impostazioni")
s("back", "Späť", "Back", "Zurück", "Retour", "Atrás", "Indietro")
s("language_title", "JAZYK", "LANGUAGE", "SPRACHE", "LANGUE", "IDIOMA", "LINGUA")
s("data_title", "ÚDAJE", "DATA", "DATEN", "DONNÉES", "DATOS", "DATI")
s("clear_changes", "Vymazať log zmien", "Clear change log", "Änderungsprotokoll löschen", "Effacer l'historique des changements", "Borrar registro de cambios", "Cancella registro modifiche")
s("clear_scans", "Vymazať výsledky skenov", "Clear scan results", "Scan-Ergebnisse löschen", "Effacer les résultats d'analyse", "Borrar resultados de análisis", "Cancella risultati delle analisi")
s("clear_scans_note",
  "Zmaže aj základňu na porovnávanie — po ňom prvý sken nemá s čím porovnávať.",
  "This also deletes the comparison baseline — after it, the first scan has nothing to compare against.",
  "Löscht auch die Vergleichsbasis — danach hat der erste Scan nichts zum Vergleichen.",
  "Supprime aussi la base de comparaison — ensuite, la première analyse n'aura rien à comparer.",
  "También borra la base de comparación: después, el primer análisis no tendrá con qué comparar.",
  "Cancella anche la base di confronto — dopo, la prima analisi non avrà nulla con cui confrontarsi.")
s("show_intro", "Znova zobraziť úvodnú obrazovku", "Show the intro screen again", "Startbildschirm erneut anzeigen", "Revoir l'écran d'accueil", "Mostrar de nuevo la pantalla de inicio", "Mostra di nuovo la schermata iniziale")
s("cleared", "Vymazané.", "Cleared.", "Gelöscht.", "Effacé.", "Borrado.", "Cancellato.")
s("about_title", "O APLIKÁCII", "ABOUT", "ÜBER DIE APP", "À PROPOS", "ACERCA DE", "INFORMAZIONI")
s("about_text",
  "Celá analýza prebieha v telefóne. Appka číta nainštalované aplikácie, hľadá v ich kóde známe sledovacie knižnice a spája to s povoleniami. Nič neodosiela.\n\nAppka hovorí, čo je v kóde prítomné — nie čo sa práve deje. Zoznam signatúr nie je úplný, takže skôr podhodnocuje, než preháňa.",
  "The whole analysis runs on your phone. The app reads installed applications, looks for known tracking libraries in their code and combines that with permissions. Nothing is uploaded.\n\nThe app reports what is present in the code — not what is happening right now. The signature list is not complete, so it under-reports rather than exaggerates.",
  "Die gesamte Analyse läuft auf deinem Telefon. Die App liest installierte Anwendungen, sucht in ihrem Code nach bekannten Tracking-Bibliotheken und verknüpft das mit den Berechtigungen. Es wird nichts hochgeladen.\n\nDie App zeigt, was im Code vorhanden ist — nicht, was gerade passiert. Die Signaturliste ist nicht vollständig, daher untertreibt sie eher, als dass sie übertreibt.",
  "Toute l'analyse se fait sur ton téléphone. L'app lit les applications installées, cherche dans leur code des bibliothèques de pistage connues et croise cela avec les autorisations. Rien n'est envoyé.\n\nL'app indique ce qui est présent dans le code — pas ce qui se passe en ce moment. La liste de signatures n'est pas complète : elle sous-estime plutôt qu'elle n'exagère.",
  "Todo el análisis se hace en tu teléfono. La app lee las aplicaciones instaladas, busca en su código bibliotecas de rastreo conocidas y lo cruza con los permisos. No se envía nada.\n\nLa app muestra lo que está presente en el código, no lo que ocurre en este momento. La lista de firmas no está completa, así que tiende a quedarse corta antes que a exagerar.",
  "Tutta l'analisi avviene sul tuo telefono. L'app legge le applicazioni installate, cerca nel loro codice librerie di tracciamento note e incrocia il risultato con le autorizzazioni. Non viene inviato nulla.\n\nL'app indica ciò che è presente nel codice — non ciò che sta succedendo adesso. L'elenco delle firme non è completo, quindi tende a sottostimare piuttosto che a esagerare.")
s("privacy_policy", "Zásady ochrany súkromia", "Privacy policy", "Datenschutzerklärung", "Politique de confidentialité", "Política de privacidad", "Informativa sulla privacy")
s("report_link", "Nahlásiť nesprávny nález", "Report an incorrect finding", "Falschen Befund melden", "Signaler un résultat erroné", "Informar de un resultado incorrecto", "Segnala un risultato errato")
s("report_note",
  "Otvorí GitHub v prehliadači (vyžaduje účet). Appka sama nič neodosiela.",
  "Opens GitHub in the browser (account required). The app itself sends nothing.",
  "Öffnet GitHub im Browser (Konto erforderlich). Die App selbst sendet nichts.",
  "Ouvre GitHub dans le navigateur (compte requis). L'app elle-même n'envoie rien.",
  "Abre GitHub en el navegador (requiere cuenta). La app no envía nada por sí misma.",
  "Apre GitHub nel browser (serve un account). L'app di per sé non invia nulla.")

# ── úvodná obrazovka ──
s("claims",
  "po slovensky · bez reklám · bez účtu · nič neodosiela",
  "no ads · no signup · nothing is uploaded",
  "ohne Werbung · ohne Konto · nichts wird hochgeladen",
  "sans pub · sans compte · rien n'est envoyé",
  "sin anuncios · sin cuenta · no se envía nada",
  "senza pubblicità · senza account · non invia nulla")
s("disclosure",
  "Aby appka mohla skontrolovať ostatné aplikácie, potrebuje vidieť ich zoznam. Celá analýza prebieha v telefóne. Nič sa neodosiela.",
  "To check your other apps, this app needs to see the list of installed packages. The whole analysis runs on your phone. Nothing is uploaded.",
  "Um deine anderen Apps zu prüfen, muss diese App die Liste der installierten Pakete sehen. Die gesamte Analyse läuft auf deinem Telefon. Es wird nichts hochgeladen.",
  "Pour vérifier tes autres apps, cette app doit voir la liste des applications installées. Toute l'analyse se fait sur ton téléphone. Rien n'est envoyé.",
  "Para revisar tus otras apps, esta app necesita ver la lista de aplicaciones instaladas. Todo el análisis se hace en tu teléfono. No se envía nada.",
  "Per controllare le altre app, questa app deve vedere l'elenco delle applicazioni installate. Tutta l'analisi avviene sul tuo telefono. Non viene inviato nulla.")
s("tap_to_continue", "ťukni pre pokračovanie", "tap to continue", "Zum Fortfahren tippen", "Appuie pour continuer", "toca para continuar", "Tocca per continuare")
s("part_of", "súčasť projektu plainkit.app", "part of the plainkit.app project", "Teil des Projekts plainkit.app", "fait partie du projet plainkit.app", "parte del proyecto plainkit.app", "parte del progetto plainkit.app")

# ── názvy povolení (kľúč = perm_ + posledná časť názvu) ──
P = [
 ("ACCESS_FINE_LOCATION", "presná poloha", "precise location", "genauer Standort", "position précise", "ubicación precisa", "posizione precisa"),
 ("ACCESS_COARSE_LOCATION", "približná poloha", "approximate location", "ungefährer Standort", "position approximative", "ubicación aproximada", "posizione approssimativa"),
 ("ACCESS_BACKGROUND_LOCATION", "poloha aj na pozadí", "location in the background", "Standort im Hintergrund", "position en arrière-plan", "ubicación en segundo plano", "posizione in background"),
 ("RECORD_AUDIO", "mikrofón", "microphone", "Mikrofon", "micro", "micrófono", "microfono"),
 ("CAMERA", "kamera", "camera", "Kamera", "appareil photo", "cámara", "fotocamera"),
 ("READ_CONTACTS", "čítanie kontaktov", "read contacts", "Kontakte lesen", "lire les contacts", "leer contactos", "leggere i contatti"),
 ("WRITE_CONTACTS", "úprava kontaktov", "modify contacts", "Kontakte ändern", "modifier les contacts", "modificar contactos", "modificare i contatti"),
 ("GET_ACCOUNTS", "zoznam účtov v telefóne", "accounts on the device", "Konten auf dem Gerät", "comptes de l'appareil", "cuentas del dispositivo", "account del dispositivo"),
 ("READ_SMS", "čítanie SMS", "read SMS", "SMS lesen", "lire les SMS", "leer SMS", "leggere gli SMS"),
 ("RECEIVE_SMS", "príjem SMS", "receive SMS", "SMS empfangen", "recevoir des SMS", "recibir SMS", "ricevere SMS"),
 ("SEND_SMS", "odosielanie SMS", "send SMS", "SMS senden", "envoyer des SMS", "enviar SMS", "inviare SMS"),
 ("READ_CALL_LOG", "zoznam hovorov", "call log", "Anrufliste", "journal d'appels", "registro de llamadas", "registro chiamate"),
 ("WRITE_CALL_LOG", "úprava zoznamu hovorov", "modify call log", "Anrufliste ändern", "modifier le journal d'appels", "modificar registro de llamadas", "modificare il registro chiamate"),
 ("CALL_PHONE", "volanie bez opýtania", "place calls directly", "direkt anrufen", "passer des appels directement", "hacer llamadas directamente", "effettuare chiamate direttamente"),
 ("ANSWER_PHONE_CALLS", "dvíhanie hovorov", "answer phone calls", "Anrufe annehmen", "répondre aux appels", "responder llamadas", "rispondere alle chiamate"),
 ("READ_PHONE_STATE", "stav telefónu", "phone status", "Telefonstatus", "état du téléphone", "estado del teléfono", "stato del telefono"),
 ("READ_PHONE_NUMBERS", "tvoje telefónne číslo", "your phone number", "deine Telefonnummer", "ton numéro de téléphone", "tu número de teléfono", "il tuo numero di telefono"),
 ("READ_CALENDAR", "čítanie kalendára", "read calendar", "Kalender lesen", "lire l'agenda", "leer calendario", "leggere il calendario"),
 ("WRITE_CALENDAR", "úprava kalendára", "modify calendar", "Kalender ändern", "modifier l'agenda", "modificar calendario", "modificare il calendario"),
 ("READ_EXTERNAL_STORAGE", "čítanie súborov", "read files", "Dateien lesen", "lire les fichiers", "leer archivos", "leggere i file"),
 ("WRITE_EXTERNAL_STORAGE", "zápis do súborov", "write files", "Dateien schreiben", "écrire des fichiers", "escribir archivos", "scrivere file"),
 ("READ_MEDIA_IMAGES", "fotky", "photos", "Fotos", "photos", "fotos", "foto"),
 ("READ_MEDIA_VIDEO", "videá", "videos", "Videos", "vidéos", "vídeos", "video"),
 ("READ_MEDIA_AUDIO", "hudba a zvuky", "music and audio", "Musik und Audio", "musique et audio", "música y audio", "musica e audio"),
 ("READ_MEDIA_VISUAL_USER_SELECTED", "vybrané fotky a videá", "selected photos and videos", "ausgewählte Fotos und Videos", "photos et vidéos sélectionnées", "fotos y vídeos seleccionados", "foto e video selezionati"),
 ("ACCESS_MEDIA_LOCATION", "miesto, kde vznikli fotky", "where photos were taken", "Aufnahmeort von Fotos", "lieu de prise des photos", "ubicación de las fotos", "luogo di scatto delle foto"),
 ("ACTIVITY_RECOGNITION", "pohybová aktivita", "physical activity", "körperliche Aktivität", "activité physique", "actividad física", "attività fisica"),
 ("BODY_SENSORS", "telesné senzory", "body sensors", "Körpersensoren", "capteurs corporels", "sensores corporales", "sensori corporei"),
 ("BLUETOOTH_CONNECT", "pripájanie Bluetooth zariadení", "connect Bluetooth devices", "Bluetooth-Geräte verbinden", "connecter des appareils Bluetooth", "conectar dispositivos Bluetooth", "connettere dispositivi Bluetooth"),
 ("BLUETOOTH_SCAN", "vyhľadávanie Bluetooth zariadení", "scan for Bluetooth devices", "nach Bluetooth-Geräten suchen", "rechercher des appareils Bluetooth", "buscar dispositivos Bluetooth", "cercare dispositivi Bluetooth"),
 ("NEARBY_WIFI_DEVICES", "zariadenia v okolí cez Wi-Fi", "nearby Wi-Fi devices", "WLAN-Geräte in der Nähe", "appareils Wi-Fi à proximité", "dispositivos Wi-Fi cercanos", "dispositivi Wi-Fi vicini"),
 ("ACCESS_LOCAL_NETWORK", "zariadenia v miestnej sieti", "devices on the local network", "Geräte im lokalen Netzwerk", "appareils du réseau local", "dispositivos de la red local", "dispositivi sulla rete locale"),
 ("POST_NOTIFICATIONS", "notifikácie", "notifications", "Benachrichtigungen", "notifications", "notificaciones", "notifiche"),
 ("MANAGE_EXTERNAL_STORAGE", "prístup ku všetkým súborom", "access all files", "Zugriff auf alle Dateien", "accès à tous les fichiers", "acceso a todos los archivos", "accesso a tutti i file"),
 ("SYSTEM_ALERT_WINDOW", "kreslenie cez iné aplikácie", "draw over other apps", "über anderen Apps einblenden", "afficher par-dessus d'autres apps", "mostrar sobre otras apps", "mostrare sopra altre app"),
 ("WRITE_SETTINGS", "meniť systémové nastavenia", "change system settings", "Systemeinstellungen ändern", "modifier les paramètres système", "cambiar ajustes del sistema", "modificare le impostazioni di sistema"),
 ("REQUEST_INSTALL_PACKAGES", "inštalovanie aplikácií", "install apps", "Apps installieren", "installer des apps", "instalar apps", "installare app"),
 ("PACKAGE_USAGE_STATS", "štatistiky používania aplikácií", "app usage statistics", "App-Nutzungsstatistiken", "statistiques d'utilisation des apps", "estadísticas de uso de apps", "statistiche di utilizzo delle app"),
 ("SCHEDULE_EXACT_ALARM", "presne načasované budíky", "exact alarms", "exakte Alarme", "alarmes exactes", "alarmas exactas", "allarmi esatti"),
 ("REQUEST_IGNORE_BATTERY_OPTIMIZATIONS", "beh na pozadí bez obmedzení", "unrestricted background activity", "uneingeschränkte Hintergrundaktivität", "activité en arrière-plan sans restriction", "actividad en segundo plano sin restricciones", "attività in background senza limiti"),
 ("QUERY_ALL_PACKAGES", "zoznam všetkých aplikácií", "list of all installed apps", "Liste aller installierten Apps", "liste de toutes les apps installées", "lista de todas las apps instaladas", "elenco di tutte le app installate"),
 ("RECEIVE_BOOT_COMPLETED", "spustenie po zapnutí telefónu", "start on device boot", "Start beim Einschalten", "démarrage à l'allumage", "inicio al encender el teléfono", "avvio all'accensione"),
 ("DETECT_SCREEN_CAPTURE", "zisťovanie snímok obrazovky", "detect screenshots", "Screenshots erkennen", "détecter les captures d'écran", "detectar capturas de pantalla", "rilevare gli screenshot"),
 ("DOWNLOAD_WITHOUT_NOTIFICATION", "sťahovanie bez upozornenia", "downloads without notification", "Downloads ohne Benachrichtigung", "téléchargements sans notification", "descargas sin notificación", "download senza notifica"),
 ("AD_ID", "reklamný identifikátor", "advertising ID", "Werbe-ID", "identifiant publicitaire", "ID de publicidad", "ID pubblicità"),

 # ── služby s notifikáciou (Android: „foreground service") ──
 # Samotné povolenie neudeľuje prístup k mikrofónu/kamere/polohe; znamená, že
 # appka smie takú službu držať spustenú, aj keď ju nemáš otvorenú. Preto je
 # text opisný („služba s notifikáciou: …", Zdenko 6. 11. 2026; predtým nepresne „na pozadí").
 ("FOREGROUND_SERVICE_MICROPHONE", "služba s notifikáciou: mikrofón", "service with a notification: microphone", "Dienst mit Benachrichtigung: Mikrofon", "service avec notification : micro", "servicio con notificación: micrófono", "servizio con notifica: microfono"),
 ("FOREGROUND_SERVICE_CAMERA", "služba s notifikáciou: kamera", "service with a notification: camera", "Dienst mit Benachrichtigung: Kamera", "service avec notification : appareil photo", "servicio con notificación: cámara", "servizio con notifica: fotocamera"),
 ("FOREGROUND_SERVICE_LOCATION", "služba s notifikáciou: poloha", "service with a notification: location", "Dienst mit Benachrichtigung: Standort", "service avec notification : position", "servicio con notificación: ubicación", "servizio con notifica: posizione"),
 ("FOREGROUND_SERVICE_MEDIA_PROJECTION", "služba s notifikáciou: snímanie obrazovky", "service with a notification: screen capture", "Dienst mit Benachrichtigung: Bildschirmaufnahme", "service avec notification : capture d'écran", "servicio con notificación: captura de pantalla", "servizio con notifica: acquisizione schermo"),

 # ── obrazovka a hovory ──
 ("DETECT_SCREEN_RECORDING", "zisťovanie nahrávania obrazovky", "detect screen recording", "Bildschirmaufnahme erkennen", "détection de l'enregistrement de l'écran", "detectar grabación de pantalla", "rilevamento della registrazione dello schermo"),
 ("MANAGE_OWN_CALLS", "hovory cez vlastnú aplikáciu", "calls through its own app", "Anrufe über die eigene App", "appels via sa propre app", "llamadas a través de su propia app", "chiamate tramite la propria app"),

 # ── Google Play ──
 ("BIND_GET_INSTALL_REFERRER_SERVICE", "zisťovanie, odkiaľ si appku nainštaloval", "where you installed the app from", "woher du die App installiert hast", "d'où tu as installé l'app", "desde dónde instalaste la app", "da dove hai installato l'app"),
 ("BILLING", "nákupy v aplikácii", "in-app purchases", "In-App-Käufe", "achats dans l'app", "compras dentro de la app", "acquisti in-app"),

 # ── Privacy Sandbox (reklamné rozhrania Androidu) ──
 ("ACCESS_ADSERVICES_TOPICS", "tvoje reklamné záujmy odvodené Androidom", "your ad interests inferred by Android", "deine von Android abgeleiteten Werbeinteressen", "tes centres d'intérêt publicitaires déduits par Android", "tus intereses publicitarios deducidos por Android", "i tuoi interessi pubblicitari dedotti da Android"),
 ("ACCESS_ADSERVICES_AD_ID", "reklamný identifikátor cez Privacy Sandbox", "advertising ID via Privacy Sandbox", "Werbe-ID über Privacy Sandbox", "identifiant publicitaire via Privacy Sandbox", "ID de publicidad mediante Privacy Sandbox", "ID pubblicità tramite Privacy Sandbox"),
 ("ACCESS_ADSERVICES_ATTRIBUTION", "meranie účinnosti reklamy", "ad attribution measurement", "Messung der Werbewirkung", "mesure d'attribution publicitaire", "medición de atribución publicitaria", "misurazione dell'attribuzione pubblicitaria"),
]
for row in P:
    s("perm_" + row[0], *row[1:])

# Zlúčený riadok namiesto desiatok povolení výrobcov na push správy a na odznak
# s počtom na ikonke. Všetky znamenajú to isté, preto sa ukazujú ako jedna vec.
s("perm_notify_badge",
  "upozornenia a odznak s počtom na ikonke",
  "notifications and the unread count on the icon",
  "Benachrichtigungen und Zähler am App-Symbol",
  "notifications et compteur sur l'icône",
  "notificaciones y contador en el icono",
  "notifiche e contatore sull'icona")

# ── skupiny citlivých povolení ──
# SK je v 3. páde (po „prístup k …"), EN s členom; ostatné jazyky holé podstatné mená,
# lebo vety v DE/FR/ES/IT používajú dvojbodku („Zugriff auf: …") — vyhneš sa tým
# stiahnutým tvarom ako fr. „au", tal. „alla", šp. „al".
G = [
 ("location", "polohe", "location", "Standort", "localisation", "ubicación", "posizione"),
 ("contacts", "kontaktom", "contacts", "Kontakte", "contacts", "contactos", "contatti"),
 ("microphone", "mikrofónu", "the microphone", "Mikrofon", "micro", "micrófono", "microfono"),
 ("camera", "kamere", "the camera", "Kamera", "appareil photo", "cámara", "fotocamera"),
 ("sms", "SMS správam", "SMS messages", "SMS", "SMS", "SMS", "SMS"),
 ("call_log", "zoznamu hovorov", "the call log", "Anrufliste", "journal d'appels", "registro de llamadas", "registro chiamate"),
 ("calendar", "kalendáru", "the calendar", "Kalender", "agenda", "calendario", "calendario"),
 ("phone", "údajom o telefóne", "phone identity", "Telefonidentität", "identité du téléphone", "identidad del teléfono", "identità del telefono"),
 ("media", "fotkám a médiám", "photos and media", "Fotos und Medien", "photos et médias", "fotos y multimedia", "foto e contenuti multimediali"),
 ("activity", "pohybovej aktivite", "physical activity", "körperliche Aktivität", "activité physique", "actividad física", "attività fisica"),
 ("files", "všetkým súborom", "all files", "alle Dateien", "tous les fichiers", "todos los archivos", "tutti i file"),
]
for row in G:
    s("group_" + row[0], *row[1:])


# ── technické povolenia Androidu: ľudský popis (kľúč = tperm_ + názov) ──
# Úroveň (bežné / len pre systém) sa NEPÍŠE sem — appka ju číta za behu
# priamo z telefónu (PermissionInfo), takže sedí na každom zariadení.
# Zoznam overený na vivo V50 Lite a Redmi (pm list permissions -f), 21. 10. 2026.
T = [
 ("INTERNET", "prístup na internet", "internet access", "Internetzugriff", "accès à Internet", "acceso a Internet", "accesso a Internet"),
 ("ACCESS_NETWORK_STATE", "zistiť stav pripojenia k sieti", "see network connections", "Netzwerkverbindungen sehen", "voir les connexions réseau", "ver las conexiones de red", "vedere le connessioni di rete"),
 ("ACCESS_WIFI_STATE", "zistiť stav Wi-Fi", "see Wi-Fi state", "WLAN-Status sehen", "voir l'état du Wi-Fi", "ver el estado del Wi-Fi", "vedere lo stato del Wi-Fi"),
 ("CHANGE_NETWORK_STATE", "meniť pripojenie k sieti", "change network connectivity", "Netzwerkverbindung ändern", "modifier la connectivité réseau", "cambiar la conectividad de red", "modificare la connettività di rete"),
 ("CHANGE_WIFI_STATE", "zapínať a meniť Wi-Fi", "turn Wi-Fi on and off", "WLAN ein- und ausschalten", "activer et désactiver le Wi-Fi", "activar y desactivar el Wi-Fi", "attivare e disattivare il Wi-Fi"),
 ("WAKE_LOCK", "nedovoliť telefónu uspať sa", "keep the phone awake", "Ruhezustand verhindern", "empêcher la mise en veille", "evitar que el teléfono entre en reposo", "impedire la sospensione del telefono"),
 ("VIBRATE", "vibrovať", "vibrate", "vibrieren", "faire vibrer", "vibrar", "far vibrare"),
 ("FOREGROUND_SERVICE", "bežať v popredí s trvalou notifikáciou", "run in the foreground", "im Vordergrund laufen", "s'exécuter au premier plan", "ejecutarse en primer plano", "essere eseguita in primo piano"),
 ("KILL_BACKGROUND_PROCESSES", "zatvárať iné appky na pozadí", "close other apps in the background", "andere Apps im Hintergrund schließen", "fermer d'autres apps en arrière-plan", "cerrar otras apps en segundo plano", "chiudere altre app in background"),
 ("RESTART_PACKAGES", "zatvárať iné appky (zastarané)", "close other apps (deprecated)", "andere Apps schließen (veraltet)", "fermer d'autres apps (obsolète)", "cerrar otras apps (obsoleto)", "chiudere altre app (obsoleto)"),
 ("GET_TASKS", "zoznam spustených appiek (dnes vidí len svoje)", "list running apps (now only its own)", "laufende Apps auflisten (heute nur die eigenen)", "lister les apps en cours (aujourd'hui seulement les siennes)", "listar apps en ejecución (hoy solo las propias)", "elencare le app in esecuzione (oggi solo le proprie)"),
 ("SET_WALLPAPER", "nastaviť tapetu", "set the wallpaper", "Hintergrundbild festlegen", "définir le fond d'écran", "establecer el fondo de pantalla", "impostare lo sfondo"),
 ("EXPAND_STATUS_BAR", "rozbaliť panel notifikácií", "expand the notification panel", "Benachrichtigungsleiste aufklappen", "dérouler le volet des notifications", "desplegar el panel de notificaciones", "espandere il pannello delle notifiche"),
 ("DISABLE_KEYGUARD", "vypnúť zámok obrazovky, ak nie je zabezpečený", "disable the screen lock if it is not secure", "Displaysperre deaktivieren, wenn sie nicht gesichert ist", "désactiver le verrouillage s'il n'est pas sécurisé", "desactivar el bloqueo de pantalla si no es seguro", "disattivare il blocco schermo se non è protetto"),
 ("USE_BIOMETRIC", "overiť ťa odtlačkom prsta alebo tvárou", "verify you with fingerprint or face", "dich per Fingerabdruck oder Gesicht prüfen", "te vérifier par empreinte ou visage", "verificarte con huella o rostro", "verificarti con impronta o volto"),
 ("USE_FINGERPRINT", "overiť ťa odtlačkom prsta (zastarané)", "verify you with fingerprint (deprecated)", "dich per Fingerabdruck prüfen (veraltet)", "te vérifier par empreinte (obsolète)", "verificarte con huella (obsoleto)", "verificarti con impronta (obsoleto)"),
 ("ACCESS_NOTIFICATION_POLICY", "meniť režim Nerušiť", "change Do Not Disturb", "„Nicht stören\" ändern", "modifier « Ne pas déranger »", "cambiar «No molestar»", "modificare «Non disturbare»"),
 ("MANAGE_ACCOUNTS", "spravovať účty v telefóne (staré Androidy)", "manage accounts (old Android)", "Konten verwalten (altes Android)", "gérer les comptes (ancien Android)", "gestionar cuentas (Android antiguo)", "gestire gli account (vecchio Android)"),
 ("AUTHENTICATE_ACCOUNTS", "vytvárať účty (staré Androidy)", "create accounts (old Android)", "Konten erstellen (altes Android)", "créer des comptes (ancien Android)", "crear cuentas (Android antiguo)", "creare account (vecchio Android)"),
 ("NFC", "používať NFC", "use NFC", "NFC verwenden", "utiliser le NFC", "usar NFC", "usare l'NFC"),
 ("BLUETOOTH", "používať Bluetooth (staré Androidy)", "use Bluetooth (old Android)", "Bluetooth verwenden (altes Android)", "utiliser le Bluetooth (ancien Android)", "usar Bluetooth (Android antiguo)", "usare il Bluetooth (vecchio Android)"),
 ("BLUETOOTH_ADMIN", "nastavovať Bluetooth (staré Androidy)", "configure Bluetooth (old Android)", "Bluetooth einrichten (altes Android)", "configurer le Bluetooth (ancien Android)", "configurar Bluetooth (Android antiguo)", "configurare il Bluetooth (vecchio Android)"),
 ("TRANSMIT_IR", "vysielať infračerveným lúčom (diaľkové ovládanie)", "transmit infrared (remote control)", "Infrarot senden (Fernbedienung)", "émettre en infrarouge (télécommande)", "emitir infrarrojos (mando a distancia)", "trasmettere a infrarossi (telecomando)"),
 ("USE_FULL_SCREEN_INTENT", "upozornenie cez celú obrazovku (napr. hovor)", "full-screen alerts (e.g. calls)", "Vollbild-Hinweise (z. B. Anrufe)", "alertes plein écran (ex. appels)", "alertas a pantalla completa (p. ej. llamadas)", "avvisi a schermo intero (es. chiamate)"),
 ("INSTALL_PACKAGES", "inštalovať appky bez opýtania", "install apps without asking", "Apps ohne Nachfrage installieren", "installer des apps sans demander", "instalar apps sin preguntar", "installare app senza chiedere"),
 ("DELETE_PACKAGES", "odinštalovať appky bez opýtania", "uninstall apps without asking", "Apps ohne Nachfrage deinstallieren", "désinstaller des apps sans demander", "desinstalar apps sin preguntar", "disinstallare app senza chiedere"),
 ("INSTALL_SELF_UPDATES", "aktualizovať sa sama bez opýtania", "update itself without asking", "sich ohne Nachfrage selbst aktualisieren", "se mettre à jour sans demander", "actualizarse sin preguntar", "aggiornarsi senza chiedere"),
 ("FORCE_STOP_PACKAGES", "násilne ukončiť iné appky", "force-stop other apps", "andere Apps zwangsweise beenden", "forcer l'arrêt d'autres apps", "forzar la detención de otras apps", "forzare l'arresto di altre app"),
 ("CLEAR_APP_USER_DATA", "vymazať dáta iných appiek", "erase other apps' data", "Daten anderer Apps löschen", "effacer les données d'autres apps", "borrar datos de otras apps", "cancellare i dati di altre app"),
 ("WRITE_SECURE_SETTINGS", "meniť chránené systémové nastavenia", "change protected system settings", "geschützte Systemeinstellungen ändern", "modifier les paramètres système protégés", "cambiar ajustes protegidos del sistema", "modificare le impostazioni di sistema protette"),
 ("MANAGE_USERS", "spravovať používateľov telefónu", "manage the phone's users", "Nutzer des Telefons verwalten", "gérer les utilisateurs du téléphone", "gestionar los usuarios del teléfono", "gestire gli utenti del telefono"),
 ("INTERACT_ACROSS_USERS", "pristupovať k iným používateľom a profilom", "access other users and profiles", "auf andere Nutzer und Profile zugreifen", "accéder aux autres utilisateurs et profils", "acceder a otros usuarios y perfiles", "accedere ad altri utenti e profili"),
 ("INTERACT_ACROSS_USERS_FULL", "plný prístup k iným používateľom a profilom", "full access to other users and profiles", "voller Zugriff auf andere Nutzer und Profile", "accès complet aux autres utilisateurs et profils", "acceso total a otros usuarios y perfiles", "accesso completo ad altri utenti e profili"),
 ("READ_LOGS", "čítať systémové záznamy (logy)", "read system logs", "Systemprotokolle lesen", "lire les journaux système", "leer los registros del sistema", "leggere i log di sistema"),
 ("DUMP", "čítať diagnostické výpisy systému", "read system diagnostic dumps", "Systemdiagnose-Ausgaben lesen", "lire les diagnostics du système", "leer volcados de diagnóstico del sistema", "leggere i dump diagnostici del sistema"),
 ("REAL_GET_TASKS", "vidieť, ktoré appky práve bežia", "see which apps are running", "sehen, welche Apps gerade laufen", "voir quelles apps sont en cours", "ver qué apps se están ejecutando", "vedere quali app sono in esecuzione"),
 ("READ_PRIVILEGED_PHONE_STATE", "čítať trvalé identifikátory telefónu (IMEI, sériové číslo)", "read permanent phone IDs (IMEI, serial number)", "dauerhafte Gerätekennungen lesen (IMEI, Seriennummer)", "lire les identifiants permanents (IMEI, n° de série)", "leer identificadores permanentes (IMEI, número de serie)", "leggere gli identificativi permanenti (IMEI, numero di serie)"),
 ("MODIFY_PHONE_STATE", "ovládať hovory a mobilnú sieť", "control calls and the mobile network", "Anrufe und Mobilfunknetz steuern", "contrôler les appels et le réseau mobile", "controlar llamadas y la red móvil", "controllare chiamate e rete mobile"),
 ("CALL_PRIVILEGED", "volať na akékoľvek číslo bez potvrdenia", "call any number without confirmation", "jede Nummer ohne Bestätigung anrufen", "appeler n'importe quel numéro sans confirmation", "llamar a cualquier número sin confirmación", "chiamare qualsiasi numero senza conferma"),
 ("STATUS_BAR", "ovládať stavový riadok", "control the status bar", "Statusleiste steuern", "contrôler la barre d'état", "controlar la barra de estado", "controllare la barra di stato"),
 ("INTERNAL_SYSTEM_WINDOW", "zobrazovať systémové okná", "show system windows", "Systemfenster anzeigen", "afficher des fenêtres système", "mostrar ventanas del sistema", "mostrare finestre di sistema"),
 ("ACCESS_SURFACE_FLINGER", "nízkoúrovňový prístup ku grafike obrazovky", "low-level access to screen graphics", "Low-Level-Zugriff auf die Bildschirmgrafik", "accès bas niveau aux graphismes de l'écran", "acceso de bajo nivel a los gráficos de pantalla", "accesso di basso livello alla grafica dello schermo"),
 ("READ_FRAME_BUFFER", "snímať obsah obrazovky", "capture the screen contents", "Bildschirminhalt erfassen", "capturer le contenu de l'écran", "capturar el contenido de la pantalla", "catturare il contenuto dello schermo"),
 ("CAPTURE_AUDIO_OUTPUT", "nahrávať zvuk, ktorý telefón prehráva", "record audio the phone is playing", "vom Telefon wiedergegebenen Ton aufnehmen", "enregistrer le son joué par le téléphone", "grabar el audio que reproduce el teléfono", "registrare l'audio riprodotto dal telefono"),
 ("MODIFY_AUDIO_ROUTING", "presmerovať zvuk", "reroute audio", "Audio umleiten", "rediriger le son", "redirigir el audio", "reindirizzare l'audio"),
 ("MOUNT_UNMOUNT_FILESYSTEMS", "pripájať a odpájať úložiská", "mount and unmount storage", "Speicher einbinden und trennen", "monter et démonter le stockage", "montar y desmontar almacenamiento", "montare e smontare l'archiviazione"),
 ("CHANGE_CONFIGURATION", "meniť jazyk, veľkosť písma a podobné nastavenia", "change language, font size and similar settings", "Sprache, Schriftgröße u. Ä. ändern", "modifier la langue, la taille du texte, etc.", "cambiar idioma, tamaño de letra y similares", "modificare lingua, dimensione del testo e simili"),
 ("START_ACTIVITIES_FROM_BACKGROUND", "otvárať obrazovky z pozadia", "open screens from the background", "Bildschirme aus dem Hintergrund öffnen", "ouvrir des écrans depuis l'arrière-plan", "abrir pantallas desde segundo plano", "aprire schermate dal background"),
 ("MANAGE_ACTIVITY_STACKS", "spravovať okná iných appiek", "manage other apps' windows", "Fenster anderer Apps verwalten", "gérer les fenêtres d'autres apps", "gestionar ventanas de otras apps", "gestire le finestre di altre app"),
 ("MANAGE_APP_TOKENS", "spravovať okná appiek", "manage app windows", "App-Fenster verwalten", "gérer les fenêtres des apps", "gestionar ventanas de apps", "gestire le finestre delle app"),
 ("REMOVE_TASKS", "zatvárať appky v zozname posledných", "close apps in recents", "Apps in „Zuletzt verwendet\" schließen", "fermer des apps dans les récentes", "cerrar apps en recientes", "chiudere app nelle recenti"),
 ("BROADCAST_CLOSE_SYSTEM_DIALOGS", "zatvárať systémové okná a ponuky", "close system dialogs and menus", "Systemdialoge und -menüs schließen", "fermer les boîtes de dialogue système", "cerrar diálogos y menús del sistema", "chiudere finestre e menu di sistema"),
 ("ACCESS_KEYGUARD_SECURE_STORAGE", "pristupovať k zabezpečeniu zámku obrazovky", "access screen-lock security storage", "auf den Sicherheitsspeicher der Displaysperre zugreifen", "accéder au stockage sécurisé du verrouillage", "acceder al almacén seguro del bloqueo", "accedere all'archivio sicuro del blocco schermo"),
 ("CONNECTIVITY_INTERNAL", "spravovať sieťové pripojenia systému", "manage system network connections", "Netzwerkverbindungen des Systems verwalten", "gérer les connexions réseau du système", "gestionar las conexiones de red del sistema", "gestire le connessioni di rete del sistema"),
 ("SET_PREFERRED_APPLICATIONS", "meniť predvolené appky", "change default apps", "Standard-Apps ändern", "modifier les apps par défaut", "cambiar las apps predeterminadas", "modificare le app predefinite"),
 ("CHANGE_OVERLAY_PACKAGES", "meniť vzhľad systému (témy)", "change the system look (themes)", "Systemoptik ändern (Designs)", "modifier l'apparence du système (thèmes)", "cambiar el aspecto del sistema (temas)", "modificare l'aspetto del sistema (temi)"),
 ("MODIFY_DAY_NIGHT_MODE", "prepínať tmavý režim", "switch dark mode", "Dunkelmodus umschalten", "basculer le mode sombre", "cambiar el modo oscuro", "attivare/disattivare la modalità scura"),
 ("MANAGE_LOW_POWER_STANDBY", "meniť úsporný režim v pohotovosti", "change low-power standby", "Energiespar-Standby ändern", "modifier la veille basse consommation", "cambiar el modo de espera de bajo consumo", "modificare lo standby a basso consumo"),
 ("SET_WALLPAPER_COMPONENT", "nastaviť živú tapetu", "set a live wallpaper", "Live-Hintergrund festlegen", "définir un fond d'écran animé", "establecer un fondo animado", "impostare uno sfondo animato"),
 ("BIND_WALLPAPER", "byť živou tapetou", "act as a live wallpaper", "als Live-Hintergrund dienen", "servir de fond d'écran animé", "funcionar como fondo animado", "fungere da sfondo animato"),
 ("ACCESS_CACHE_FILESYSTEM", "pristupovať k systémovej vyrovnávacej pamäti", "access the system cache", "auf den System-Cache zugreifen", "accéder au cache système", "acceder a la caché del sistema", "accedere alla cache di sistema"),
 ("GRANT_RUNTIME_PERMISSIONS", "udeľovať povolenia iným appkám", "grant permissions to other apps", "anderen Apps Berechtigungen erteilen", "accorder des autorisations à d'autres apps", "conceder permisos a otras apps", "concedere autorizzazioni ad altre app"),
 ("REVOKE_RUNTIME_PERMISSIONS", "odoberať povolenia iným appkám", "revoke permissions from other apps", "anderen Apps Berechtigungen entziehen", "retirer des autorisations à d'autres apps", "revocar permisos a otras apps", "revocare autorizzazioni ad altre app"),
 ("MANAGE_APP_OPS_MODES", "meniť, čo smú iné appky robiť", "change what other apps may do", "ändern, was andere Apps dürfen", "modifier ce que les autres apps peuvent faire", "cambiar lo que pueden hacer otras apps", "modificare cosa possono fare altre app"),
 ("GET_ACCOUNTS_PRIVILEGED", "vidieť všetky účty v telefóne", "see all accounts on the phone", "alle Konten auf dem Telefon sehen", "voir tous les comptes du téléphone", "ver todas las cuentas del teléfono", "vedere tutti gli account del telefono"),
 ("LOCATION_HARDWARE", "priamy prístup k hardvéru polohy", "direct access to location hardware", "direkter Zugriff auf die Standort-Hardware", "accès direct au matériel de localisation", "acceso directo al hardware de ubicación", "accesso diretto all'hardware di posizione"),
]
for row in T:
    s("tperm_" + row[0], *row[1:])

# ── v1.5: technický zoznam ──
s("sys_only", "len pre systém", "system only", "nur System", "système uniquement", "solo sistema", "solo sistema")
# %1$s = predpona výrobcu (com.vivo), %2$d = počet, %3$d = z toho chránené podpisom
s("vendor_group",
  "%1$s · povolenia: %2$d (chránené podpisom: %3$d)",
  "%1$s · permissions: %2$d (signature-protected: %3$d)",
  "%1$s · Berechtigungen: %2$d (signaturgeschützt: %3$d)",
  "%1$s · autorisations : %2$d (protégées par signature : %3$d)",
  "%1$s · permisos: %2$d (protegidos por firma: %3$d)",
  "%1$s · autorizzazioni: %2$d (protette da firma: %3$d)")
s("vendor_group_plain",
  "%1$s · povolenia: %2$d",
  "%1$s · permissions: %2$d",
  "%1$s · Berechtigungen: %2$d",
  "%1$s · autorisations : %2$d",
  "%1$s · permisos: %2$d",
  "%1$s · autorizzazioni: %2$d")
s("sig_note",
  "Povolenie chránené podpisom dostane len systém alebo appka od toho istého autora — cudzia appka nie. Popisy výrobcov k ich vlastným povoleniam nie sú verejné, preto ich neprekladáme.",
  "A signature-protected permission is only granted to the system or to apps by the same author — never to a third-party app. Vendors don't publish what their own permissions do, so we don't guess.",
  "Eine signaturgeschützte Berechtigung erhält nur das System oder eine App desselben Herstellers — nie eine fremde App. Hersteller veröffentlichen nicht, was ihre eigenen Berechtigungen tun, daher raten wir nicht.",
  "Une autorisation protégée par signature n'est accordée qu'au système ou aux apps du même auteur — jamais à une app tierce. Les fabricants ne publient pas le rôle de leurs autorisations, donc nous ne devinons pas.",
  "Un permiso protegido por firma solo se concede al sistema o a apps del mismo autor, nunca a una app ajena. Los fabricantes no publican qué hacen sus propios permisos, así que no adivinamos.",
  "Un'autorizzazione protetta da firma viene concessa solo al sistema o ad app dello stesso autore — mai a un'app di terzi. I produttori non pubblicano cosa fanno le proprie autorizzazioni, quindi non tiriamo a indovinare.")

# ── v1.5: reklamy z aukcie (AdFection, Citizen Lab 2026) ──
s("rtb_note",
  "Reklamy v appke sa predávajú v aukcii v reálnom čase. Tento kanál bol v roku 2026 zneužitý aj na doručenie spyware bez kliknutia (Citizen Lab). Samotná knižnica nie je dôkaz problému, ale zväčšuje plochu útoku.",
  "Ads in this app are sold in real-time auctions. In 2026 this channel was also abused to deliver spyware without a click (Citizen Lab). The library alone is not proof of a problem, but it widens the attack surface.",
  "Werbung in dieser App wird in Echtzeit-Auktionen verkauft. 2026 wurde dieser Kanal auch missbraucht, um Spyware ohne Klick auszuliefern (Citizen Lab). Die Bibliothek allein beweist kein Problem, vergrößert aber die Angriffsfläche.",
  "Les pubs de cette app sont vendues aux enchères en temps réel. En 2026, ce canal a aussi servi à livrer un logiciel espion sans clic (Citizen Lab). La bibliothèque seule ne prouve pas un problème, mais elle élargit la surface d'attaque.",
  "Los anuncios de esta app se venden en subastas en tiempo real. En 2026 este canal también se usó para entregar spyware sin un clic (Citizen Lab). La biblioteca por sí sola no prueba un problema, pero amplía la superficie de ataque.",
  "Gli annunci di questa app sono venduti in aste in tempo reale. Nel 2026 questo canale è stato usato anche per distribuire spyware senza clic (Citizen Lab). La libreria da sola non prova un problema, ma amplia la superficie di attacco.")

# ── v1.5: Súkromné DNS v Nastaveniach ──
s("dns_title", "SÚKROMNÉ DNS", "PRIVATE DNS", "PRIVATES DNS", "DNS PRIVÉ", "DNS PRIVADO", "DNS PRIVATO")
s("dns_on", "Zapnuté: %1$s", "On: %1$s", "An: %1$s", "Activé : %1$s", "Activado: %1$s", "Attivo: %1$s")
s("dns_auto",
  "Automatický režim — šifruje dopyty, ale reklamy neblokuje.",
  "Automatic mode — encrypts lookups but does not block ads.",
  "Automatischer Modus — verschlüsselt Anfragen, blockiert aber keine Werbung.",
  "Mode automatique — chiffre les requêtes mais ne bloque pas les pubs.",
  "Modo automático: cifra las consultas, pero no bloquea anuncios.",
  "Modalità automatica — cifra le richieste ma non blocca gli annunci.")
s("dns_off",
  "Neaktívne — vypnuté, alebo automatický režim, ktorý tvoja sieť práve nepodporuje.",
  "Not active — off, or automatic mode that your current network doesn't support.",
  "Nicht aktiv — aus, oder automatischer Modus, den dein aktuelles Netz nicht unterstützt.",
  "Inactif — désactivé, ou mode automatique non pris en charge par ton réseau actuel.",
  "Inactivo: desactivado, o modo automático que tu red actual no admite.",
  "Non attivo — disattivato, oppure modalità automatica non supportata dalla rete attuale.")
s("dns_unknown",
  "Stav sa nedá zistiť — telefón nie je pripojený k sieti.",
  "Can't tell — the phone is not connected to a network.",
  "Nicht feststellbar — das Telefon ist nicht mit einem Netz verbunden.",
  "Impossible à savoir — le téléphone n'est pas connecté à un réseau.",
  "No se puede saber: el teléfono no está conectado a ninguna red.",
  "Impossibile saperlo — il telefono non è connesso a una rete.")
s("dns_guide",
  "Blokovanie reklám v celom telefóne: Nastavenia → Sieť (alebo Pripojenia) → Súkromné DNS → Názov hostiteľa poskytovateľa → vlož adresu nižšie. Platí pre všetky appky aj prehliadač.",
  "Block ads across the whole phone: Settings → Network (or Connections) → Private DNS → Private DNS provider hostname → paste the address below. Works for all apps and the browser.",
  "Werbung im ganzen Telefon blockieren: Einstellungen → Netzwerk (oder Verbindungen) → Privates DNS → Hostname des Anbieters → Adresse unten einfügen. Gilt für alle Apps und den Browser.",
  "Bloquer les pubs dans tout le téléphone : Paramètres → Réseau (ou Connexions) → DNS privé → Nom d'hôte du fournisseur → colle l'adresse ci-dessous. Vaut pour toutes les apps et le navigateur.",
  "Bloquear anuncios en todo el teléfono: Ajustes → Red (o Conexiones) → DNS privado → Nombre de host del proveedor → pega la dirección de abajo. Funciona en todas las apps y en el navegador.",
  "Bloccare gli annunci in tutto il telefono: Impostazioni → Rete (o Connessioni) → DNS privato → Nome host del provider → incolla l'indirizzo qui sotto. Vale per tutte le app e per il browser.")
s("dns_tradeoff",
  "Pozor: služba AdGuard potom vidí, aké domény telefón navštevuje — namiesto tvojho operátora. Nie je to stopercentná ochrana.",
  "Note: AdGuard then sees which domains the phone visits — instead of your mobile operator. It is not complete protection.",
  "Achtung: AdGuard sieht dann, welche Domains das Telefon aufruft — statt deines Netzbetreibers. Es ist kein vollständiger Schutz.",
  "Attention : AdGuard voit alors quels domaines le téléphone consulte — à la place de ton opérateur. Ce n'est pas une protection totale.",
  "Ojo: AdGuard verá entonces qué dominios visita el teléfono, en lugar de tu operador. No es una protección completa.",
  "Attenzione: AdGuard vedrà quali domini visita il telefono — al posto del tuo operatore. Non è una protezione completa.")
s("dns_open", "Otvoriť nastavenia siete", "Open network settings", "Netzwerkeinstellungen öffnen", "Ouvrir les paramètres réseau", "Abrir ajustes de red", "Apri impostazioni di rete")
s("dns_recheck", "Skontrolovať znova", "Check again", "Erneut prüfen", "Vérifier à nouveau", "Comprobar de nuevo", "Controlla di nuovo")


# ── v1.6: presnosť ──
s("mark_unused", "na tomto Androide sa nepoužíva", "not used on this Android", "auf diesem Android ohne Wirkung", "sans effet sur cet Android", "sin efecto en este Android", "senza effetto su questo Android")
s("no_code",
  "Kód tejto appky sa nedá prečítať (je mimo súboru APK alebo zašifrovaný) — nevieme povedať, či obsahuje sledovacie knižnice.",
  "This app's code cannot be read (it is stored outside the APK or encrypted) — we can't tell whether it contains tracking libraries.",
  "Der Code dieser App ist nicht lesbar (außerhalb der APK gespeichert oder verschlüsselt) — wir können nicht sagen, ob er Tracking-Bibliotheken enthält.",
  "Le code de cette app est illisible (stocké hors de l'APK ou chiffré) — impossible de dire s'il contient des bibliothèques de pistage.",
  "El código de esta app no se puede leer (está fuera del APK o cifrado): no podemos saber si contiene bibliotecas de rastreo.",
  "Il codice di questa app non è leggibile (è fuori dall'APK o cifrato) — non possiamo dire se contiene librerie di tracciamento.")
s("js_code",
  "Časť kódu tejto appky je v JavaScripte (React Native, Cordova či Capacitor). Audit ho nečíta — sledovanie napísané v ňom by tu nebolo vidieť.",
  "Part of this app's code is in JavaScript (React Native, Cordova or Capacitor). The audit does not read it — tracking written in it would not show up here.",
  "Ein Teil des Codes dieser App ist in JavaScript (React Native, Cordova oder Capacitor). Den liest das Audit nicht — darin geschriebenes Tracking wäre hier nicht sichtbar.",
  "Une partie du code de cette app est en JavaScript (React Native, Cordova ou Capacitor). L'audit ne le lit pas — un pistage écrit dedans n'apparaîtrait pas ici.",
  "Parte del código de esta app está en JavaScript (React Native, Cordova o Capacitor). La auditoría no lo lee: un rastreo escrito en él no aparecería aquí.",
  "Parte del codice di questa app è in JavaScript (React Native, Cordova o Capacitor). L'audit non lo legge — un tracciamento scritto lì non comparirebbe qui.")
s("summary_no_code", "kód nečitateľný", "code unreadable", "Code nicht lesbar", "code illisible", "código ilegible", "codice illeggibile")
s("shared_title", "ZDIEĽA POVOLENIA A DÁTA S", "SHARES PERMISSIONS AND DATA WITH", "TEILT BERECHTIGUNGEN UND DATEN MIT", "PARTAGE AUTORISATIONS ET DONNÉES AVEC", "COMPARTE PERMISOS Y DATOS CON", "CONDIVIDE AUTORIZZAZIONI E DATI CON")
s("shared_net",
  "Sama nežiada prístup na internet, ale zdieľa povolenia a dáta s appkou %1$s, ktorá ho má.",
  "Does not request internet access itself, but shares permissions and data with %1$s, which has it.",
  "Fordert selbst keinen Internetzugriff an, teilt aber Berechtigungen und Daten mit %1$s, die ihn hat.",
  "Ne demande pas elle-même l'accès à Internet, mais partage autorisations et données avec %1$s, qui l'a.",
  "No solicita acceso a Internet, pero comparte permisos y datos con %1$s, que sí lo tiene.",
  "Non richiede l'accesso a Internet, ma condivide autorizzazioni e dati con %1$s, che lo ha.")

# ── v1.7: mimoriadne schopnosti ──
s("caps_title", "ZAPNUTÉ MIMORIADNE SCHOPNOSTI", "SPECIAL ACCESS TURNED ON", "AKTIVIERTE SONDERZUGRIFFE", "ACCÈS SPÉCIAUX ACTIVÉS", "ACCESOS ESPECIALES ACTIVADOS", "ACCESSI SPECIALI ATTIVI")
s("cap_a11y",
  "služba dostupnosti — vidí, čo je na obrazovke, a môže ťukať za teba",
  "accessibility service — sees what is on the screen and can tap for you",
  "Bedienungshilfe — sieht den Bildschirminhalt und kann für dich tippen",
  "service d'accessibilité — voit l'écran et peut appuyer à ta place",
  "servicio de accesibilidad — ve la pantalla y puede tocar por ti",
  "servizio di accessibilità — vede lo schermo e può toccare al posto tuo")
s("cap_notif",
  "prístup k notifikáciám — číta všetky notifikácie vrátane SMS kódov",
  "notification access — reads all notifications, including SMS codes",
  "Benachrichtigungszugriff — liest alle Benachrichtigungen, auch SMS-Codes",
  "accès aux notifications — lit toutes les notifications, y compris les codes SMS",
  "acceso a notificaciones — lee todas las notificaciones, incluidos los códigos SMS",
  "accesso alle notifiche — legge tutte le notifiche, compresi i codici SMS")
s("cap_ime",
  "zapnutá klávesnica — vidí, čo píšeš, keď ju používaš",
  "enabled keyboard — sees what you type while you use it",
  "aktivierte Tastatur — sieht, was du tippst, während du sie nutzt",
  "clavier activé — voit ce que tu tapes quand tu l'utilises",
  "teclado activado — ve lo que escribes mientras lo usas",
  "tastiera attiva — vede ciò che scrivi mentre la usi")
s("cap_admin",
  "správca zariadenia — môže mať právo zamknúť alebo vymazať telefón",
  "device admin — may be allowed to lock or wipe the phone",
  "Geräteadministrator — darf das Telefon ggf. sperren oder löschen",
  "administrateur de l'appareil — peut avoir le droit de verrouiller ou effacer le téléphone",
  "administrador del dispositivo — puede tener permiso para bloquear o borrar el teléfono",
  "amministratore del dispositivo — può avere il diritto di bloccare o cancellare il telefono")
s("cap_a11y_short", "služba dostupnosti", "accessibility service", "Bedienungshilfe", "service d'accessibilité", "servicio de accesibilidad", "servizio di accessibilità")
s("cap_notif_short", "prístup k notifikáciám", "notification access", "Benachrichtigungszugriff", "accès aux notifications", "acceso a notificaciones", "accesso alle notifiche")
# %1$s = zoznam schopností
s("caps_warn",
  "Má zapnuté: %1$s. Takýto prístup zneužívajú aj škodlivé appky na krádež hesiel a kódov — nechaj ho zapnutý len appkám, ktorým veríš.",
  "Turned on: %1$s. Malicious apps abuse this kind of access to steal passwords and codes — keep it only for apps you trust.",
  "Aktiviert: %1$s. Schadsoftware missbraucht solchen Zugriff, um Passwörter und Codes zu stehlen — erlaube ihn nur Apps, denen du vertraust.",
  "Activé : %1$s. Des apps malveillantes abusent de cet accès pour voler mots de passe et codes — ne l'accorde qu'aux apps de confiance.",
  "Activado: %1$s. Las apps maliciosas abusan de este acceso para robar contraseñas y códigos; déjalo solo a apps de confianza.",
  "Attivo: %1$s. Le app dannose abusano di questo accesso per rubare password e codici — lascialo solo alle app di cui ti fidi.")

# ── v1.7: webová stránka uložená cez Chrome (WebAPK) ──
s("webapk_note",
  "Toto je webová stránka uložená na plochu cez Chrome. Beží v prehliadači, ktorý prístup na internet má — čo stránka robí, sa dá overiť len v prehliadači, nie tu.",
  "This is a website saved to the home screen via Chrome. It runs in the browser, which has internet access — what the site does can only be checked in the browser, not here.",
  "Das ist eine Website, die über Chrome auf dem Startbildschirm gespeichert wurde. Sie läuft im Browser, der Internetzugriff hat — was die Seite tut, lässt sich nur im Browser prüfen, nicht hier.",
  "C'est un site web enregistré sur l'écran d'accueil via Chrome. Il s'exécute dans le navigateur, qui a accès à Internet — ce que fait le site ne se vérifie que dans le navigateur, pas ici.",
  "Es una web guardada en la pantalla de inicio con Chrome. Funciona en el navegador, que tiene acceso a Internet: lo que hace la web solo se puede comprobar en el navegador, no aquí.",
  "È un sito web salvato nella schermata Home tramite Chrome. Funziona nel browser, che ha accesso a Internet — cosa fa il sito si può verificare solo nel browser, non qui.")
s("origin_webapk", "webová stránka nainštalovaná cez Chrome", "website installed via Chrome", "über Chrome installierte Website", "site web installé via Chrome", "web instalada con Chrome", "sito web installato tramite Chrome")

# ── v1.7: zoznam zmien a zoradenie ──
s("changes_more", "zobraziť ďalšie (%1$d) ▸", "show more (%1$d) ▸", "mehr anzeigen (%1$d) ▸", "afficher plus (%1$d) ▸", "mostrar más (%1$d) ▸", "mostra altri (%1$d) ▸")
s("changes_less", "zobraziť menej ▴", "show less ▴", "weniger anzeigen ▴", "afficher moins ▴", "mostrar menos ▴", "mostra meno ▴")
s("sort_label", "Zoradiť:", "Sort:", "Sortieren:", "Trier :", "Ordenar:", "Ordina:")
s("sort_severity", "závažnosť", "severity", "Schweregrad", "gravité", "gravedad", "gravità")
s("sort_name", "názov", "name", "Name", "nom", "nombre", "nome")
s("sort_findings", "počet nálezov", "number of findings", "Anzahl Funde", "nombre de détections", "número de hallazgos", "numero di rilevamenti")
# ── v1.9: menu „Zoradiť a filtrovať" — filter je jedna voľba, povolenia len udelené ──
s("menu_sort", "ZORADIŤ", "SORT", "SORTIEREN", "TRIER", "ORDENAR", "ORDINA")
s("menu_show", "ZOBRAZIŤ", "SHOW", "ANZEIGEN", "AFFICHER", "MOSTRAR", "MOSTRA")
s("filter_label", "Zobraziť:", "Show:", "Anzeigen:", "Afficher :", "Mostrar:", "Mostra:")
s("filter_all", "všetky", "all", "alle", "toutes", "todas", "tutte")
s("filter_warning", "s upozornením", "with a warning", "mit Warnung", "avec un avertissement", "con aviso", "con avviso")
s("filter_ads", "s reklamným trackerom", "with an ad tracker", "mit Werbe-Tracker", "avec un traceur publicitaire", "con rastreador publicitario", "con tracker pubblicitario")
s("filter_trackers", "s akýmkoľvek trackerom", "with any tracker", "mit beliebigem Tracker", "avec un traceur quelconque", "con cualquier rastreador", "con qualsiasi tracker")
s("filter_caps", "mimoriadne schopnosti", "special access", "Sonderzugriffe", "accès spéciaux", "accesos especiales", "accessi speciali")
s("filter_mic", "mikrofón — udelené", "microphone — granted", "Mikrofon — erteilt", "micro — accordé", "micrófono — concedido", "microfono — concesso")
s("filter_location", "poloha — udelené", "location — granted", "Standort — erteilt", "position — accordée", "ubicación — concedida", "posizione — concessa")
s("filter_camera", "kamera — udelené", "camera — granted", "Kamera — erteilt", "appareil photo — accordé", "cámara — concedida", "fotocamera — concessa")
s("filter_files", "všetky súbory — udelené", "all files — granted", "alle Dateien — erteilt", "tous les fichiers — accordé", "todos los archivos — concedido", "tutti i file — concesso")
s("filter_partial", "audit nevidí celý kód", "audit can't see all the code", "Audit sieht nicht den ganzen Code", "l'audit ne voit pas tout le code", "la auditoría no ve todo el código", "l'audit non vede tutto il codice")
s("filter_nonplay", "mimo Google Play", "outside Google Play", "außerhalb von Google Play", "hors Google Play", "fuera de Google Play", "fuori da Google Play")
s("filter_none", "Žiadna appka nezodpovedá filtru.", "No app matches the filter.", "Keine App entspricht dem Filter.", "Aucune app ne correspond au filtre.", "Ninguna app coincide con el filtro.", "Nessuna app corrisponde al filtro.")

# ── v1.7: ďalšie technické povolenia Androidu ──
T2 = [
 ("REORDER_TASKS", "meniť poradie spustených appiek", "reorder running apps", "laufende Apps neu anordnen", "réorganiser les apps en cours", "reordenar apps en ejecución", "riordinare le app in esecuzione"),
 ("GET_PACKAGE_SIZE", "zistiť veľkosť appiek", "see app sizes", "App-Größen sehen", "voir la taille des apps", "ver el tamaño de las apps", "vedere la dimensione delle app"),
 ("FOREGROUND_SERVICE_SPECIAL_USE", "bežať v popredí (špeciálny účel)", "run in the foreground (special use)", "im Vordergrund laufen (Sonderzweck)", "s'exécuter au premier plan (usage spécial)", "ejecutarse en primer plano (uso especial)", "essere eseguita in primo piano (uso speciale)"),
 ("FOREGROUND_SERVICE_DATA_SYNC", "bežať v popredí (synchronizácia dát)", "run in the foreground (data sync)", "im Vordergrund laufen (Datensynchronisierung)", "s'exécuter au premier plan (synchro de données)", "ejecutarse en primer plano (sincronización)", "essere eseguita in primo piano (sincronizzazione)"),
 ("FOREGROUND_SERVICE_MEDIA_PLAYBACK", "bežať v popredí (prehrávanie)", "run in the foreground (media playback)", "im Vordergrund laufen (Wiedergabe)", "s'exécuter au premier plan (lecture)", "ejecutarse en primer plano (reproducción)", "essere eseguita in primo piano (riproduzione)"),
 ("FOREGROUND_SERVICE_CONNECTED_DEVICE", "bežať v popredí (pripojené zariadenie)", "run in the foreground (connected device)", "im Vordergrund laufen (verbundenes Gerät)", "s'exécuter au premier plan (appareil connecté)", "ejecutarse en primer plano (dispositivo conectado)", "essere eseguita in primo piano (dispositivo connesso)"),
 ("FOREGROUND_SERVICE_PHONE_CALL", "bežať v popredí (hovor)", "run in the foreground (phone call)", "im Vordergrund laufen (Anruf)", "s'exécuter au premier plan (appel)", "ejecutarse en primer plano (llamada)", "essere eseguita in primo piano (chiamata)"),
 ("FOREGROUND_SERVICE_HEALTH", "bežať v popredí (zdravie a pohyb)", "run in the foreground (health)", "im Vordergrund laufen (Gesundheit)", "s'exécuter au premier plan (santé)", "ejecutarse en primer plano (salud)", "essere eseguita in primo piano (salute)"),
 ("FOREGROUND_SERVICE_REMOTE_MESSAGING", "bežať v popredí (správy)", "run in the foreground (messaging)", "im Vordergrund laufen (Nachrichten)", "s'exécuter au premier plan (messagerie)", "ejecutarse en primer plano (mensajería)", "essere eseguita in primo piano (messaggi)"),
 ("FOREGROUND_SERVICE_SYSTEM_EXEMPTED", "bežať v popredí (výnimka systému)", "run in the foreground (system exempted)", "im Vordergrund laufen (Systemausnahme)", "s'exécuter au premier plan (exemption système)", "ejecutarse en primer plano (exención del sistema)", "essere eseguita in primo piano (esenzione di sistema)"),
 ("FOREGROUND_SERVICE_MEDIA_PROCESSING", "bežať v popredí (spracovanie médií)", "run in the foreground (media processing)", "im Vordergrund laufen (Medienverarbeitung)", "s'exécuter au premier plan (traitement média)", "ejecutarse en primer plano (procesamiento multimedia)", "essere eseguita in primo piano (elaborazione media)"),
 ("MODIFY_AUDIO_SETTINGS", "meniť nastavenia zvuku", "change audio settings", "Audioeinstellungen ändern", "modifier les paramètres audio", "cambiar ajustes de audio", "modificare le impostazioni audio"),
 ("READ_SYNC_SETTINGS", "čítať nastavenia synchronizácie", "read sync settings", "Synchronisierungseinstellungen lesen", "lire les paramètres de synchro", "leer ajustes de sincronización", "leggere le impostazioni di sincronizzazione"),
 ("WRITE_SYNC_SETTINGS", "zapínať a vypínať synchronizáciu", "turn sync on and off", "Synchronisierung ein- und ausschalten", "activer et désactiver la synchro", "activar y desactivar la sincronización", "attivare e disattivare la sincronizzazione"),
 ("REQUEST_DELETE_PACKAGES", "požiadať o odinštalovanie appky", "ask to uninstall apps", "Deinstallation von Apps anfragen", "demander la désinstallation d'apps", "pedir desinstalar apps", "chiedere di disinstallare app"),
 ("UPDATE_PACKAGES_WITHOUT_USER_ACTION", "aktualizovať appky bez potvrdenia", "update apps without confirmation", "Apps ohne Bestätigung aktualisieren", "mettre à jour des apps sans confirmation", "actualizar apps sin confirmación", "aggiornare app senza conferma"),
 ("CHANGE_WIFI_MULTICAST_STATE", "prijímať skupinové vysielanie cez Wi-Fi", "receive Wi-Fi multicast", "WLAN-Multicast empfangen", "recevoir le multicast Wi-Fi", "recibir multidifusión Wi-Fi", "ricevere multicast Wi-Fi"),
 ("READ_BASIC_PHONE_STATE", "zistiť základný stav telefónu", "read basic phone state", "einfachen Telefonstatus lesen", "lire l'état de base du téléphone", "leer el estado básico del teléfono", "leggere lo stato di base del telefono"),
]
for row in T2:
    s("tperm_" + row[0], *row[1:])
T += T2

# ── v1.8: kontrola telefónu, kto čo smie, odinštalovať ──
s("nav_check", "Kontrola telefónu", "Phone check", "Telefon-Check", "Vérifier le téléphone", "Revisar el teléfono", "Controllo telefono")
s("nav_byperm", "Kto čo smie", "Who can do what", "Wer darf was", "Qui peut faire quoi", "Quién puede qué", "Chi può cosa")
s("check_title", "KONTROLA TELEFÓNU", "PHONE CHECK", "TELEFON-CHECK", "VÉRIFICATION DU TÉLÉPHONE", "REVISIÓN DEL TELÉFONO", "CONTROLLO DEL TELEFONO")
s("check_note",
  "Kontrola ukazuje len to, čo Android dovolí zistiť. Nie je to antivírus.",
  "The check shows only what Android lets an app find out. It is not an antivirus.",
  "Der Check zeigt nur, was Android eine App herausfinden lässt. Er ist kein Virenscanner.",
  "La vérification ne montre que ce qu'Android permet de savoir. Ce n'est pas un antivirus.",
  "La revisión solo muestra lo que Android permite averiguar. No es un antivirus.",
  "Il controllo mostra solo ciò che Android permette di scoprire. Non è un antivirus.")
s("check_patch_ok", "Bezpečnostná aktualizácia: %1$s", "Security update: %1$s", "Sicherheitsupdate: %1$s", "Mise à jour de sécurité : %1$s", "Actualización de seguridad: %1$s", "Aggiornamento di sicurezza: %1$s")
s("check_patch_old",
  "Bezpečnostná aktualizácia: %1$s — staršia ako 3 mesiace. Skontroluj aktualizácie systému.",
  "Security update: %1$s — older than 3 months. Check for system updates.",
  "Sicherheitsupdate: %1$s — älter als 3 Monate. Prüfe auf Systemupdates.",
  "Mise à jour de sécurité : %1$s — plus de 3 mois. Vérifie les mises à jour système.",
  "Actualización de seguridad: %1$s — de hace más de 3 meses. Busca actualizaciones del sistema.",
  "Aggiornamento di sicurezza: %1$s — più vecchio di 3 mesi. Controlla gli aggiornamenti di sistema.")
s("check_patch_unknown", "Dátum bezpečnostnej aktualizácie sa nedá zistiť.", "The security update date can't be read.", "Das Datum des Sicherheitsupdates ist nicht lesbar.", "La date de mise à jour de sécurité est illisible.", "No se puede leer la fecha de la actualización de seguridad.", "Impossibile leggere la data dell'aggiornamento di sicurezza.")
s("check_lock_ok", "Zámok obrazovky je nastavený.", "A screen lock is set.", "Eine Displaysperre ist eingerichtet.", "Un verrouillage d'écran est configuré.", "Hay un bloqueo de pantalla configurado.", "È impostato un blocco schermo.")
s("check_lock_no",
  "Telefón nemá zabezpečený zámok obrazovky — kto ho vezme do ruky, vidí všetko.",
  "The phone has no secure screen lock — anyone who picks it up sees everything.",
  "Das Telefon hat keine sichere Displaysperre — wer es in die Hand nimmt, sieht alles.",
  "Le téléphone n'a pas de verrouillage sécurisé — qui le prend voit tout.",
  "El teléfono no tiene bloqueo seguro: quien lo coja lo ve todo.",
  "Il telefono non ha un blocco sicuro — chi lo prende vede tutto.")
s("check_adb_on",
  "Ladenie USB je zapnuté — cez kábel sa dá do telefónu dostať. Vypni ho, keď ho nepotrebuješ.",
  "USB debugging is on — the phone can be accessed over a cable. Turn it off when you don't need it.",
  "USB-Debugging ist an — über ein Kabel kommt man ins Telefon. Schalte es aus, wenn du es nicht brauchst.",
  "Le débogage USB est activé — on peut accéder au téléphone par câble. Désactive-le si tu n'en as pas besoin.",
  "La depuración USB está activada: se puede acceder al teléfono por cable. Desactívala si no la necesitas.",
  "Il debug USB è attivo — si può accedere al telefono via cavo. Disattivalo se non ti serve.")
s("check_dev_on", "Možnosti pre vývojárov sú zapnuté, ladenie USB vypnuté.", "Developer options are on, USB debugging is off.", "Entwickleroptionen sind an, USB-Debugging ist aus.", "Les options pour les développeurs sont activées, le débogage USB est désactivé.", "Las opciones de desarrollador están activadas, la depuración USB no.", "Le opzioni sviluppatore sono attive, il debug USB no.")
s("check_dev_off", "Možnosti pre vývojárov sú vypnuté.", "Developer options are off.", "Entwickleroptionen sind aus.", "Les options pour les développeurs sont désactivées.", "Las opciones de desarrollador están desactivadas.", "Le opzioni sviluppatore sono disattivate.")
s("check_install_none", "Žiadna nainštalovaná aplikácia nesmie inštalovať ďalšie aplikácie.", "No installed app may install other apps.", "Keine installierte App darf andere Apps installieren.", "Aucune app installée ne peut installer d'autres apps.", "Ninguna app instalada puede instalar otras apps.", "Nessuna app installata può installare altre app.")
s("check_install_some", "Inštalovať ďalšie aplikácie smú: %1$s", "Allowed to install other apps: %1$s", "Dürfen andere Apps installieren: %1$s", "Peuvent installer d'autres apps : %1$s", "Pueden instalar otras apps: %1$s", "Possono installare altre app: %1$s")
s("check_caps_none", "Žiadna aplikácia nemá zapnutú službu dostupnosti ani prístup k notifikáciám.", "No app has an accessibility service or notification access turned on.", "Keine App hat eine Bedienungshilfe oder Benachrichtigungszugriff aktiviert.", "Aucune app n'a de service d'accessibilité ni d'accès aux notifications.", "Ninguna app tiene activado un servicio de accesibilidad ni acceso a notificaciones.", "Nessuna app ha un servizio di accessibilità o l'accesso alle notifiche.")
s("check_caps_some", "Službu dostupnosti alebo prístup k notifikáciám majú: %1$s", "Accessibility service or notification access: %1$s", "Bedienungshilfe oder Benachrichtigungszugriff: %1$s", "Service d'accessibilité ou accès aux notifications : %1$s", "Servicio de accesibilidad o acceso a notificaciones: %1$s", "Servizio di accessibilità o accesso alle notifiche: %1$s")
s("check_root_none", "Známe znaky rootu sa nenašli.", "No known signs of root were found.", "Keine bekannten Root-Anzeichen gefunden.", "Aucun signe connu de root.", "No se encontraron señales conocidas de root.", "Nessun segno noto di root.")
s("check_root_found",
  "Našli sa znaky rootu: %1$s. Aplikácia s rootom môže obísť všetky povolenia.",
  "Signs of root found: %1$s. An app with root can bypass all permissions.",
  "Root-Anzeichen gefunden: %1$s. Eine App mit Root kann alle Berechtigungen umgehen.",
  "Signes de root trouvés : %1$s. Une app avec root peut contourner toutes les autorisations.",
  "Señales de root encontradas: %1$s. Una app con root puede saltarse todos los permisos.",
  "Segni di root trovati: %1$s. Un'app con root può aggirare tutte le autorizzazioni.")
s("check_open", "Otvoriť nastavenia", "Open settings", "Einstellungen öffnen", "Ouvrir les paramètres", "Abrir ajustes", "Apri impostazioni")
s("byperm_title", "KTO ČO SMIE", "WHO CAN DO WHAT", "WER DARF WAS", "QUI PEUT FAIRE QUOI", "QUIÉN PUEDE QUÉ", "CHI PUÒ COSA")
s("byperm_scope", "Rozsah podľa hlavnej obrazovky: %1$s. Ťukni na appku pre detail.", "Scope as on the main screen: %1$s. Tap an app for details.", "Bereich wie auf dem Hauptbildschirm: %1$s. Tippe auf eine App für Details.", "Portée comme sur l'écran principal : %1$s. Appuie sur une app pour le détail.", "Alcance como en la pantalla principal: %1$s. Toca una app para ver el detalle.", "Ambito come nella schermata principale: %1$s. Tocca un'app per i dettagli.")
s("byperm_none", "nikto", "nobody", "niemand", "personne", "nadie", "nessuno")
s("byperm_location", "poloha", "location", "Standort", "position", "ubicación", "posizione")
s("byperm_contacts", "kontakty a účty", "contacts and accounts", "Kontakte und Konten", "contacts et comptes", "contactos y cuentas", "contatti e account")
s("byperm_sms", "SMS", "SMS", "SMS", "SMS", "SMS", "SMS")
s("byperm_calls", "zoznam hovorov", "call log", "Anrufliste", "journal d'appels", "registro de llamadas", "registro chiamate")
s("byperm_calendar", "kalendár", "calendar", "Kalender", "agenda", "calendario", "calendario")
s("byperm_media", "fotky, videá a hudba", "photos, videos and music", "Fotos, Videos und Musik", "photos, vidéos et musique", "fotos, vídeos y música", "foto, video e musica")
s("byperm_phone", "údaje o telefóne", "phone identity", "Telefonidentität", "identité du téléphone", "identidad del teléfono", "identità del telefono")
s("byperm_microphone", "mikrofón", "microphone", "Mikrofon", "micro", "micrófono", "microfono")
s("byperm_camera", "kamera", "camera", "Kamera", "appareil photo", "cámara", "fotocamera")
s("byperm_activity", "pohybová aktivita", "physical activity", "körperliche Aktivität", "activité physique", "actividad física", "attività fisica")
s("byperm_files", "všetky súbory", "all files", "alle Dateien", "tous les fichiers", "todos los archivos", "tutti i file")
s("cap_ime_short", "klávesnica", "keyboard", "Tastatur", "clavier", "teclado", "tastiera")
s("cap_admin_short", "správca zariadenia", "device admin", "Geräteadministrator", "administrateur de l'appareil", "administrador del dispositivo", "amministratore del dispositivo")
s("uninstall", "Odinštalovať", "Uninstall", "Deinstallieren", "Désinstaller", "Desinstalar", "Disinstalla")

# ── v2.0: kto tracker vlastní a na čo slúži (schválené 4. 11. 2026, audit-trackery-popisy.md) ──
s("libs_title", "NÁJDENÉ KNIŽNICE", "LIBRARIES FOUND", "GEFUNDENE BIBLIOTHEKEN", "BIBLIOTHÈQUES TROUVÉES", "BIBLIOTECAS ENCONTRADAS", "LIBRERIE TROVATE")
s('trk_firebase_analytics', 'Google (USA) — meria, ako sa appka používa (obrazovky, udalosti, relácie), a môže tieto údaje posúvať do reklamných služieb Google.', "Google (USA) — measures how the app is used (screens, events, sessions) and can pass this to Google's ad products.", 'Google (USA) — misst, wie die App genutzt wird (Bildschirme, Ereignisse, Sitzungen), und kann diese Daten an Googles Werbedienste weitergeben.', "Google (États-Unis) — mesure l'utilisation de l'app (écrans, événements, sessions) et peut transmettre ces données aux services publicitaires de Google.", 'Google (EE. UU.) — mide cómo se usa la app (pantallas, eventos, sesiones) y puede pasar estos datos a los servicios publicitarios de Google.', "Google (USA) — misura come viene usata l'app (schermate, eventi, sessioni) e può passare questi dati ai servizi pubblicitari di Google.")
s('trk_firebase_crashlytics', 'Google (USA) — posiela vývojárovi hlásenia o pádoch a chybách appky.', 'Google (USA) — sends the developer reports about app crashes and errors.', 'Google (USA) — sendet dem Entwickler Berichte über Abstürze und Fehler der App.', "Google (États-Unis) — envoie au développeur des rapports de plantages et d'erreurs.", 'Google (EE. UU.) — envía al desarrollador informes de fallos y errores de la app.', "Google (USA) — invia allo sviluppatore segnalazioni di crash ed errori dell'app.")
s('trk_google_admob', 'Google (USA) — zobrazuje v appke reklamy z AdMob / Google Ad Manager.', 'Google (USA) — shows ads from AdMob / Google Ad Manager in the app.', 'Google (USA) — zeigt in der App Werbung von AdMob / Google Ad Manager.', "Google (États-Unis) — affiche dans l'app des publicités d'AdMob / Google Ad Manager.", 'Google (EE. UU.) — muestra en la app anuncios de AdMob / Google Ad Manager.', "Google (USA) — mostra nell'app annunci di AdMob / Google Ad Manager.")
s('trk_firebase_performance', 'Google (USA) — meria rýchlosť appky (štart, vykresľovanie, sieťové požiadavky).', 'Google (USA) — measures app performance (start-up, rendering, network requests).', 'Google (USA) — misst die Leistung der App (Start, Darstellung, Netzwerkanfragen).', "Google (États-Unis) — mesure les performances de l'app (démarrage, affichage, requêtes réseau).", 'Google (EE. UU.) — mide el rendimiento de la app (inicio, renderizado, solicitudes de red).', "Google (USA) — misura le prestazioni dell'app (avvio, rendering, richieste di rete).")
s('trk_appsflyer', 'AppsFlyer (Izrael; americké sídlo v San Franciscu) — zisťuje, z ktorej reklamy alebo kampane si appku nainštaloval, a meria udalosti v appke.', 'AppsFlyer (Israel; US headquarters in San Francisco) — works out which ad or campaign led to your install and measures in-app events.', 'AppsFlyer (Israel; US-Hauptsitz in San Francisco) — ermittelt, über welche Anzeige oder Kampagne du die App installiert hast, und misst Ereignisse in der App.', "AppsFlyer (Israël ; siège américain à San Francisco) — identifie la publicité ou la campagne à l'origine de votre installation et mesure les événements dans l'app.", 'AppsFlyer (Israel; sede estadounidense en San Francisco) — averigua qué anuncio o campaña te llevó a instalar la app y mide eventos en la app.', "AppsFlyer (Israele; sede USA a San Francisco) — individua quale annuncio o campagna ha portato alla tua installazione e misura gli eventi nell'app.")
s('trk_meta_app_events', 'Meta (USA) — hlási Mete inštalácie, relácie a nákupy v appke na meranie reklám a tvorbu publík na cielenie reklám.', 'Meta (USA) — reports installs, app sessions and purchases to Meta to measure ads and build audiences for ad targeting.', 'Meta (USA) — meldet Installationen, App-Sitzungen und Käufe an Meta, um Werbung zu messen und Zielgruppen für gezielte Werbung aufzubauen.', "Meta (États-Unis) — signale à Meta les installations, les sessions et les achats dans l'app pour mesurer les publicités et constituer des audiences de ciblage publicitaire.", 'Meta (EE. UU.) — informa a Meta de instalaciones, sesiones y compras en la app para medir anuncios y crear audiencias para la segmentación publicitaria.', "Meta (USA) — segnala a Meta installazioni, sessioni dell'app e acquisti per misurare gli annunci e creare pubblici per il targeting pubblicitario.")
s('trk_google_analytics_services', 'Google (USA) — staré analytické SDK, ktoré Google už nepodporuje (zber dát ukončil v októbri 2019); ide o zvyšok starého kódu.', 'Google (USA) — legacy analytics SDK that Google no longer supports (data collection ended in October 2019); this is leftover old code.', 'Google (USA) — altes Analyse-SDK, das Google nicht mehr unterstützt (die Datenerfassung endete im Oktober 2019); es ist ein Rest alten Codes.', "Google (États-Unis) — ancien SDK d'analyse que Google ne prend plus en charge (la collecte de données a pris fin en octobre 2019) ; c'est un reste d'ancien code.", 'Google (EE. UU.) — SDK de analítica antiguo que Google ya no admite (la recogida de datos terminó en octubre de 2019); es un resto de código viejo.', "Google (USA) — vecchio SDK di analisi che Google non supporta più (la raccolta dei dati è terminata nell'ottobre 2019); è un residuo di vecchio codice.")
s('trk_sentry', 'Sentry (USA) — hlásenia o pádoch a chybách; vývojár ho môže prevádzkovať aj na vlastnom serveri.', 'Sentry (USA) — crash and error reporting; the developer may also run it on their own server.', 'Sentry (USA) — Absturz- und Fehlerberichte; der Entwickler kann es auch auf eigenem Server betreiben.', "Sentry (États-Unis) — rapports de plantages et d'erreurs ; le développeur peut aussi l'héberger sur son propre serveur.", 'Sentry (EE. UU.) — informes de fallos y errores; el desarrollador también puede alojarlo en su propio servidor.', 'Sentry (USA) — segnalazioni di crash ed errori; lo sviluppatore può anche ospitarlo sul proprio server.')
s('trk_microsoft_app_center', 'Microsoft (USA) — analytika a hlásenia o pádoch; službu App Center Microsoft ukončil v roku 2025, analytika a hlásenia o pádoch ešte bežia do marca 2027.', 'Microsoft (USA) — analytics and crash reports; Microsoft retired App Center in 2025, analytics and crash reports still run until March 2027.', 'Microsoft (USA) — Analyse und Absturzberichte; Microsoft hat App Center 2025 eingestellt, Analyse und Absturzberichte laufen noch bis März 2027.', "Microsoft (États-Unis) — analyse et rapports de plantages ; Microsoft a arrêté App Center en 2025, l'analyse et les rapports de plantages fonctionnent jusqu'en mars 2027.", 'Microsoft (EE. UU.) — analítica e informes de fallos; Microsoft cerró App Center en 2025, la analítica y los informes de fallos siguen hasta marzo de 2027.', 'Microsoft (USA) — analisi e segnalazioni di crash; Microsoft ha chiuso App Center nel 2025, analisi e segnalazioni restano attive fino a marzo 2027.')
s('trk_meta_audience_network', 'Meta (USA) — zobrazuje v appke reklamy od inzerentov Mety.', 'Meta (USA) — shows ads from Meta advertisers in the app.', 'Meta (USA) — zeigt in der App Werbung von Meta-Werbekunden.', "Meta (États-Unis) — affiche dans l'app des publicités d'annonceurs de Meta.", 'Meta (EE. UU.) — muestra en la app anuncios de anunciantes de Meta.', "Meta (USA) — mostra nell'app annunci di inserzionisti di Meta.")
s('trk_google_tag_manager', 'Google (USA) — podľa nastavenia na diaľku posiela udalosti z appky do analytických a marketingových nástrojov.', 'Google (USA) — forwards app events to analytics and marketing tools based on remote configuration.', 'Google (USA) — leitet App-Ereignisse nach Fernkonfiguration an Analyse- und Marketingtools weiter.', "Google (États-Unis) — transmet les événements de l'app à des outils d'analyse et de marketing selon une configuration à distance.", 'Google (EE. UU.) — reenvía eventos de la app a herramientas de analítica y marketing según una configuración remota.', "Google (USA) — inoltra gli eventi dell'app a strumenti di analisi e marketing secondo una configurazione remota.")
s('trk_dynatrace', 'Dynatrace (USA, pôvodom z Rakúska) — sleduje výkon appky, pády a akcie používateľa.', 'Dynatrace (USA, originally Austria) — monitors app performance, crashes and user actions.', 'Dynatrace (USA, ursprünglich Österreich) — überwacht Leistung, Abstürze und Nutzeraktionen der App.', "Dynatrace (États-Unis, origine autrichienne) — surveille les performances, les plantages et les actions de l'utilisateur.", 'Dynatrace (EE. UU., origen austriaco) — supervisa el rendimiento, los fallos y las acciones del usuario.', "Dynatrace (USA, di origine austriaca) — monitora prestazioni, crash e azioni dell'utente.")
s('trk_datadog', 'Datadog (USA) — sleduje výkon appky, chyby a relácie používateľov (RUM).', 'Datadog (USA) — monitors app performance, errors and user sessions (RUM).', 'Datadog (USA) — überwacht die Leistung der App, Fehler und Nutzersitzungen (RUM).', "Datadog (États-Unis) — surveille les performances de l'app, les erreurs et les sessions des utilisateurs (RUM).", 'Datadog (EE. UU.) — supervisa el rendimiento de la app, los errores y las sesiones de usuario (RUM).', "Datadog (USA) — monitora prestazioni, errori e sessioni utente dell'app (RUM).")
s('trk_segment', 'Twilio (USA) — zbiera udalosti z appky a rozposiela ich do ďalších analytických a marketingových služieb.', 'Twilio (USA) — collects app events and forwards them to other analytics and marketing services.', 'Twilio (USA) — sammelt App-Ereignisse und leitet sie an weitere Analyse- und Marketingdienste weiter.', "Twilio (États-Unis) — collecte les événements de l'app et les transmet à d'autres services d'analyse et de marketing.", 'Twilio (EE. UU.) — recoge eventos de la app y los reenvía a otros servicios de analítica y marketing.', "Twilio (USA) — raccoglie gli eventi dell'app e li inoltra ad altri servizi di analisi e marketing.")
s('trk_branch', 'Branch (USA) — odkazy, ktoré otvoria appku, a zisťovanie, z ktorej kampane prišla inštalácia.', 'Branch (USA) — links that open the app and tracking which campaign led to an install.', 'Branch (USA) — Links, die die App öffnen, und Ermittlung, aus welcher Kampagne eine Installation kam.', "Branch (États-Unis) — liens qui ouvrent l'app et suivi de la campagne à l'origine d'une installation.", 'Branch (EE. UU.) — enlaces que abren la app y seguimiento de qué campaña llevó a una instalación.', "Branch (USA) — link che aprono l'app e tracciamento della campagna da cui è arrivata un'installazione.")
s('trk_salesforce_marketing_cloud', 'Salesforce (USA) — marketingové push notifikácie a správy v appke.', 'Salesforce (USA) — marketing push notifications and in-app messages.', 'Salesforce (USA) — Marketing-Push-Benachrichtigungen und In-App-Nachrichten.', "Salesforce (États-Unis) — notifications push marketing et messages dans l'app.", 'Salesforce (EE. UU.) — notificaciones push de marketing y mensajes en la app.', "Salesforce (USA) — notifiche push di marketing e messaggi nell'app.")
s('trk_singular', 'Singular (USA) — zisťuje, z ktorej reklamy prišla inštalácia, a meria marketing.', 'Singular (USA) — attributes installs to ads and measures marketing.', 'Singular (USA) — ordnet Installationen der Werbung zu und misst Marketing.', 'Singular (États-Unis) — attribue les installations aux publicités et mesure le marketing.', 'Singular (EE. UU.) — atribuye las instalaciones a anuncios y mide el marketing.', 'Singular (USA) — attribuisce le installazioni agli annunci e misura il marketing.')
s('trk_adjust', 'AppLovin (USA; Adjust sídli v Nemecku) — zisťuje, z ktorej reklamy prišla inštalácia, a meria udalosti v appke.', 'AppLovin (USA; Adjust is based in Germany) — attributes installs to ads and measures in-app events.', 'AppLovin (USA; Adjust sitzt in Deutschland) — ordnet Installationen der Werbung zu und misst Ereignisse in der App.', "AppLovin (États-Unis ; Adjust est basé en Allemagne) — attribue les installations aux publicités et mesure les événements dans l'app.", 'AppLovin (EE. UU.; Adjust tiene sede en Alemania) — atribuye instalaciones a anuncios y mide eventos en la app.', "AppLovin (USA; Adjust ha sede in Germania) — attribuisce le installazioni agli annunci e misura gli eventi nell'app.")
s('trk_vungle', 'Liftoff (USA) — zobrazuje v appke videoreklamy a ďalšie reklamy (dnes Liftoff Monetize).', 'Liftoff (USA) — shows video and other ads in the app (now Liftoff Monetize).', 'Liftoff (USA) — zeigt in der App Video- und andere Werbung (heute Liftoff Monetize).', "Liftoff (États-Unis) — affiche dans l'app des publicités vidéo et autres (aujourd'hui Liftoff Monetize).", 'Liftoff (EE. UU.) — muestra en la app anuncios en vídeo y otros (hoy Liftoff Monetize).', "Liftoff (USA) — mostra nell'app video e altri annunci (oggi Liftoff Monetize).")
s('trk_huawei_ads', 'Huawei (Čína) — zobrazuje v appke reklamy z reklamnej siete Huawei.', "Huawei (China) — shows ads from Huawei's ad network in the app.", 'Huawei (China) — zeigt in der App Werbung aus Huaweis Werbenetzwerk.', "Huawei (Chine) — affiche dans l'app des publicités du réseau publicitaire de Huawei.", 'Huawei (China) — muestra en la app anuncios de la red publicitaria de Huawei.', "Huawei (Cina) — mostra nell'app annunci della rete pubblicitaria di Huawei.")
s('trk_onesignal', 'OneSignal (USA) — push notifikácie a správy v appke.', 'OneSignal (USA) — push notifications and in-app messages.', 'OneSignal (USA) — Push-Benachrichtigungen und In-App-Nachrichten.', "OneSignal (États-Unis) — notifications push et messages dans l'app.", 'OneSignal (EE. UU.) — notificaciones push y mensajes en la app.', "OneSignal (USA) — notifiche push e messaggi nell'app.")
s('trk_braze', 'Braze (USA) — marketingové push notifikácie, správy v appke a analytika používateľov.', 'Braze (USA) — marketing push notifications, in-app messages and user analytics.', 'Braze (USA) — Marketing-Push-Benachrichtigungen, In-App-Nachrichten und Nutzeranalyse.', "Braze (États-Unis) — notifications push marketing, messages dans l'app et analyse des utilisateurs.", 'Braze (EE. UU.) — notificaciones push de marketing, mensajes en la app y analítica de usuarios.', "Braze (USA) — notifiche push di marketing, messaggi nell'app e analisi degli utenti.")
s('trk_mixpanel', 'Mixpanel (USA) — analytika akcií používateľa v appke.', 'Mixpanel (USA) — analytics of user actions in the app.', 'Mixpanel (USA) — Analyse der Nutzeraktionen in der App.', "Mixpanel (États-Unis) — analyse des actions de l'utilisateur dans l'app.", 'Mixpanel (EE. UU.) — analítica de las acciones del usuario en la app.', "Mixpanel (USA) — analisi delle azioni dell'utente nell'app.")
s('trk_acra', 'open-source projekt, nie komerčná služba — hlásenia o pádoch idú tam, kam ich nastaví vývojár appky (napríklad na jeho vlastný server alebo e-mail).', 'open-source project, not a commercial service — crash reports go wherever the app developer sets (for example their own server or email).', 'Open-Source-Projekt, kein kommerzieller Dienst — Absturzberichte gehen dorthin, wo der App-Entwickler es einstellt (zum Beispiel auf seinen eigenen Server oder per E-Mail).', "projet open source, pas un service commercial — les rapports de plantages vont là où le développeur de l'app le décide (par exemple son propre serveur ou une adresse e-mail).", 'proyecto de código abierto, no un servicio comercial — los informes de fallos van adonde los configure el desarrollador de la app (por ejemplo, su propio servidor o correo electrónico).', "progetto open source, non un servizio commerciale — le segnalazioni di crash vanno dove le imposta lo sviluppatore dell'app (ad esempio il suo server o la sua email).")
s('trk_bytedance_pangle', 'ByteDance (Čína) — zobrazuje v appke reklamy z reklamnej siete ByteDance (firma za TikTokom).', "ByteDance (China) — shows ads from ByteDance's ad network (the company behind TikTok).", 'ByteDance (China) — zeigt in der App Werbung aus dem Werbenetzwerk von ByteDance (Firma hinter TikTok).', "ByteDance (Chine) — affiche des publicités du réseau publicitaire de ByteDance (l'entreprise derrière TikTok).", 'ByteDance (China) — muestra anuncios de la red publicitaria de ByteDance (la empresa detrás de TikTok).', "ByteDance (Cina) — mostra annunci della rete pubblicitaria di ByteDance (l'azienda dietro TikTok).")
s('trk_bigo_ads', 'BIGO, súčasť JOYY (Singapur) — zobrazuje v appke reklamy z reklamnej siete BIGO.', "BIGO, part of JOYY (Singapore) — shows ads from BIGO's ad network in the app.", 'BIGO, Teil von JOYY (Singapur) — zeigt in der App Werbung aus dem Werbenetzwerk von BIGO.', "BIGO, filiale de JOYY (Singapour) — affiche dans l'app des publicités du réseau publicitaire BIGO.", 'BIGO, parte de JOYY (Singapur) — muestra en la app anuncios de la red publicitaria de BIGO.', "BIGO, parte di JOYY (Singapore) — mostra nell'app annunci della rete pubblicitaria di BIGO.")
s('trk_hockeyapp', 'Microsoft (USA) — staré SDK na hlásenia o pádoch; Microsoft HockeyApp ukončil a nahradil službou App Center, ide o zvyšok starého kódu.', 'Microsoft (USA) — old crash-reporting SDK; Microsoft retired HockeyApp in favour of App Center, this is leftover old code.', 'Microsoft (USA) — altes SDK für Absturzberichte; Microsoft hat HockeyApp zugunsten von App Center eingestellt, es ist ein Rest alten Codes.', "Microsoft (États-Unis) — ancien SDK de rapports de plantages ; Microsoft a arrêté HockeyApp au profit d'App Center, c'est un reste d'ancien code.", 'Microsoft (EE. UU.) — SDK antiguo de informes de fallos; Microsoft retiró HockeyApp en favor de App Center, es un resto de código viejo.', 'Microsoft (USA) — vecchio SDK per le segnalazioni di crash; Microsoft ha dismesso HockeyApp a favore di App Center, è un residuo di vecchio codice.')
s('trk_applovin', 'AppLovin (USA) — zobrazuje v appke reklamy a dražbou vyberá, čia reklama sa ukáže.', "AppLovin (USA) — shows ads in the app and auctions which network's ad is shown.", 'AppLovin (USA) — zeigt in der App Werbung und versteigert, wessen Anzeige erscheint.', "AppLovin (États-Unis) — affiche des publicités dans l'app et met aux enchères celle qui sera montrée.", 'AppLovin (EE. UU.) — muestra anuncios en la app y subasta qué anuncio se muestra.', "AppLovin (USA) — mostra annunci nell'app e mette all'asta quale annuncio appare.")
s('trk_exponea_bloomreach', 'Bloomreach (USA; Exponea vznikla na Slovensku) — marketingové udalosti, push notifikácie a správy v appke.', 'Bloomreach (USA; Exponea was founded in Slovakia) — marketing events, push notifications and in-app messages.', 'Bloomreach (USA; Exponea wurde in der Slowakei gegründet) — Marketing-Ereignisse, Push-Benachrichtigungen und In-App-Nachrichten.', "Bloomreach (États-Unis ; Exponea a été fondée en Slovaquie) — événements marketing, notifications push et messages dans l'app.", 'Bloomreach (EE. UU.; Exponea se fundó en Eslovaquia) — eventos de marketing, notificaciones push y mensajes en la app.', "Bloomreach (USA; Exponea è nata in Slovacchia) — eventi di marketing, notifiche push e messaggi nell'app.")
s('trk_mintegral', 'Mobvista (Singapur; vznikol v Číne) — zobrazuje v appke reklamy z reklamnej siete Mintegral.', 'Mobvista (Singapore; founded in China) — shows ads from the Mintegral ad network in the app.', 'Mobvista (Singapur; in China gegründet) — zeigt in der App Werbung aus dem Werbenetzwerk Mintegral.', "Mobvista (Singapour ; fondé en Chine) — affiche dans l'app des publicités du réseau publicitaire Mintegral.", 'Mobvista (Singapur; fundada en China) — muestra en la app anuncios de la red publicitaria Mintegral.', "Mobvista (Singapore; fondata in Cina) — mostra nell'app annunci della rete pubblicitaria Mintegral.")
s('trk_yandex_ads', 'Yandex (Rusko) — zobrazuje v appke reklamy z reklamnej siete Yandexu.', "Yandex (Russia) — shows ads from Yandex's ad network in the app.", 'Yandex (Russland) — zeigt in der App Werbung aus dem Werbenetzwerk von Yandex.', "Yandex (Russie) — affiche dans l'app des publicités du réseau publicitaire de Yandex.", 'Yandex (Rusia) — muestra en la app anuncios de la red publicitaria de Yandex.', "Yandex (Russia) — mostra nell'app annunci della rete pubblicitaria di Yandex.")
s('trk_contentsquare', 'Contentsquare (Francúzsko) — analytika správania v appke, prípadne záznam relácie.', 'Contentsquare (France) — analytics of in-app behaviour, optionally session replay.', 'Contentsquare (Frankreich) — Analyse des Verhaltens in der App, optional Sitzungsaufzeichnung.', "Contentsquare (France) — analyse du comportement dans l'app, éventuellement enregistrement de session.", 'Contentsquare (Francia) — analítica del comportamiento en la app, opcionalmente grabación de sesiones.', "Contentsquare (Francia) — analisi del comportamento nell'app, opzionalmente registrazione della sessione.")
s('trk_leanplum', 'CleverTap (USA) — marketingové správy a A/B testovanie; CleverTap kúpil Leanplum v roku 2022.', 'CleverTap (USA) — marketing messages and A/B testing; CleverTap bought Leanplum in 2022.', 'CleverTap (USA) — Marketingnachrichten und A/B-Tests; CleverTap hat Leanplum 2022 gekauft.', 'CleverTap (États-Unis) — messages marketing et tests A/B ; CleverTap a racheté Leanplum en 2022.', 'CleverTap (EE. UU.) — mensajes de marketing y pruebas A/B; CleverTap compró Leanplum en 2022.', 'CleverTap (USA) — messaggi di marketing e test A/B; CleverTap ha acquisito Leanplum nel 2022.')
s('trk_bugsnag', 'SmartBear (USA) — hlásenia o pádoch a chybách appky.', 'SmartBear (USA) — app crash and error reporting.', 'SmartBear (USA) — Absturz- und Fehlerberichte der App.', "SmartBear (États-Unis) — rapports de plantages et d'erreurs de l'app.", 'SmartBear (EE. UU.) — informes de fallos y errores de la app.', "SmartBear (USA) — segnalazioni di crash ed errori dell'app.")
s('trk_comscore', 'Comscore (USA) — meria sledovanosť obsahu pre prieskumy trhu.', 'Comscore (USA) — measures content audiences for market research.', 'Comscore (USA) — misst die Reichweite von Inhalten für Marktforschung.', "Comscore (États-Unis) — mesure l'audience des contenus pour des études de marché.", 'Comscore (EE. UU.) — mide la audiencia de contenidos para estudios de mercado.', "Comscore (USA) — misura l'audience dei contenuti per ricerche di mercato.")
s('trk_appmetrica', 'Yandex (Rusko) — analytika, hlásenia o pádoch a zisťovanie pôvodu inštalácie.', 'Yandex (Russia) — analytics, crash reports and install attribution.', 'Yandex (Russland) — Analyse, Absturzberichte und Zuordnung von Installationen.', 'Yandex (Russie) — analyse, rapports de plantages et attribution des installations.', 'Yandex (Rusia) — analítica, informes de fallos y atribución de instalaciones.', 'Yandex (Russia) — analisi, segnalazioni di crash e attribuzione delle installazioni.')
s('trk_vk_mytarget', 'VK (Rusko) — zobrazuje v appke reklamy z reklamnej siete VK.', "VK (Russia) — shows ads from VK's ad network in the app.", 'VK (Russland) — zeigt in der App Werbung aus dem Werbenetzwerk von VK.', "VK (Russie) — affiche dans l'app des publicités du réseau publicitaire de VK.", 'VK (Rusia) — muestra en la app anuncios de la red publicitaria de VK.', "VK (Russia) — mostra nell'app annunci della rete pubblicitaria di VK.")
s('trk_ironsource', 'Unity (USA) — sprostredkúva reklamy medzi reklamnými sieťami a zobrazuje ich v appke (Unity LevelPlay, predtým ironSource); vlastná reklamná sieť ironSource ukončila priame kampane 30. 4. 2026.', "Unity (USA) — mediates between ad networks and shows ads in the app (Unity LevelPlay, formerly ironSource); ironSource's own ad network stopped direct campaigns on 30 Apr 2026.", 'Unity (USA) — vermittelt zwischen Werbenetzwerken und zeigt Werbung in der App (Unity LevelPlay, früher ironSource); das eigene Werbenetzwerk von ironSource hat direkte Kampagnen am 30. April 2026 eingestellt.', "Unity (États-Unis) — fait la médiation entre réseaux publicitaires et affiche des publicités dans l'app (Unity LevelPlay, anciennement ironSource) ; le réseau publicitaire propre d'ironSource a cessé les campagnes directes le 30 avr. 2026.", 'Unity (EE. UU.) — hace de mediador entre redes publicitarias y muestra anuncios en la app (Unity LevelPlay, antes ironSource); la red publicitaria propia de ironSource dejó de ofrecer campañas directas el 30 abr. 2026.', "Unity (USA) — fa da mediazione tra reti pubblicitarie e mostra annunci nell'app (Unity LevelPlay, in precedenza ironSource); la rete pubblicitaria propria di ironSource ha interrotto le campagne dirette il 30 apr. 2026.")
s('trk_moengage', 'MoEngage (USA/India) — analytika, push notifikácie a marketingové správy.', 'MoEngage (USA/India) — analytics, push notifications and marketing messages.', 'MoEngage (USA/Indien) — Analyse, Push-Benachrichtigungen und Marketing-Nachrichten.', 'MoEngage (États-Unis/Inde) — analyse, notifications push et messages marketing.', 'MoEngage (EE. UU./India) — analítica, notificaciones push y mensajes de marketing.', 'MoEngage (USA/India) — analisi, notifiche push e messaggi di marketing.')
s('trk_inmobi', 'InMobi (Singapur/India) — zobrazuje v appke reklamy z reklamnej siete InMobi.', 'InMobi (Singapore/India) — shows ads from the InMobi ad network in the app.', 'InMobi (Singapur/Indien) — zeigt in der App Werbung aus dem Werbenetzwerk InMobi.', "InMobi (Singapour/Inde) — affiche dans l'app des publicités du réseau InMobi.", 'InMobi (Singapur/India) — muestra en la app anuncios de la red InMobi.', "InMobi (Singapore/India) — mostra nell'app annunci della rete InMobi.")
s('trk_adobe_experience_platform', 'Adobe (USA) — posiela analytické a marketingové údaje z appky do služieb Adobe.', 'Adobe (USA) — sends app analytics and marketing data to Adobe services.', 'Adobe (USA) — sendet Analyse- und Marketingdaten der App an Adobe-Dienste.', "Adobe (États-Unis) — envoie des données d'analyse et de marketing de l'app aux services d'Adobe.", 'Adobe (EE. UU.) — envía datos de analítica y marketing de la app a los servicios de Adobe.', "Adobe (USA) — invia dati di analisi e marketing dell'app ai servizi di Adobe.")
s('trk_digital_turbine', 'DT, predtým Digital Turbine (USA) — technológia na reklamu a distribúciu appiek; ktorý konkrétny produkt to je, sa nepodarilo overiť.', 'DT, formerly Digital Turbine (USA) — advertising and app-distribution technology; which exact product this is could not be verified.', 'DT, früher Digital Turbine (USA) — Technologie für Werbung und App-Vertrieb; um welches Produkt genau es sich handelt, ließ sich nicht überprüfen.', "DT, anciennement Digital Turbine (États-Unis) — technologie de publicité et de distribution d'apps ; le produit exact n'a pas pu être vérifié.", 'DT, antes Digital Turbine (EE. UU.) — tecnología de publicidad y distribución de apps; no se pudo verificar de qué producto concreto se trata.', 'DT, in precedenza Digital Turbine (USA) — tecnologia pubblicitaria e di distribuzione delle app; non è stato possibile verificare di quale prodotto esatto si tratti.')
s('trk_datadome', 'DataDome (vznikol vo Francúzsku; sídla v New Yorku, Paríži a Singapure) — ochrana pred botmi a podvodmi v komunikácii appky.', "DataDome (founded in France; headquarters in New York, Paris and Singapore) — protection against bots and fraud in the app's traffic.", 'DataDome (in Frankreich gegründet; Hauptsitze in New York, Paris und Singapur) — Schutz vor Bots und Betrug im Datenverkehr der App.', "DataDome (fondé en France ; sièges à New York, Paris et Singapour) — protection contre les bots et la fraude dans le trafic de l'app.", 'DataDome (fundada en Francia; sedes en Nueva York, París y Singapur) — protección contra bots y fraude en el tráfico de la app.', "DataDome (fondata in Francia; sedi a New York, Parigi e Singapore) — protezione da bot e frodi nel traffico dell'app.")
# ── v2.1: popisy ďalších trackerov (3× nezávisle overené 6. 11. 2026, audit-trackery-popisy.md) ──
s('trk_unity_ads', 'Unity (USA) — zobrazuje v appke alebo hre videoreklamy a iné reklamy zo siete Unity Ads.', 'Unity (USA) — shows video and other ads from the Unity Ads network in the app or game.', 'Unity (USA) — zeigt in der App oder im Spiel Videoanzeigen und andere Werbung aus dem Netzwerk Unity Ads.', "Unity (États-Unis) — affiche dans l'app ou le jeu des publicités vidéo et d'autres publicités du réseau Unity Ads.", 'Unity (EE. UU.) — muestra en la app o el juego anuncios en vídeo y de otro tipo de la red Unity Ads.', "Unity (USA) — mostra nell'app o nel gioco annunci video e di altro tipo della rete Unity Ads.")
s('trk_unity_mediation', 'Unity (USA) — staré SDK na sprostredkovanie reklám medzi sieťami, nahradené Unity LevelPlay; ide o zvyšok starého kódu.', 'Unity (USA) — old ad-mediation SDK between ad networks, replaced by Unity LevelPlay; this is leftover old code.', 'Unity (USA) — altes SDK zur Anzeigenvermittlung zwischen Werbenetzwerken, ersetzt durch Unity LevelPlay; es ist ein Rest alten Codes.', "Unity (États-Unis) — ancien SDK de médiation publicitaire entre réseaux, remplacé par Unity LevelPlay ; c'est un reste d'ancien code.", 'Unity (EE. UU.) — SDK antiguo de mediación de anuncios entre redes publicitarias, sustituido por Unity LevelPlay; es un resto de código viejo.', 'Unity (USA) — vecchio SDK di mediazione pubblicitaria tra reti, sostituito da Unity LevelPlay; è un residuo di vecchio codice.')
s('trk_chartboost', 'LoopMe (Veľká Británia) — zobrazuje reklamy v appkách a hrách zo siete Chartboost.', 'LoopMe (UK) — shows ads from the Chartboost network in apps and games.', 'LoopMe (Großbritannien) — zeigt in Apps und Spielen Werbung aus dem Chartboost-Netzwerk.', 'LoopMe (Royaume-Uni) — affiche des publicités du réseau Chartboost dans les apps et les jeux.', 'LoopMe (Reino Unido) — muestra anuncios de la red Chartboost en apps y juegos.', 'LoopMe (Regno Unito) — mostra annunci della rete Chartboost in app e giochi.')
s('trk_adcolony', 'Affle (India) — zobrazuje v appke reklamy z reklamnej siete AdColony; Affle kúpil AdColony od firmy DT (predtým Digital Turbine) v roku 2026.', 'Affle (India) — shows ads from the AdColony ad network in the app; Affle bought AdColony from DT (formerly Digital Turbine) in 2026.', 'Affle (Indien) — zeigt in der App Werbung aus dem Werbenetzwerk AdColony; Affle hat AdColony 2026 von DT (früher Digital Turbine) gekauft.', "Affle (Inde) — affiche dans l'app des publicités du réseau publicitaire AdColony ; Affle a racheté AdColony à DT (anciennement Digital Turbine) en 2026.", 'Affle (India) — muestra en la app anuncios de la red publicitaria AdColony; Affle compró AdColony a DT (antes Digital Turbine) en 2026.', "Affle (India) — mostra nell'app annunci della rete pubblicitaria AdColony; Affle ha acquisito AdColony da DT (in precedenza Digital Turbine) nel 2026.")
s('trk_fyber', 'DT, predtým Digital Turbine (USA) — zobrazuje reklamy a sprostredkúva ich medzi reklamnými sieťami (predtým Fyber).', 'DT, formerly Digital Turbine (USA) — shows ads and mediates between ad networks (formerly Fyber).', 'DT, früher Digital Turbine (USA) — zeigt Werbung und vermittelt zwischen Werbenetzwerken (früher Fyber).', 'DT, anciennement Digital Turbine (États-Unis) — affiche des publicités et fait la médiation entre réseaux publicitaires (anciennement Fyber).', 'DT, antes Digital Turbine (EE. UU.) — muestra anuncios y hace de mediador entre redes publicitarias (antes Fyber).', 'DT, in precedenza Digital Turbine (USA) — mostra annunci e fa da mediazione tra reti pubblicitarie (in precedenza Fyber).')
s('trk_smaato', 'Verve (Írsko) — predáva reklamný priestor v appke a zobrazuje reklamy (burza predtým Smaato).', "Verve (Ireland) — sells the app's ad space and shows ads (exchange formerly Smaato).", 'Verve (Irland) — verkauft die Werbeflächen der App und zeigt Werbung (Werbebörse, früher Smaato).', "Verve (Irlande) — vend l'espace publicitaire de l'app et affiche des publicités (plateforme d'échange anciennement Smaato).", 'Verve (Irlanda) — vende el espacio publicitario de la app y muestra anuncios (plataforma de intercambio publicitario, antes Smaato).', "Verve (Irlanda) — vende lo spazio pubblicitario dell'app e mostra annunci (exchange in precedenza Smaato).")
s('trk_mopub', 'AppLovin (USA) — staré reklamné SDK od Twitteru; AppLovin ho v roku 2022 kúpil a ukončil, ide o zvyšok starého kódu.', 'AppLovin (USA) — old ad SDK from Twitter; AppLovin bought it in 2022 and shut it down, this is leftover old code.', 'AppLovin (USA) — altes Werbe-SDK von Twitter; AppLovin hat es 2022 gekauft und eingestellt, es ist ein Rest alten Codes.', "AppLovin (États-Unis) — ancien SDK publicitaire de Twitter ; AppLovin l'a racheté en 2022 et l'a arrêté, c'est un reste d'ancien code.", 'AppLovin (EE. UU.) — SDK publicitario antiguo de Twitter; AppLovin lo compró en 2022 y lo cerró, es un resto de código viejo.', 'AppLovin (USA) — vecchio SDK pubblicitario di Twitter; AppLovin lo ha acquisito nel 2022 e lo ha chiuso, è un residuo di vecchio codice.')
s('trk_tapjoy', 'Unity (USA) — ponuková stena (offerwall): za splnenie reklamných ponúk dáva virtuálnu menu v appke.', 'Unity (USA) — offerwall: gives in-app virtual currency for completing ad offers.', 'Unity (USA) — Offerwall: gibt virtuelle Währung in der App für das Erfüllen von Werbeangeboten.', "Unity (États-Unis) — mur d'offres (offerwall) : donne de la monnaie virtuelle dans l'app en échange d'offres publicitaires accomplies.", 'Unity (EE. UU.) — muro de ofertas (offerwall): da moneda virtual en la app a cambio de completar ofertas publicitarias.', "Unity (USA) — offerwall: dà valuta virtuale nell'app in cambio del completamento di offerte pubblicitarie.")
s('trk_startapp', 'Start.io (USA) — zobrazuje v appke reklamy zo siete Start.io (predtým StartApp); podľa jej zásad ochrany súkromia zbiera aj údaje o zariadení a polohe a môže ich predávať alebo licencovať partnerom.', 'Start.io (USA) — shows ads from the Start.io network (formerly StartApp) in the app; according to its privacy policy it also collects device and location data and may sell or license it to partners.', 'Start.io (USA) — zeigt in der App Werbung aus dem Start.io-Netzwerk (früher StartApp); laut seiner Datenschutzerklärung erfasst es auch Geräte- und Standortdaten und kann sie an Partner verkaufen oder lizenzieren.', "Start.io (États-Unis) — affiche dans l'app des publicités du réseau Start.io (anciennement StartApp) ; selon sa politique de confidentialité, il collecte aussi des données sur l'appareil et la localisation et peut les vendre ou les concéder sous licence à des partenaires.", 'Start.io (EE. UU.) — muestra en la app anuncios de la red Start.io (antes StartApp); según su política de privacidad, también recoge datos del dispositivo y de ubicación y puede venderlos o cederlos bajo licencia a socios.', "Start.io (USA) — mostra nell'app annunci della rete Start.io (in precedenza StartApp); secondo la sua informativa sulla privacy raccoglie anche dati del dispositivo e di posizione e può venderli o concederli in licenza a partner.")
s('trk_pubnative', 'Verve (Írsko; SDK prevádzkuje Verve Group Europe v Nemecku) — zobrazuje reklamy z reklamného trhu Verve (SDK HyBid, pôvodne PubNative).', "Verve (Ireland; the SDK is run by Verve Group Europe in Germany) — shows ads from Verve's ad marketplace (HyBid SDK, originally PubNative).", 'Verve (Irland; das SDK betreibt Verve Group Europe in Deutschland) — zeigt Werbung aus dem Werbemarktplatz von Verve (HyBid-SDK, ursprünglich PubNative).', "Verve (Irlande ; le SDK est exploité par Verve Group Europe en Allemagne) — affiche des publicités de la place de marché publicitaire de Verve (SDK HyBid, à l'origine PubNative).", 'Verve (Irlanda; el SDK lo gestiona Verve Group Europe en Alemania) — muestra anuncios del mercado publicitario de Verve (SDK HyBid, originalmente PubNative).', "Verve (Irlanda; l'SDK è gestito da Verve Group Europe in Germania) — mostra annunci dal marketplace pubblicitario di Verve (HyBid SDK, originariamente PubNative).")
s('trk_criteo', 'Criteo (právne sídlo v Luxembursku; vzniklo vo Francúzsku) — predáva reklamný priestor v appke inzerentom Criteo cez aukciu; toto SDK Criteo 30. 9. 2025 označilo za ukončené, ide pravdepodobne o zvyšok starého kódu.', "Criteo (legal seat in Luxembourg; founded in France) — sells the app's ad space to Criteo advertisers via bidding; Criteo deprecated this SDK on 30 Sep 2025, this is likely leftover old code.", 'Criteo (rechtlicher Sitz in Luxemburg; in Frankreich gegründet) — verkauft die Werbeflächen der App per Gebotsverfahren an Criteo-Werbekunden; Criteo hat dieses SDK am 30. September 2025 als eingestellt markiert, es ist wahrscheinlich ein Rest alten Codes.', "Criteo (siège légal au Luxembourg ; fondé en France) — vend l'espace publicitaire de l'app aux annonceurs de Criteo par enchères ; Criteo a déclaré ce SDK obsolète le 30 sept. 2025, c'est probablement un reste d'ancien code.", 'Criteo (domicilio legal en Luxemburgo; fundada en Francia) — vende el espacio publicitario de la app a anunciantes de Criteo mediante pujas; Criteo declaró obsoleto este SDK el 30 sept. 2025, probablemente es un resto de código viejo.', "Criteo (sede legale in Lussemburgo; fondata in Francia) — vende lo spazio pubblicitario dell'app agli inserzionisti di Criteo tramite offerte; Criteo ha deprecato questo SDK il 30 set. 2025, probabilmente è un residuo di vecchio codice.")
s('trk_amazon_ads', 'Amazon (USA) — dodáva do appky reklamy od Amazonu a ďalších zdrojov cez spoločnú aukciu (Amazon Publisher Services).', 'Amazon (USA) — supplies ads from Amazon and other demand sources to the app via a unified auction (Amazon Publisher Services).', 'Amazon (USA) — liefert Werbung von Amazon und weiteren Nachfragequellen über eine gemeinsame Auktion in die App (Amazon Publisher Services).', "Amazon (États-Unis) — fournit à l'app des publicités d'Amazon et d'autres sources de demande via une enchère unifiée (Amazon Publisher Services).", 'Amazon (EE. UU.) — suministra a la app anuncios de Amazon y de otras fuentes de demanda mediante una subasta unificada (Amazon Publisher Services).', "Amazon (USA) — fornisce all'app annunci di Amazon e di altre fonti di domanda tramite un'asta unificata (Amazon Publisher Services).")
s('trk_admost', 'Admost (podľa firmy sídla v Londýne a Istanbule) — sprostredkúva reklamy z viacerých reklamných sietí v appke (mediácia).', 'Admost (headquarters in London and Istanbul, according to the company) — mediates ads from several ad networks in the app.', 'Admost (laut Unternehmen Hauptsitze in London und Istanbul) — vermittelt Werbung aus mehreren Werbenetzwerken in der App.', "Admost (sièges à Londres et Istanbul, selon l'entreprise) — fait la médiation des publicités de plusieurs réseaux publicitaires dans l'app.", 'Admost (sedes en Londres y Estambul, según la empresa) — hace de mediador de anuncios de varias redes publicitarias en la app.', "Admost (sedi a Londra e Istanbul, secondo l'azienda) — fa da mediazione per annunci di diverse reti pubblicitarie nell'app.")
s('trk_bidmachine', 'BidMachine (USA) — predáva reklamný priestor v appke cez aukciu (reklamná burza) a zobrazuje reklamy.', "BidMachine (USA) — sells the app's ad space via auction (ad exchange) and shows ads.", 'BidMachine (USA) — verkauft die Werbeflächen der App per Auktion (Werbebörse) und zeigt Werbung.', "BidMachine (États-Unis) — vend l'espace publicitaire de l'app par enchères (plateforme d'échange publicitaire) et affiche des publicités.", 'BidMachine (EE. UU.) — vende el espacio publicitario de la app mediante subasta (plataforma de intercambio publicitario) y muestra anuncios.', "BidMachine (USA) — vende lo spazio pubblicitario dell'app tramite asta (ad exchange) e mostra annunci.")
s('trk_ogury', 'Ogury (Veľká Británia) — zobrazuje v appke reklamy cielené podľa skupín publika („persón“); podľa jej zásad ochrany súkromia zbiera reklamné ID a IP adresy a používa ich okrem iného na tvorbu týchto persón.', "Ogury (UK) — shows ads in the app targeted by audience 'personas'; according to its privacy policy it collects advertising IDs and IP addresses and uses them, among other things, to build these personas.", 'Ogury (Großbritannien) — zeigt in der App Werbung, die auf Zielgruppen-„Personas“ ausgerichtet ist; laut seiner Datenschutzerklärung erfasst es Werbe-IDs und IP-Adressen und nutzt sie unter anderem, um diese Personas zu bilden.', "Ogury (Royaume-Uni) — affiche dans l'app des publicités ciblées selon des « personas » d'audience ; selon sa politique de confidentialité, il collecte les identifiants publicitaires et les adresses IP et les utilise, entre autres, pour constituer ces personas.", 'Ogury (Reino Unido) — muestra en la app anuncios segmentados por «personas» de audiencia; según su política de privacidad, recoge identificadores publicitarios y direcciones IP y los usa, entre otras cosas, para crear estas personas.', "Ogury (Regno Unito) — mostra nell'app annunci mirati in base a 'personas' di pubblico; secondo la sua informativa sulla privacy raccoglie ID pubblicitari e indirizzi IP e li usa, tra l'altro, per creare queste personas.")
s('trk_teads', 'Teads (USA) — zobrazuje v appke videoreklamy a odporúčaný obsah vrátane sponzorovaných odkazov.', 'Teads (USA) — shows video ads and content recommendations, including sponsored links, in the app.', 'Teads (USA) — zeigt in der App Videoanzeigen und Inhaltsempfehlungen, einschließlich gesponserter Links.', "Teads (États-Unis) — affiche dans l'app des publicités vidéo et des recommandations de contenu, y compris des liens sponsorisés.", 'Teads (EE. UU.) — muestra en la app anuncios en vídeo y recomendaciones de contenido, incluidos enlaces patrocinados.', "Teads (USA) — mostra nell'app annunci video e raccomandazioni di contenuti, inclusi link sponsorizzati.")
s('trk_appodeal', 'Appodeal (USA) — zobrazuje v appke reklamy a sprostredkúva ich medzi viacerými reklamnými sieťami.', 'Appodeal (USA) — shows ads in the app and mediates between multiple ad networks.', 'Appodeal (USA) — zeigt Werbung in der App und vermittelt zwischen mehreren Werbenetzwerken.', "Appodeal (États-Unis) — affiche des publicités dans l'app et fait la médiation entre plusieurs réseaux publicitaires.", 'Appodeal (EE. UU.) — muestra anuncios en la app y hace de mediador entre varias redes publicitarias.', "Appodeal (USA) — mostra annunci nell'app e fa da mediazione tra più reti pubblicitarie.")
s('trk_verizon_yahoo_ads', 'Yahoo (USA) — staré reklamné SDK (Verizon Ads / Yahoo); Google ho označuje za zastarané, ide o zvyšok starého kódu.', 'Yahoo (USA) — old ad SDK (Verizon Ads / Yahoo); Google marks it as deprecated, this is leftover old code.', 'Yahoo (USA) — altes Werbe-SDK (Verizon Ads / Yahoo); Google kennzeichnet es als veraltet, es ist ein Rest alten Codes.', "Yahoo (États-Unis) — ancien SDK publicitaire (Verizon Ads / Yahoo) ; Google le signale comme obsolète, c'est un reste d'ancien code.", 'Yahoo (EE. UU.) — SDK publicitario antiguo (Verizon Ads / Yahoo); Google lo marca como obsoleto, es un resto de código viejo.', 'Yahoo (USA) — vecchio SDK pubblicitario (Verizon Ads / Yahoo); Google lo indica come deprecato, è un residuo di vecchio codice.')
s('trk_adform', 'Adform (Dánsko) — zobrazuje v appke reklamy z reklamnej platformy Adform.', 'Adform (Denmark) — shows ads from the Adform ad platform in the app.', 'Adform (Dänemark) — zeigt in der App Werbung von der Werbeplattform Adform.', "Adform (Danemark) — affiche dans l'app des publicités de la plateforme publicitaire Adform.", 'Adform (Dinamarca) — muestra en la app anuncios de la plataforma publicitaria Adform.', "Adform (Danimarca) — mostra nell'app annunci della piattaforma pubblicitaria Adform.")
s('trk_nend', 'FAN Communications (Japonsko) — staré SDK japonskej reklamnej siete nend; služba bola ukončená 29. 3. 2024, ide o zvyšok starého kódu.', 'FAN Communications (Japan) — old SDK of the Japanese nend ad network; the service was shut down on 29 Mar 2024, this is leftover old code.', 'FAN Communications (Japan) — altes SDK des japanischen Werbenetzwerks nend; der Dienst wurde am 29. März 2024 eingestellt, es ist ein Rest alten Codes.', "FAN Communications (Japon) — ancien SDK du réseau publicitaire japonais nend ; le service a été arrêté le 29 mars 2024, c'est un reste d'ancien code.", 'FAN Communications (Japón) — SDK antiguo de la red publicitaria japonesa nend; el servicio se cerró el 29 mar. 2024, es un resto de código viejo.', 'FAN Communications (Giappone) — vecchio SDK della rete pubblicitaria giapponese nend; il servizio è stato chiuso il 29 mar. 2024, è un residuo di vecchio codice.')
s('trk_liftoff', 'Liftoff (USA) — zobrazuje v appke reklamy zo siete Liftoff (Liftoff Monetize, predtým Vungle).', 'Liftoff (USA) — shows ads from the Liftoff network in the app (Liftoff Monetize, formerly Vungle).', 'Liftoff (USA) — zeigt in der App Werbung aus dem Liftoff-Netzwerk (Liftoff Monetize, früher Vungle).', "Liftoff (États-Unis) — affiche dans l'app des publicités du réseau Liftoff (Liftoff Monetize, anciennement Vungle).", 'Liftoff (EE. UU.) — muestra en la app anuncios de la red Liftoff (Liftoff Monetize, antes Vungle).', "Liftoff (USA) — mostra nell'app annunci della rete Liftoff (Liftoff Monetize, in precedenza Vungle).")
s('trk_kochava', 'Kochava (USA) — zisťuje, z ktorej reklamy alebo kampane si appku nainštaloval, a meria udalosti v appke.', 'Kochava (USA) — works out which ad or campaign led to your install and measures in-app events.', 'Kochava (USA) — ermittelt, über welche Anzeige oder Kampagne du die App installiert hast, und misst Ereignisse in der App.', "Kochava (États-Unis) — identifie la publicité ou la campagne à l'origine de votre installation et mesure les événements dans l'app.", 'Kochava (EE. UU.) — averigua qué anuncio o campaña te llevó a instalar la app y mide eventos en la app.', "Kochava (USA) — individua quale annuncio o campagna ha portato alla tua installazione e misura gli eventi nell'app.")
s('trk_tenjin', 'Tenjin (USA) — zisťuje, z ktorej reklamy si appku nainštaloval, a meria výnosy z reklám a kampaní.', 'Tenjin (USA) — works out which ad led to your install and measures ad and campaign revenue.', 'Tenjin (USA) — ermittelt, über welche Anzeige du die App installiert hast, und misst Einnahmen aus Werbung und Kampagnen.', "Tenjin (États-Unis) — identifie la publicité à l'origine de votre installation et mesure les revenus publicitaires et des campagnes.", 'Tenjin (EE. UU.) — averigua qué anuncio te llevó a instalar la app y mide los ingresos de anuncios y campañas.', 'Tenjin (USA) — individua quale annuncio ha portato alla tua installazione e misura i ricavi di annunci e campagne.')
s('trk_airbridge', 'AB180 (Južná Kórea) — zisťuje, z ktorej reklamy alebo kampane si appku nainštaloval, a meria udalosti v appke.', 'AB180 (South Korea) — works out which ad or campaign led to your install and measures in-app events.', 'AB180 (Südkorea) — ermittelt, über welche Anzeige oder Kampagne du die App installiert hast, und misst Ereignisse in der App.', "AB180 (Corée du Sud) — identifie la publicité ou la campagne à l'origine de votre installation et mesure les événements dans l'app.", 'AB180 (Corea del Sur) — averigua qué anuncio o campaña te llevó a instalar la app y mide eventos en la app.', "AB180 (Corea del Sud) — individua quale annuncio o campagna ha portato alla tua installazione e misura gli eventi nell'app.")
s('trk_clevertap', 'CleverTap (USA/India) — analytika používateľov, push notifikácie a marketingové správy v appke.', 'CleverTap (USA/India) — user analytics, push notifications and in-app marketing messages.', 'CleverTap (USA/Indien) — Nutzeranalyse, Push-Benachrichtigungen und Marketingnachrichten in der App.', "CleverTap (États-Unis/Inde) — analyse des utilisateurs, notifications push et messages marketing dans l'app.", 'CleverTap (EE. UU./India) — analítica de usuarios, notificaciones push y mensajes de marketing en la app.', "CleverTap (USA/India) — analisi degli utenti, notifiche push e messaggi di marketing nell'app.")
s('trk_iterable', 'Iterable (USA) — marketingové push notifikácie, správy v appke a meranie, ktoré kampane zaberajú.', 'Iterable (USA) — marketing push notifications, in-app messages and tracking which campaigns drive engagement.', 'Iterable (USA) — Marketing-Push-Benachrichtigungen, In-App-Nachrichten und Auswertung, welche Kampagnen Interaktionen bewirken.', "Iterable (États-Unis) — notifications push marketing, messages dans l'app et mesure des campagnes qui génèrent de l'engagement.", 'Iterable (EE. UU.) — notificaciones push de marketing, mensajes en la app y seguimiento de qué campañas generan interacción.', "Iterable (USA) — notifiche push di marketing, messaggi nell'app e monitoraggio di quali campagne generano coinvolgimento.")
s('trk_airship', 'Airship (USA) — push notifikácie, správy v appke a analytika zapojenia (predtým Urban Airship).', 'Airship (USA) — push notifications, in-app messages and engagement analytics (formerly Urban Airship).', 'Airship (USA) — Push-Benachrichtigungen, In-App-Nachrichten und Interaktionsanalyse (früher Urban Airship).', "Airship (États-Unis) — notifications push, messages dans l'app et analyse de l'engagement (anciennement Urban Airship).", 'Airship (EE. UU.) — notificaciones push, mensajes en la app y analítica de interacción (antes Urban Airship).', "Airship (USA) — notifiche push, messaggi nell'app e analisi del coinvolgimento (in precedenza Urban Airship).")
s('trk_batch', 'Batch (Francúzsko) — marketingové push notifikácie a správy v appke.', 'Batch (France) — marketing push notifications and in-app messages.', 'Batch (Frankreich) — Marketing-Push-Benachrichtigungen und In-App-Nachrichten.', "Batch (France) — notifications push marketing et messages dans l'app.", 'Batch (Francia) — notificaciones push de marketing y mensajes en la app.', "Batch (Francia) — notifiche push di marketing e messaggi nell'app.")
s('trk_pushwoosh', 'Pushwoosh (USA podľa firmy; Reuters v roku 2022 uviedol sídlo v Rusku) — push notifikácie a marketingové správy.', 'Pushwoosh (USA per the company; Reuters reported in 2022 a Russian HQ) — push notifications and marketing messages.', 'Pushwoosh (USA laut Unternehmen; Reuters berichtete 2022 von einem Hauptsitz in Russland) — Push-Benachrichtigungen und Marketingnachrichten.', "Pushwoosh (États-Unis selon l'entreprise ; Reuters a fait état en 2022 d'un siège en Russie) — notifications push et messages marketing.", 'Pushwoosh (EE. UU. según la empresa; Reuters informó en 2022 de una sede en Rusia) — notificaciones push y mensajes de marketing.', "Pushwoosh (USA secondo l'azienda; nel 2022 Reuters ha riportato una sede centrale in Russia) — notifiche push e messaggi di marketing.")
s('trk_insider', 'Insider One (pôvodom z Turecka; sídlo sa nepodarilo jednoznačne overiť) — push notifikácie, správy v appke a personalizovaný marketing.', 'Insider One (founded in Turkey; HQ could not be clearly verified) — push notifications, in-app messages and personalised marketing.', 'Insider One (in der Türkei gegründet; Hauptsitz ließ sich nicht eindeutig überprüfen) — Push-Benachrichtigungen, In-App-Nachrichten und personalisiertes Marketing.', "Insider One (fondé en Turquie ; le siège n'a pas pu être vérifié avec certitude) — notifications push, messages dans l'app et marketing personnalisé.", 'Insider One (fundada en Turquía; no se pudo verificar con claridad su sede) — notificaciones push, mensajes en la app y marketing personalizado.', "Insider One (fondata in Turchia; non è stato possibile verificare con chiarezza la sede centrale) — notifiche push, messaggi nell'app e marketing personalizzato.")
s('trk_emarsys', 'SAP (Nemecko) — push notifikácie, správy v appke a odporúčania produktov (SAP Engagement Cloud, predtým Emarsys).', 'SAP (Germany) — push notifications, in-app messages and product recommendations (SAP Engagement Cloud, formerly Emarsys).', 'SAP (Deutschland) — Push-Benachrichtigungen, In-App-Nachrichten und Produktempfehlungen (SAP Engagement Cloud, früher Emarsys).', "SAP (Allemagne) — notifications push, messages dans l'app et recommandations de produits (SAP Engagement Cloud, anciennement Emarsys).", 'SAP (Alemania) — notificaciones push, mensajes en la app y recomendaciones de productos (SAP Engagement Cloud, antes Emarsys).', "SAP (Germania) — notifiche push, messaggi nell'app e raccomandazioni di prodotti (SAP Engagement Cloud, in precedenza Emarsys).")
s('trk_localytics', 'Upland Software (USA) — analytika používania appky a marketingové push a in-app správy.', 'Upland Software (USA) — app usage analytics plus marketing push and in-app messages.', 'Upland Software (USA) — Analyse der App-Nutzung sowie Marketing-Push- und In-App-Nachrichten.', "Upland Software (États-Unis) — analyse de l'utilisation de l'app ainsi que notifications push et messages marketing dans l'app.", 'Upland Software (EE. UU.) — analítica de uso de la app y mensajes de marketing push y en la app.', "Upland Software (USA) — analisi dell'uso dell'app, oltre a notifiche push e messaggi nell'app di marketing.")
s('trk_swrve', 'MessageGears (USA) — marketingové push notifikácie a správy v appke.', 'MessageGears (USA) — marketing push notifications and in-app messages.', 'MessageGears (USA) — Marketing-Push-Benachrichtigungen und In-App-Nachrichten.', "MessageGears (États-Unis) — notifications push marketing et messages dans l'app.", 'MessageGears (EE. UU.) — notificaciones push de marketing y mensajes en la app.', "MessageGears (USA) — notifiche push di marketing e messaggi nell'app.")
s('trk_netmera', 'Netmera (Turecko) — push notifikácie, správy v appke a segmentácia používateľov na marketing.', 'Netmera (Turkey) — push notifications, in-app messages and user segmentation for marketing.', 'Netmera (Türkei) — Push-Benachrichtigungen, In-App-Nachrichten und Nutzersegmentierung für Marketing.', "Netmera (Turquie) — notifications push, messages dans l'app et segmentation des utilisateurs à des fins marketing.", 'Netmera (Turquía) — notificaciones push, mensajes en la app y segmentación de usuarios para marketing.', "Netmera (Turchia) — notifiche push, messaggi nell'app e segmentazione degli utenti per il marketing.")
s('trk_dynamic_yield', 'Mastercard (USA) — personalizuje obsah a odporúčania produktov v appke a testuje varianty (A/B testy).', 'Mastercard (USA) — personalises in-app content and product recommendations and runs A/B tests.', 'Mastercard (USA) — personalisiert Inhalte und Produktempfehlungen in der App und führt A/B-Tests durch.', "Mastercard (États-Unis) — personnalise le contenu et les recommandations de produits dans l'app et effectue des tests A/B.", 'Mastercard (EE. UU.) — personaliza el contenido y las recomendaciones de productos en la app y realiza pruebas A/B.', "Mastercard (USA) — personalizza i contenuti nell'app e le raccomandazioni di prodotti ed esegue test A/B.")
s('trk_optimove', 'Optimove (Izrael; podľa firmy sídlo v Tel Avive) — sledovanie udalostí, push notifikácie a správy v appke pre CRM marketing.', 'Optimove (Israel; HQ in Tel Aviv according to the company) — event tracking, push notifications and in-app messages for CRM marketing.', 'Optimove (Israel; laut Unternehmen Hauptsitz in Tel Aviv) — Ereignis-Tracking, Push-Benachrichtigungen und In-App-Nachrichten für CRM-Marketing.', "Optimove (Israël ; siège à Tel-Aviv selon l'entreprise) — suivi des événements, notifications push et messages dans l'app pour le marketing CRM.", 'Optimove (Israel; sede en Tel Aviv según la empresa) — seguimiento de eventos, notificaciones push y mensajes en la app para marketing CRM.', "Optimove (Israele; sede centrale a Tel Aviv secondo l'azienda) — tracciamento degli eventi, notifiche push e messaggi nell'app per il marketing CRM.")
s('trk_amplitude', 'Amplitude (USA) — analytika toho, čo používatelia v appke robia (udalosti, relácie).', 'Amplitude (USA) — analytics of what users do in the app (events, sessions).', 'Amplitude (USA) — Analyse dessen, was Nutzer in der App tun (Ereignisse, Sitzungen).', "Amplitude (États-Unis) — analyse de ce que font les utilisateurs dans l'app (événements, sessions).", 'Amplitude (EE. UU.) — analítica de lo que hacen los usuarios en la app (eventos, sesiones).', "Amplitude (USA) — analisi di ciò che gli utenti fanno nell'app (eventi, sessioni).")
s('trk_flurry', 'Yahoo (USA) — staré analytické SDK; Yahoo službu Flurry ukončil 15. 3. 2024, ide o zvyšok starého kódu.', 'Yahoo (USA) — legacy analytics SDK; Yahoo shut Flurry down on 15 Mar 2024, this is leftover old code.', 'Yahoo (USA) — altes Analyse-SDK; Yahoo hat Flurry am 15. März 2024 eingestellt, es ist ein Rest alten Codes.', "Yahoo (États-Unis) — ancien SDK d'analyse ; Yahoo a arrêté Flurry le 15 mars 2024, c'est un reste d'ancien code.", 'Yahoo (EE. UU.) — SDK de analítica antiguo; Yahoo cerró Flurry el 15 mar. 2024, es un resto de código viejo.', 'Yahoo (USA) — vecchio SDK di analisi; Yahoo ha chiuso Flurry il 15 mar. 2024, è un residuo di vecchio codice.')
s('trk_huawei_analytics', 'Huawei (Čína) — analytika používania appky (udalosti, používatelia, retencia) zo služieb HMS Core.', 'Huawei (China) — app usage analytics (events, users, retention) from HMS Core services.', 'Huawei (China) — Analyse der App-Nutzung (Ereignisse, Nutzer, Nutzerbindung) aus den HMS-Core-Diensten.', "Huawei (Chine) — analyse de l'utilisation de l'app (événements, utilisateurs, rétention) issue des services HMS Core.", 'Huawei (China) — analítica de uso de la app (eventos, usuarios, retención) de los servicios HMS Core.', "Huawei (Cina) — analisi dell'uso dell'app (eventi, utenti, fidelizzazione) dai servizi HMS Core.")
s('trk_umeng', 'Alibaba (Čína) — čínska analytika používania appky (Umeng / 友盟+), balík môže zahŕňať aj push a zdieľanie.', 'Alibaba (China) — Chinese app usage analytics (Umeng / 友盟+); the package may also include push and sharing.', 'Alibaba (China) — chinesische Analyse der App-Nutzung (Umeng / 友盟+); das Paket kann auch Push und Teilen umfassen.', "Alibaba (Chine) — analyse chinoise de l'utilisation de l'app (Umeng / 友盟+) ; le paquet peut aussi inclure le push et le partage.", 'Alibaba (China) — analítica china de uso de la app (Umeng / 友盟+); el paquete también puede incluir push y funciones para compartir.', "Alibaba (Cina) — analisi cinese dell'uso delle app (Umeng / 友盟+); il pacchetto può includere anche push e condivisione.")
s('trk_tencent_stats', 'Tencent (Čína) — mobilná analytika Tencent MTA (štatistiky používania appky); či ešte funguje, sa nepodarilo overiť.', 'Tencent (China) — Tencent MTA mobile analytics (app usage statistics); whether it still operates could not be verified.', 'Tencent (China) — mobile Analyse Tencent MTA (Statistiken zur App-Nutzung); ob sie noch betrieben wird, ließ sich nicht überprüfen.', "Tencent (Chine) — analyse mobile Tencent MTA (statistiques d'utilisation de l'app) ; son fonctionnement actuel n'a pas pu être vérifié.", 'Tencent (China) — analítica móvil Tencent MTA (estadísticas de uso de la app); no se pudo verificar si sigue en funcionamiento.', "Tencent (Cina) — analisi mobile Tencent MTA (statistiche sull'uso dell'app); non è stato possibile verificare se sia ancora attivo.")
s('trk_matomo', 'open-source projekt Matomo — analytika používania appky; údaje idú na server, ktorý určí vývojár (často vlastný).', 'Matomo open-source project — app usage analytics; data goes to the server the developer chooses (often their own).', 'Open-Source-Projekt Matomo — Analyse der App-Nutzung; die Daten gehen an den Server, den der Entwickler wählt (oft seinen eigenen).', "projet open source Matomo — analyse de l'utilisation de l'app ; les données vont sur le serveur choisi par le développeur (souvent le sien).", 'proyecto de código abierto Matomo — analítica de uso de la app; los datos van al servidor que elija el desarrollador (a menudo el suyo propio).', "progetto open source Matomo — analisi dell'uso dell'app; i dati vanno al server scelto dallo sviluppatore (spesso il suo).")
s('trk_new_relic', 'New Relic (USA) — meria výkon appky, sieťové požiadavky a pády.', 'New Relic (USA) — monitors app performance, network requests and crashes.', 'New Relic (USA) — überwacht die Leistung der App, Netzwerkanfragen und Abstürze.', "New Relic (États-Unis) — surveille les performances de l'app, les requêtes réseau et les plantages.", 'New Relic (EE. UU.) — supervisa el rendimiento de la app, las solicitudes de red y los fallos.', "New Relic (USA) — monitora prestazioni dell'app, richieste di rete e crash.")
s('trk_countly', 'Countly (Veľká Británia) — analytika appky, hlásenia o pádoch a push; môže bežať aj na vlastnom serveri vývojára.', "Countly (UK) — app analytics, crash reports and push; may also run on the developer's own server.", 'Countly (Großbritannien) — App-Analyse, Absturzberichte und Push; kann auch auf dem eigenen Server des Entwicklers laufen.', "Countly (Royaume-Uni) — analyse de l'app, rapports de plantages et push ; peut aussi fonctionner sur le propre serveur du développeur.", 'Countly (Reino Unido) — analítica de la app, informes de fallos y push; también puede funcionar en el propio servidor del desarrollador.', "Countly (Regno Unito) — analisi dell'app, segnalazioni di crash e push; può funzionare anche sul server dello sviluppatore.")
s('trk_heap', 'Contentsquare (Francúzsko) — analytika správania v appke, automaticky zaznamenáva ťuknutia a zobrazené obrazovky.', 'Contentsquare (France) — in-app behaviour analytics that automatically records taps and screen views.', 'Contentsquare (Frankreich) — Verhaltensanalyse in der App, die Taps und Bildschirmaufrufe automatisch aufzeichnet.', "Contentsquare (France) — analyse du comportement dans l'app qui enregistre automatiquement les appuis et les écrans affichés.", 'Contentsquare (Francia) — analítica del comportamiento en la app que registra automáticamente los toques y las pantallas vistas.', "Contentsquare (Francia) — analisi del comportamento nell'app che registra automaticamente tocchi e visualizzazioni delle schermate.")
s('trk_mparticle', 'Rokt (USA) — zbiera udalosti z appky a posiela ich ďalším analytickým a marketingovým službám.', 'Rokt (USA) — collects app events and forwards them to other analytics and marketing services.', 'Rokt (USA) — sammelt Ereignisse aus der App und leitet sie an andere Analyse- und Marketingdienste weiter.', "Rokt (États-Unis) — collecte les événements de l'app et les transmet à d'autres services d'analyse et de marketing.", 'Rokt (EE. UU.) — recoge eventos de la app y los reenvía a otros servicios de analítica y marketing.', "Rokt (USA) — raccoglie gli eventi dell'app e li inoltra ad altri servizi di analisi e marketing.")
s('trk_snowplow', 'Snowplow (Veľká Británia) — zbiera udalosti z appky (obrazovky, relácie, životný cyklus appky) do dátového systému, ktorý určí vývojár.', 'Snowplow (UK) — collects app events (screens, sessions, app lifecycle) into a data pipeline chosen by the developer.', 'Snowplow (Großbritannien) — sammelt Ereignisse aus der App (Bildschirme, Sitzungen, App-Lebenszyklus) in einer Datenpipeline, die der Entwickler wählt.', "Snowplow (Royaume-Uni) — collecte les événements de l'app (écrans, sessions, cycle de vie de l'app) dans un pipeline de données choisi par le développeur.", 'Snowplow (Reino Unido) — recoge eventos de la app (pantallas, sesiones, ciclo de vida de la app) en un flujo de datos elegido por el desarrollador.', "Snowplow (Regno Unito) — raccoglie gli eventi dell'app (schermate, sessioni, ciclo di vita dell'app) in una pipeline di dati scelta dallo sviluppatore.")
s('trk_posthog', 'PostHog (USA) — analytika používania appky, prepínače funkcií (feature flags) a voliteľne nahrávanie relácií.', 'PostHog (USA) — app usage analytics, feature flags and optional session replay.', 'PostHog (USA) — Analyse der App-Nutzung, Feature-Flags und optional Sitzungsaufzeichnung.', "PostHog (États-Unis) — analyse de l'utilisation de l'app, feature flags et, en option, relecture de session.", 'PostHog (EE. UU.) — analítica de uso de la app, interruptores de funciones (feature flags) y, opcionalmente, grabación de sesiones.', "PostHog (USA) — analisi dell'uso dell'app, feature flag e registrazione delle sessioni opzionale.")
s('trk_optimizely', 'Optimizely (USA) — A/B testy a prepínače funkcií v appke; posiela Optimizely, ktoré varianty používateľ videl.', 'Optimizely (USA) — A/B tests and feature flags in the app; reports to Optimizely which variants the user saw.', 'Optimizely (USA) — A/B-Tests und Feature-Flags in der App; meldet Optimizely, welche Varianten der Nutzer gesehen hat.', "Optimizely (États-Unis) — tests A/B et feature flags dans l'app ; indique à Optimizely quelles variantes l'utilisateur a vues.", 'Optimizely (EE. UU.) — pruebas A/B e interruptores de funciones en la app; informa a Optimizely de qué variantes vio el usuario.', "Optimizely (USA) — test A/B e feature flag nell'app; comunica a Optimizely quali varianti ha visto l'utente.")
s('trk_apptentive', 'Alchemer (USA) — prieskumy, výzvy na hodnotenie a spätná väzba od používateľov priamo v appke.', 'Alchemer (USA) — in-app surveys, rating prompts and user feedback.', 'Alchemer (USA) — Umfragen, Bewertungsaufforderungen und Nutzerfeedback direkt in der App.', "Alchemer (États-Unis) — sondages, invitations à noter l'app et retours des utilisateurs dans l'app.", 'Alchemer (EE. UU.) — encuestas, solicitudes de valoración y opiniones de los usuarios dentro de la app.', "Alchemer (USA) — sondaggi nell'app, richieste di valutazione e feedback degli utenti.")
s('trk_smartlook', 'Cisco (USA; Smartlook pochádza z Česka) — nahráva obrazovku a ťuknutia v appke na prehrávanie relácií; Cisco ho ukončuje, podpora končí v auguste 2027.', 'Cisco (USA; Smartlook comes from Czechia) — records the app screen and taps for session replay; Cisco is retiring it, support ends August 2027.', 'Cisco (USA; Smartlook stammt aus Tschechien) — zeichnet den Bildschirm und Taps in der App auf (Sitzungsaufzeichnung); Cisco stellt es ein, der Support endet im August 2027.', "Cisco (États-Unis ; Smartlook vient de Tchéquie) — enregistre l'écran et les appuis dans l'app pour la relecture de session ; Cisco l'abandonne, le support prend fin en août 2027.", 'Cisco (EE. UU.; Smartlook procede de Chequia) — graba la pantalla de la app y los toques para reproducir las sesiones; Cisco lo está retirando, el soporte termina en agosto de 2027.', "Cisco (USA; Smartlook proviene dalla Cechia) — registra lo schermo dell'app e i tocchi per la registrazione delle sessioni; Cisco lo sta dismettendo, il supporto termina ad agosto 2027.")
s('trk_fullstory', 'Fullstory (USA) — analytika správania v appke a prehrávanie relácií zostavené zo zachytených pokynov na vykreslenie obrazovky, nie zo snímok.', 'Fullstory (USA) — in-app behaviour analytics and session replay rebuilt from captured drawing instructions, not screenshots.', 'Fullstory (USA) — Verhaltensanalyse in der App und Sitzungsaufzeichnung, rekonstruiert aus erfassten Zeichenanweisungen, nicht aus Screenshots.', "Fullstory (États-Unis) — analyse du comportement dans l'app et relecture de session reconstituée à partir des instructions de dessin capturées, et non de captures d'écran.", 'Fullstory (EE. UU.) — analítica del comportamiento en la app y grabación de sesiones reconstruida a partir de instrucciones de dibujo capturadas, no de capturas de pantalla.', "Fullstory (USA) — analisi del comportamento nell'app e registrazione delle sessioni ricostruita dalle istruzioni di disegno acquisite, non da screenshot.")
s('trk_uxcam', 'UXCam (USA) — analytika appky s nahrávaním relácií a teplotnými mapami ťuknutí.', 'UXCam (USA) — app analytics with session recording and tap heatmaps.', 'UXCam (USA) — App-Analyse mit Sitzungsaufzeichnung und Heatmaps der Taps.', "UXCam (États-Unis) — analyse de l'app avec enregistrement de session et cartes de chaleur des appuis.", 'UXCam (EE. UU.) — analítica de la app con grabación de sesiones y mapas de calor de toques.', "UXCam (USA) — analisi dell'app con registrazione delle sessioni e mappe di calore dei tocchi.")
s('trk_quantcast', 'Quantcast (USA) — staré SDK na meranie publika appky; Quantcast meranie v appkách už nepodporuje, ide o zvyšok starého kódu.', 'Quantcast (USA) — old app-audience measurement SDK; Quantcast no longer supports in-app measurement, this is leftover old code.', 'Quantcast (USA) — altes SDK zur Messung des App-Publikums; Quantcast unterstützt die Messung in Apps nicht mehr, es ist ein Rest alten Codes.', "Quantcast (États-Unis) — ancien SDK de mesure d'audience des apps ; Quantcast ne prend plus en charge la mesure dans les apps, c'est un reste d'ancien code.", 'Quantcast (EE. UU.) — SDK antiguo de medición de audiencia de apps; Quantcast ya no admite la medición en apps, es un resto de código viejo.', 'Quantcast (USA) — vecchio SDK per la misurazione del pubblico delle app; Quantcast non supporta più la misurazione nelle app, è un residuo di vecchio codice.')
s('trk_nielsen', 'Nielsen (USA) — meria sledovanie videa a obsahu v appke pre sledovanosť (ratingy) Nielsenu.', "Nielsen (USA) — measures video and content viewing in the app for Nielsen's audience ratings.", 'Nielsen (USA) — misst das Ansehen von Videos und Inhalten in der App für Nielsens Zuschauer-Ratings.', "Nielsen (États-Unis) — mesure le visionnage de vidéos et de contenus dans l'app pour les mesures d'audience de Nielsen.", 'Nielsen (EE. UU.) — mide el visionado de vídeo y contenido en la app para los índices de audiencia de Nielsen.', "Nielsen (USA) — misura la visione di video e contenuti nell'app per le rilevazioni di audience di Nielsen.")
s('trk_mapbox_telemetry', 'Mapbox (USA) — súčasť máp Mapbox; posiela polohu a údaje o používaní na zlepšovanie máp, používateľ to musí vedieť vypnúť.', 'Mapbox (USA) — part of Mapbox maps; sends location and usage data to improve the maps, users must be able to opt out.', 'Mapbox (USA) — Teil der Mapbox-Karten; sendet Standort- und Nutzungsdaten zur Verbesserung der Karten, Nutzer müssen dies abschalten können.', "Mapbox (États-Unis) — composant des cartes Mapbox ; envoie la localisation et des données d'utilisation pour améliorer les cartes, l'utilisateur doit pouvoir le désactiver.", 'Mapbox (EE. UU.) — parte de los mapas de Mapbox; envía datos de ubicación y de uso para mejorar los mapas, los usuarios deben poder desactivarlo.', 'Mapbox (USA) — parte delle mappe Mapbox; invia dati di posizione e di utilizzo per migliorare le mappe, gli utenti devono poterlo disattivare.')
s('trk_taboola', 'Taboola (USA; založená v Izraeli) — zobrazuje v appke odporúčané články a sponzorované odkazy (natívna reklama).', 'Taboola (USA; founded in Israel) — shows recommended articles and sponsored links (native ads) in the app.', 'Taboola (USA; in Israel gegründet) — zeigt in der App empfohlene Artikel und gesponserte Links (native Werbung).', "Taboola (États-Unis ; fondé en Israël) — affiche dans l'app des articles recommandés et des liens sponsorisés (publicité native).", 'Taboola (EE. UU.; fundada en Israel) — muestra en la app artículos recomendados y enlaces patrocinados (publicidad nativa).', "Taboola (USA; fondata in Israele) — mostra nell'app articoli consigliati e link sponsorizzati (annunci nativi).")
s('trk_pendo', 'Pendo (USA) — analytika používania appky, návody a ankety zobrazené v appke a, ak je zapnuté, prehrávanie relácií.', 'Pendo (USA) — app usage analytics, in-app guides and surveys and, if enabled, session replay.', 'Pendo (USA) — Analyse der App-Nutzung, Anleitungen und Umfragen in der App sowie, falls aktiviert, Sitzungsaufzeichnung.', "Pendo (États-Unis) — analyse de l'utilisation de l'app, guides et sondages dans l'app et, si activée, relecture de session.", 'Pendo (EE. UU.) — analítica de uso de la app, guías y encuestas dentro de la app y, si está activada, grabación de sesiones.', "Pendo (USA) — analisi dell'uso dell'app, guide e sondaggi nell'app e, se attivata, registrazione delle sessioni.")
s('trk_apptimize', 'Airship (USA) — A/B testy a prepínače funkcií v appke (Apptimize, ktorý Airship kúpil v roku 2019).', 'Airship (USA) — A/B tests and feature flags in the app (Apptimize, which Airship bought in 2019).', 'Airship (USA) — A/B-Tests und Feature-Flags in der App (Apptimize, das Airship 2019 gekauft hat).', "Airship (États-Unis) — tests A/B et feature flags dans l'app (Apptimize, racheté par Airship en 2019).", 'Airship (EE. UU.) — pruebas A/B e interruptores de funciones en la app (Apptimize, que Airship compró en 2019).', "Airship (USA) — test A/B e feature flag nell'app (Apptimize, acquisita da Airship nel 2019).")
s('trk_sift', 'Sift (USA) — zbiera údaje o zariadení a polohe na odhaľovanie podvodov (platby, prevzatie účtu).', 'Sift (USA) — collects device and location signals to detect fraud (payments, account takeover).', 'Sift (USA) — erfasst Geräte- und Standortsignale, um Betrug zu erkennen (Zahlungen, Kontoübernahme).', "Sift (États-Unis) — collecte des signaux sur l'appareil et la localisation pour détecter la fraude (paiements, prise de contrôle de compte).", 'Sift (EE. UU.) — recoge señales del dispositivo y de ubicación para detectar fraude (pagos, robo de cuentas).', "Sift (USA) — raccoglie segnali del dispositivo e di posizione per rilevare frodi (pagamenti, furto dell'account).")
s('trk_kount', 'Equifax (USA) — zbiera údaje o zariadení (odtlačok zariadenia) na hodnotenie rizika podvodu pri platbách a prihlásení.', 'Equifax (USA) — collects device data (device fingerprint) to assess fraud risk at payments and logins.', 'Equifax (USA) — erfasst Gerätedaten (Geräte-Fingerprint), um das Betrugsrisiko bei Zahlungen und Anmeldungen zu bewerten.', "Equifax (États-Unis) — collecte des données sur l'appareil (empreinte de l'appareil) pour évaluer le risque de fraude lors des paiements et des connexions.", 'Equifax (EE. UU.) — recoge datos del dispositivo (huella digital del dispositivo) para evaluar el riesgo de fraude en pagos e inicios de sesión.', 'Equifax (USA) — raccoglie dati del dispositivo (impronta del dispositivo) per valutare il rischio di frode nei pagamenti e negli accessi.')
s('trk_arkose_labs', 'Arkose Labs (USA) — ochrana pred botmi a podvodmi; v appke môže zobraziť overovacie úlohy.', 'Arkose Labs (USA) — anti-bot and anti-fraud protection; in apps it can show verification challenges.', 'Arkose Labs (USA) — Schutz vor Bots und Betrug; in Apps kann es Verifizierungsaufgaben anzeigen.', 'Arkose Labs (États-Unis) — protection contre les bots et la fraude ; dans les apps, peut afficher des épreuves de vérification.', 'Arkose Labs (EE. UU.) — protección contra bots y fraude; en las apps puede mostrar retos de verificación.', 'Arkose Labs (USA) — protezione anti-bot e antifrode; nelle app può mostrare sfide di verifica.')
s('trk_incognia', 'Incognia (USA) — overuje zariadenie a polohu používateľa pri registrácii, prihlásení a platbách na prevenciu podvodov.', "Incognia (USA) — checks the user's device and location at sign-up, login and payments to prevent fraud.", 'Incognia (USA) — prüft Gerät und Standort des Nutzers bei Registrierung, Anmeldung und Zahlungen, um Betrug zu verhindern.', "Incognia (États-Unis) — vérifie l'appareil et la localisation de l'utilisateur lors de l'inscription, de la connexion et des paiements pour prévenir la fraude.", 'Incognia (EE. UU.) — comprueba el dispositivo y la ubicación del usuario en el registro, el inicio de sesión y los pagos para prevenir el fraude.', "Incognia (USA) — controlla il dispositivo e la posizione dell'utente alla registrazione, all'accesso e nei pagamenti per prevenire frodi.")
s('trk_fabric_crashlytics', 'Google (USA) — staré SDK Fabric na hlásenia o pádoch; Google ho ukončil 15. 11. 2020, ide o zvyšok starého kódu.', 'Google (USA) — old Fabric crash-reporting SDK; Google shut it down on 15 Nov 2020, this is leftover old code.', 'Google (USA) — altes Fabric-SDK für Absturzberichte; Google hat es am 15. November 2020 eingestellt, es ist ein Rest alten Codes.', "Google (États-Unis) — ancien SDK Fabric de rapports de plantages ; Google l'a arrêté le 15 nov. 2020, c'est un reste d'ancien code.", 'Google (EE. UU.) — SDK antiguo de Fabric para informes de fallos; Google lo cerró el 15 nov. 2020, es un resto de código viejo.', 'Google (USA) — vecchio SDK Fabric per le segnalazioni di crash; Google lo ha chiuso il 15 nov. 2020, è un residuo di vecchio codice.')
s('trk_firebase_crash_reporting', 'Google (USA) — staré SDK na hlásenia o pádoch; Google ho ukončil v septembri 2018 (nahradil Crashlytics), ide o zvyšok starého kódu.', 'Google (USA) — old crash-reporting SDK; Google shut it down in September 2018 (replaced by Crashlytics), this is leftover old code.', 'Google (USA) — altes SDK für Absturzberichte; Google hat es im September 2018 eingestellt (ersetzt durch Crashlytics), es ist ein Rest alten Codes.', "Google (États-Unis) — ancien SDK de rapports de plantages ; Google l'a arrêté en septembre 2018 (remplacé par Crashlytics), c'est un reste d'ancien code.", 'Google (EE. UU.) — SDK antiguo de informes de fallos; Google lo cerró en septiembre de 2018 (lo sustituyó Crashlytics), es un resto de código viejo.', 'Google (USA) — vecchio SDK per le segnalazioni di crash; Google lo ha chiuso nel settembre 2018 (sostituito da Crashlytics), è un residuo di vecchio codice.')
s('trk_instabug', 'Luciq, predtým Instabug (USA; pôvodom z Egypta) — hlásenia o chybách a pádoch, meranie výkonu a spätná väzba z appky.', 'Luciq, formerly Instabug (USA; originally from Egypt) — bug and crash reports, performance monitoring and in-app feedback.', 'Luciq, früher Instabug (USA; ursprünglich aus Ägypten) — Fehler- und Absturzberichte, Leistungsüberwachung und Feedback aus der App.', "Luciq, anciennement Instabug (États-Unis ; originaire d'Égypte) — rapports de bugs et de plantages, surveillance des performances et retours depuis l'app.", 'Luciq, antes Instabug (EE. UU.; originaria de Egipto) — informes de errores y fallos, supervisión del rendimiento y opiniones desde la app.', "Luciq, in precedenza Instabug (USA; originariamente dall'Egitto) — segnalazioni di bug e crash, monitoraggio delle prestazioni e feedback nell'app.")
s('trk_embrace', 'Palo Alto Networks (USA) — hlásenia o pádoch a zamrznutiach appky, sledovanie relácií a sieťových požiadaviek.', 'Palo Alto Networks (USA) — reports app crashes and freezes (ANRs), session timelines and network requests.', 'Palo Alto Networks (USA) — meldet Abstürze und Hänger der App (ANRs), Sitzungsverläufe und Netzwerkanfragen.', "Palo Alto Networks (États-Unis) — signale les plantages et les blocages de l'app (ANR), les chronologies de session et les requêtes réseau.", 'Palo Alto Networks (EE. UU.) — informa de fallos y bloqueos de la app (ANR), cronologías de sesiones y solicitudes de red.', "Palo Alto Networks (USA) — segnala crash e blocchi dell'app (ANR), cronologie delle sessioni e richieste di rete.")
s('trk_raygun', 'Raygun (Nový Zéland) — hlásenia o pádoch a chybách appky a meranie výkonu.', 'Raygun (New Zealand) — app crash and error reports plus performance monitoring.', 'Raygun (Neuseeland) — Absturz- und Fehlerberichte der App sowie Leistungsüberwachung.', "Raygun (Nouvelle-Zélande) — rapports de plantages et d'erreurs de l'app, ainsi que surveillance des performances.", 'Raygun (Nueva Zelanda) — informes de fallos y errores de la app, además de supervisión del rendimiento.', "Raygun (Nuova Zelanda) — segnalazioni di crash ed errori dell'app, oltre al monitoraggio delle prestazioni.")
s('trk_bugfender', 'Beenario (Nemecko) — posiela vývojárovi záznamy (logy) z appky na zariadení používateľa, hlásenia o pádoch a spätnú väzbu.', "Beenario (Germany) — sends the developer app logs from the user's device, crash reports and feedback.", 'Beenario (Deutschland) — sendet dem Entwickler App-Logs vom Gerät des Nutzers, Absturzberichte und Feedback.', "Beenario (Allemagne) — envoie au développeur les journaux (logs) de l'app depuis l'appareil de l'utilisateur, les rapports de plantages et les retours.", 'Beenario (Alemania) — envía al desarrollador registros (logs) de la app desde el dispositivo del usuario, informes de fallos y opiniones.', "Beenario (Germania) — invia allo sviluppatore i log dell'app dal dispositivo dell'utente, segnalazioni di crash e feedback.")
s('trk_moloco', 'Moloco (USA) — zobrazuje v appke reklamy inzerentov Moloco, zvyčajne ako uchádzač v aukcii mediačných platforiem (AdMob, AppLovin MAX, Unity LevelPlay).', "Moloco (USA) — shows ads from Moloco's advertisers in the app, usually as a bidder inside mediation platforms (AdMob, AppLovin MAX, Unity LevelPlay).", 'Moloco (USA) — zeigt in der App Werbung von Moloco-Werbekunden, meist als Bieter innerhalb von Mediationsplattformen (AdMob, AppLovin MAX, Unity LevelPlay).', "Moloco (États-Unis) — affiche dans l'app des publicités des annonceurs de Moloco, généralement en tant qu'enchérisseur au sein de plateformes de médiation (AdMob, AppLovin MAX, Unity LevelPlay).", 'Moloco (EE. UU.) — muestra en la app anuncios de los anunciantes de Moloco, normalmente como pujador dentro de plataformas de mediación (AdMob, AppLovin MAX, Unity LevelPlay).', "Moloco (USA) — mostra nell'app annunci degli inserzionisti di Moloco, di solito come offerente all'interno di piattaforme di mediazione (AdMob, AppLovin MAX, Unity LevelPlay).")
s('trk_tappx', 'Tappx (Španielsko) — zobrazuje v appke reklamy a predáva jej reklamný priestor cez platformu Tappx.', 'Tappx (Spain) — shows ads in the app and sells its ad space through the Tappx platform.', 'Tappx (Spanien) — zeigt Werbung in der App und verkauft ihre Werbeflächen über die Tappx-Plattform.', "Tappx (Espagne) — affiche des publicités dans l'app et vend son espace publicitaire via la plateforme Tappx.", 'Tappx (España) — muestra anuncios en la app y vende su espacio publicitario a través de la plataforma Tappx.', "Tappx (Spagna) — mostra annunci nell'app e ne vende lo spazio pubblicitario tramite la piattaforma Tappx.")
s('trk_kakao_adfit', 'Kakao (Južná Kórea) — zobrazuje v appke reklamy z kórejskej reklamnej platformy AdFit.', 'Kakao (South Korea) — shows ads from the Korean AdFit ad platform in the app.', 'Kakao (Südkorea) — zeigt in der App Werbung von der koreanischen Werbeplattform AdFit.', "Kakao (Corée du Sud) — affiche dans l'app des publicités de la plateforme publicitaire coréenne AdFit.", 'Kakao (Corea del Sur) — muestra en la app anuncios de la plataforma publicitaria coreana AdFit.', "Kakao (Corea del Sud) — mostra nell'app annunci della piattaforma pubblicitaria coreana AdFit.")
s('trk_tencent_gdt', 'Tencent (Čína) — zobrazuje v appke reklamy z čínskej reklamnej siete Tencent (GDT / 优量汇).', "Tencent (China) — shows ads from Tencent's Chinese ad network (GDT / Youlianghui) in the app.", 'Tencent (China) — zeigt in der App Werbung aus dem chinesischen Werbenetzwerk von Tencent (GDT / Youlianghui).', "Tencent (Chine) — affiche dans l'app des publicités du réseau publicitaire chinois de Tencent (GDT / Youlianghui).", 'Tencent (China) — muestra en la app anuncios de la red publicitaria china de Tencent (GDT / Youlianghui).', "Tencent (Cina) — mostra nell'app annunci della rete pubblicitaria cinese di Tencent (GDT / Youlianghui).")
s('trk_hyprmx', 'Verve (Írsko; HyprMX patrí do Jun Group, ktorú Verve kúpila v roku 2024) — zobrazuje v appke video a odmeňované reklamy.', 'Verve (Ireland; HyprMX belongs to Jun Group, which Verve bought in 2024) — shows video and rewarded ads in the app.', 'Verve (Irland; HyprMX gehört zur Jun Group, die Verve 2024 gekauft hat) — zeigt in der App Videoanzeigen und Anzeigen mit Belohnung (Rewarded Ads).', "Verve (Irlande ; HyprMX appartient à Jun Group, que Verve a racheté en 2024) — affiche dans l'app des publicités vidéo et des publicités avec récompense.", 'Verve (Irlanda; HyprMX pertenece a Jun Group, que Verve compró en 2024) — muestra en la app anuncios en vídeo y con recompensa.', "Verve (Irlanda; HyprMX appartiene a Jun Group, che Verve ha acquisito nel 2024) — mostra nell'app annunci video e con ricompensa.")
s('trk_five', 'LY Corporation (Japonsko) — zobrazuje v appke reklamy z LY Ads Network (predtým LINE Ads Network; SDK pochádza z firmy FIVE).', 'LY Corporation (Japan) — shows ads from LY Ads Network (formerly LINE Ads Network; the SDK comes from FIVE) in the app.', 'LY Corporation (Japan) — zeigt in der App Werbung aus dem LY Ads Network (früher LINE Ads Network; das SDK stammt von FIVE).', "LY Corporation (Japon) — affiche dans l'app des publicités de LY Ads Network (anciennement LINE Ads Network ; le SDK provient de FIVE).", 'LY Corporation (Japón) — muestra en la app anuncios de LY Ads Network (antes LINE Ads Network; el SDK procede de FIVE).', "LY Corporation (Giappone) — mostra nell'app annunci di LY Ads Network (in precedenza LINE Ads Network; l'SDK proviene da FIVE).")
s('trk_outbrain', 'Teads, predtým Outbrain (USA) — zobrazuje v appke odporúčané články a sponzorované odkazy.', 'Teads, formerly Outbrain (USA) — shows recommended articles and sponsored links in the app.', 'Teads, früher Outbrain (USA) — zeigt in der App empfohlene Artikel und gesponserte Links.', "Teads, anciennement Outbrain (États-Unis) — affiche dans l'app des articles recommandés et des liens sponsorisés.", 'Teads, antes Outbrain (EE. UU.) — muestra en la app artículos recomendados y enlaces patrocinados.', "Teads, in precedenza Outbrain (USA) — mostra nell'app articoli consigliati e link sponsorizzati.")
s('trk_verve', 'Verve (Írsko) — zobrazuje reklamy z reklamného trhu Verve v appke.', "Verve (Ireland) — shows ads from Verve's ad marketplace in the app.", 'Verve (Irland) — zeigt in der App Werbung aus dem Werbemarktplatz von Verve.', "Verve (Irlande) — affiche dans l'app des publicités de la place de marché publicitaire de Verve.", 'Verve (Irlanda) — muestra en la app anuncios del mercado publicitario de Verve.', "Verve (Irlanda) — mostra nell'app annunci dal marketplace pubblicitario di Verve.")
s('trk_kidoz', 'Kidoz (Kanada) — zobrazuje reklamy v mobilných appkách a hrách určených najmä pre deti a rodiny; firma uvádza, že jej reklamy dodržiavajú pravidlá ochrany súkromia detí (COPPA).', "Kidoz (Canada) — shows ads in mobile apps and games aimed mainly at children and families; the company says its ads comply with children's privacy rules (COPPA).", 'Kidoz (Kanada) — zeigt Werbung in mobilen Apps und Spielen, die sich vor allem an Kinder und Familien richten; das Unternehmen gibt an, dass seine Werbung die Datenschutzregeln für Kinder (COPPA) einhält.', "Kidoz (Canada) — affiche des publicités dans des apps et jeux mobiles destinés principalement aux enfants et aux familles ; l'entreprise affirme que ses publicités respectent les règles de protection de la vie privée des enfants (COPPA).", 'Kidoz (Canadá) — muestra anuncios en apps y juegos móviles dirigidos principalmente a niños y familias; la empresa afirma que sus anuncios cumplen las normas de privacidad infantil (COPPA).', "Kidoz (Canada) — mostra annunci in app e giochi mobili rivolti principalmente a bambini e famiglie; l'azienda afferma che i suoi annunci rispettano le norme sulla privacy dei minori (COPPA).")
s('trk_superawesome', 'SuperAwesome (Veľká Británia) — zobrazuje reklamy v appkách a hrách pre deti, s dôrazom na detské pravidlá súkromia.', "SuperAwesome (UK) — shows ads in apps and games for children, designed around children's privacy rules.", 'SuperAwesome (Großbritannien) — zeigt Werbung in Apps und Spielen für Kinder, ausgerichtet auf die Datenschutzregeln für Kinder.', 'SuperAwesome (Royaume-Uni) — affiche des publicités dans des apps et jeux pour enfants, conçues autour des règles de protection de la vie privée des enfants.', 'SuperAwesome (Reino Unido) — muestra anuncios en apps y juegos para niños, diseñados en torno a las normas de privacidad infantil.', 'SuperAwesome (Regno Unito) — mostra annunci in app e giochi per bambini, progettati attorno alle norme sulla privacy dei minori.')
s('trk_yieldmo', 'Yieldmo (USA) — zobrazuje v appke reklamy vo vlastných mobilných formátoch.', 'Yieldmo (USA) — shows ads in its own mobile ad formats in the app.', 'Yieldmo (USA) — zeigt in der App Werbung in eigenen mobilen Anzeigenformaten.', "Yieldmo (États-Unis) — affiche dans l'app des publicités dans ses propres formats publicitaires mobiles.", 'Yieldmo (EE. UU.) — muestra en la app anuncios en sus propios formatos publicitarios móviles.', "Yieldmo (USA) — mostra nell'app annunci nei propri formati pubblicitari mobili.")
s('trk_klaviyo', 'Klaviyo (USA) — marketingové push notifikácie, formuláre v appke a sledovanie udalostí.', 'Klaviyo (USA) — marketing push notifications, in-app forms and event tracking.', 'Klaviyo (USA) — Marketing-Push-Benachrichtigungen, Formulare in der App und Ereignis-Tracking.', "Klaviyo (États-Unis) — notifications push marketing, formulaires dans l'app et suivi des événements.", 'Klaviyo (EE. UU.) — notificaciones push de marketing, formularios en la app y seguimiento de eventos.', "Klaviyo (USA) — notifiche push di marketing, moduli nell'app e tracciamento degli eventi.")
s('trk_vwo', 'Wingify (India; v roku 2026 sa spojil s francúzskym AB Tasty) — A/B testy, personalizácia a postupné zapínanie funkcií v appke (pôvodne značka VWO); staršie SDK VWO na testovanie mobilných appiek je pre nových používateľov ukončené.', "Wingify (India; combined with France's AB Tasty in 2026) — A/B tests, personalisation and gradual feature rollouts in the app (formerly the VWO brand); the older VWO mobile app-testing SDK is deprecated for new users.", 'Wingify (Indien; hat sich 2026 mit dem französischen AB Tasty zusammengeschlossen) — A/B-Tests, Personalisierung und schrittweise Einführung von Funktionen in der App (früher die Marke VWO); das ältere VWO-SDK zum Testen mobiler Apps ist für neue Nutzer eingestellt.', "Wingify (Inde ; s'est associé au français AB Tasty en 2026) — tests A/B, personnalisation et déploiement progressif de fonctionnalités dans l'app (anciennement la marque VWO) ; l'ancien SDK VWO de test d'apps mobiles est obsolète pour les nouveaux utilisateurs.", 'Wingify (India; se unió en 2026 con la francesa AB Tasty) — pruebas A/B, personalización y activación gradual de funciones en la app (antes la marca VWO); el SDK antiguo de VWO para pruebas en apps móviles está obsoleto para nuevos usuarios.', "Wingify (India; unita alla francese AB Tasty nel 2026) — test A/B, personalizzazione e rilascio graduale delle funzioni nell'app (in precedenza marchio VWO); il vecchio SDK VWO per i test delle app mobili è deprecato per i nuovi utenti.")
s('trk_blueshift', 'BlueConic (USA; v roku 2026 kúpil Blueshift) — sledovanie udalostí v appke, push notifikácie a správy v appke pre personalizovaný marketing.', 'BlueConic (USA; acquired Blueshift in 2026) — in-app event tracking, push notifications and in-app messages for personalised marketing.', 'BlueConic (USA; hat 2026 Blueshift übernommen) — Ereignis-Tracking in der App, Push-Benachrichtigungen und In-App-Nachrichten für personalisiertes Marketing.', "BlueConic (États-Unis ; a racheté Blueshift en 2026) — suivi des événements dans l'app, notifications push et messages dans l'app pour le marketing personnalisé.", 'BlueConic (EE. UU.; adquirió Blueshift en 2026) — seguimiento de eventos en la app, notificaciones push y mensajes en la app para marketing personalizado.', "BlueConic (USA; ha acquisito Blueshift nel 2026) — tracciamento degli eventi nell'app, notifiche push e messaggi nell'app per il marketing personalizzato.")
s('trk_taplytics', 'Dynatrace (USA; v roku 2026 kúpil DevCycle, predtým Taplytics) — staršie SDK na A/B testy a prepínače funkcií; Taplytics sa premenoval na DevCycle.', 'Dynatrace (USA; bought DevCycle, formerly Taplytics, in 2026) — older SDK for A/B tests and feature flags; Taplytics has been renamed DevCycle.', 'Dynatrace (USA; hat 2026 DevCycle, früher Taplytics, gekauft) — älteres SDK für A/B-Tests und Feature-Flags; Taplytics wurde in DevCycle umbenannt.', 'Dynatrace (États-Unis ; a racheté DevCycle, anciennement Taplytics, en 2026) — ancien SDK de tests A/B et de feature flags ; Taplytics a été renommé DevCycle.', 'Dynatrace (EE. UU.; compró DevCycle, antes Taplytics, en 2026) — SDK antiguo para pruebas A/B e interruptores de funciones; Taplytics pasó a llamarse DevCycle.', 'Dynatrace (USA; ha acquisito DevCycle, in precedenza Taplytics, nel 2026) — vecchio SDK per test A/B e feature flag; Taplytics è stata rinominata DevCycle.')
s('trk_tealium', 'Tealium (USA) — zbiera udalosti z appky a posiela ich analytickým a marketingovým službám, ktoré si vývojár nastaví.', 'Tealium (USA) — collects app events and forwards them to the analytics and marketing services the developer configures.', 'Tealium (USA) — sammelt Ereignisse aus der App und leitet sie an die Analyse- und Marketingdienste weiter, die der Entwickler einstellt.', "Tealium (États-Unis) — collecte les événements de l'app et les transmet aux services d'analyse et de marketing configurés par le développeur.", 'Tealium (EE. UU.) — recoge eventos de la app y los reenvía a los servicios de analítica y marketing que configure el desarrollador.', "Tealium (USA) — raccoglie gli eventi dell'app e li inoltra ai servizi di analisi e marketing configurati dallo sviluppatore.")
s('trk_rudderstack', 'RudderStack (USA) — zbiera udalosti z appky a posiela ich do dátových skladov a ďalších nástrojov.', 'RudderStack (USA) — collects app events and forwards them to data warehouses and other tools.', 'RudderStack (USA) — sammelt Ereignisse aus der App und leitet sie an Data Warehouses und andere Tools weiter.', "RudderStack (États-Unis) — collecte les événements de l'app et les transmet à des entrepôts de données et à d'autres outils.", 'RudderStack (EE. UU.) — recoge eventos de la app y los reenvía a almacenes de datos y otras herramientas.', "RudderStack (USA) — raccoglie gli eventi dell'app e li inoltra a data warehouse e altri strumenti.")
s('trk_treasure_data', 'Treasure AI, predtým Treasure Data (USA) — posiela udalosti z appky do zákazníckej dátovej platformy firmy.', "Treasure AI, formerly Treasure Data (USA) — sends app events to the company's customer data platform.", 'Treasure AI, früher Treasure Data (USA) — sendet Ereignisse aus der App an die Kundendatenplattform des Unternehmens.', "Treasure AI, anciennement Treasure Data (États-Unis) — envoie les événements de l'app vers la plateforme de données clients de l'entreprise.", 'Treasure AI, antes Treasure Data (EE. UU.) — envía eventos de la app a la plataforma de datos de clientes de la empresa.', "Treasure AI, in precedenza Treasure Data (USA) — invia gli eventi dell'app alla piattaforma di dati dei clienti dell'azienda.")
s('trk_instana', 'IBM (USA) — meria výkon appky, sieťové požiadavky a, ak je to zapnuté, pády; sleduje relácie a zobrazené obrazovky pod náhodným identifikátorom používateľa, ku ktorému môže appka pridať ID, meno alebo e-mail používateľa (IBM Instana).', 'IBM (USA) — monitors app performance, network requests and, if enabled, crashes; tracks sessions and screens viewed under a random user identifier, to which the app can add a user ID, name or email (IBM Instana).', 'IBM (USA) — überwacht die Leistung der App, Netzwerkanfragen und, falls aktiviert, Abstürze; verfolgt Sitzungen und aufgerufene Bildschirme unter einer zufälligen Nutzerkennung, der die App eine Nutzer-ID, einen Namen oder eine E-Mail-Adresse des Nutzers hinzufügen kann (IBM Instana).', "IBM (États-Unis) — surveille les performances de l'app, les requêtes réseau et, si activés, les plantages ; suit les sessions et les écrans consultés sous un identifiant utilisateur aléatoire, auquel l'app peut ajouter l'ID, le nom ou l'e-mail de l'utilisateur (IBM Instana).", 'IBM (EE. UU.) — supervisa el rendimiento de la app, las solicitudes de red y, si está activado, los fallos; registra las sesiones y las pantallas vistas con un identificador de usuario aleatorio, al que la app puede añadir un ID, nombre o correo electrónico del usuario (IBM Instana).', "IBM (USA) — monitora prestazioni dell'app, richieste di rete e, se attivato, i crash; traccia le sessioni e le schermate visualizzate con un identificatore utente casuale, a cui l'app può aggiungere un ID utente, un nome o un'email (IBM Instana).")
s('trk_appdynamics', 'Cisco (USA) — meria výkon appky, chyby a pády (dnes Splunk AppDynamics).', 'Cisco (USA) — monitors app performance, errors and crashes (now Splunk AppDynamics).', 'Cisco (USA) — überwacht die Leistung der App, Fehler und Abstürze (heute Splunk AppDynamics).', "Cisco (États-Unis) — surveille les performances de l'app, les erreurs et les plantages (aujourd'hui Splunk AppDynamics).", 'Cisco (EE. UU.) — supervisa el rendimiento de la app, los errores y los fallos (hoy Splunk AppDynamics).', "Cisco (USA) — monitora prestazioni, errori e crash dell'app (ora Splunk AppDynamics).")
s('trk_elastic_apm', 'Elastic (Holandsko) — meria výkon appky, sieťové požiadavky a pády; údaje idú do Elastic nasadenia vývojára.', "Elastic (Netherlands) — monitors app performance, network requests and crashes; data goes to the developer's Elastic deployment.", 'Elastic (Niederlande) — überwacht die Leistung der App, Netzwerkanfragen und Abstürze; die Daten gehen an die Elastic-Instanz des Entwicklers.', "Elastic (Pays-Bas) — surveille les performances de l'app, les requêtes réseau et les plantages ; les données vont vers le déploiement Elastic du développeur.", 'Elastic (Países Bajos) — supervisa el rendimiento de la app, las solicitudes de red y los fallos; los datos van al despliegue de Elastic del desarrollador.', "Elastic (Paesi Bassi) — monitora prestazioni dell'app, richieste di rete e crash; i dati vanno al deployment Elastic dello sviluppatore.")
s('trk_gameanalytics', 'Mobvista (Singapur; vznikol v Číne) — analytika hier: hráči, relácie, postup v hre a príjmy.', 'Mobvista (Singapore; founded in China) — game analytics: players, sessions, progression and revenue.', 'Mobvista (Singapur; in China gegründet) — Spielanalyse: Spieler, Sitzungen, Spielfortschritt und Einnahmen.', 'Mobvista (Singapour ; fondé en Chine) — analyse de jeux : joueurs, sessions, progression et revenus.', 'Mobvista (Singapur; fundada en China) — analítica de juegos: jugadores, sesiones, progreso e ingresos.', 'Mobvista (Singapore; fondata in Cina) — analisi per giochi: giocatori, sessioni, progressi e ricavi.')
s('trk_crittercism', 'Omnissa (USA) — SDK na hlásenia o pádoch a výkone siete, pôvodne Crittercism / Apteligent; VMware ho kúpil v roku 2017, od roku 2024 patrí firme Omnissa.', 'Omnissa (USA) — crash and network-performance reporting SDK, originally Crittercism / Apteligent; VMware bought it in 2017 and since 2024 it belongs to Omnissa.', 'Omnissa (USA) — SDK für Absturzberichte und Netzwerkleistung, ursprünglich Crittercism / Apteligent; VMware hat es 2017 gekauft, seit 2024 gehört es Omnissa.', "Omnissa (États-Unis) — SDK de rapports de plantages et de performances réseau, à l'origine Crittercism / Apteligent ; VMware l'a racheté en 2017 et il appartient à Omnissa depuis 2024.", 'Omnissa (EE. UU.) — SDK de informes de fallos y de rendimiento de red, originalmente Crittercism / Apteligent; VMware lo compró en 2017 y desde 2024 pertenece a Omnissa.', 'Omnissa (USA) — SDK per segnalazioni di crash e prestazioni di rete, originariamente Crittercism / Apteligent; VMware lo ha acquisito nel 2017 e dal 2024 appartiene a Omnissa.')
s('trk_glassbox', 'Glassbox (od roku 2024 ho vlastní Alicorn Venture Partners; vznikol v Izraeli, sídlo sa nepodarilo overiť) — nahráva a prehráva relácie používateľov v appke na analýzu správania.', 'Glassbox (owned by Alicorn Venture Partners since 2024; founded in Israel, HQ could not be verified) — records and replays user sessions in the app to analyse behaviour.', 'Glassbox (seit 2024 im Besitz von Alicorn Venture Partners; in Israel gegründet, Hauptsitz ließ sich nicht überprüfen) — zeichnet Nutzersitzungen in der App auf und spielt sie ab, um das Verhalten zu analysieren.', "Glassbox (détenu par Alicorn Venture Partners depuis 2024 ; fondé en Israël, le siège n'a pas pu être vérifié) — enregistre et rejoue les sessions des utilisateurs dans l'app pour analyser leur comportement.", 'Glassbox (propiedad de Alicorn Venture Partners desde 2024; fundada en Israel, no se pudo verificar su sede) — graba y reproduce las sesiones de usuario en la app para analizar el comportamiento.', "Glassbox (di proprietà di Alicorn Venture Partners dal 2024; fondata in Israele, non è stato possibile verificare la sede centrale) — registra e riproduce le sessioni degli utenti nell'app per analizzarne il comportamento.")
s('trk_logrocket', 'LogRocket (USA) — nahráva relácie v appke na prehrávanie, spolu so sieťovými požiadavkami, logmi a chybami.', 'LogRocket (USA) — records in-app sessions for replay, along with network requests, logs and errors.', 'LogRocket (USA) — zeichnet Sitzungen in der App zur Wiedergabe auf, zusammen mit Netzwerkanfragen, Logs und Fehlern.', "LogRocket (États-Unis) — enregistre les sessions dans l'app pour la relecture, avec les requêtes réseau, les journaux et les erreurs.", 'LogRocket (EE. UU.) — graba las sesiones en la app para reproducirlas, junto con las solicitudes de red, los registros y los errores.', "LogRocket (USA) — registra le sessioni nell'app per riprodurle, insieme a richieste di rete, log ed errori.")
s('trk_threatmetrix', 'LexisNexis Risk Solutions (USA; súčasť RELX, Veľká Británia) — zbiera údaje o zariadení na hodnotenie rizika podvodu.', 'LexisNexis Risk Solutions (USA; part of RELX, UK) — collects device data to assess fraud risk.', 'LexisNexis Risk Solutions (USA; Teil von RELX, Großbritannien) — erfasst Gerätedaten, um das Betrugsrisiko zu bewerten.', "LexisNexis Risk Solutions (États-Unis ; filiale de RELX, Royaume-Uni) — collecte des données sur l'appareil pour évaluer le risque de fraude.", 'LexisNexis Risk Solutions (EE. UU.; parte de RELX, Reino Unido) — recoge datos del dispositivo para evaluar el riesgo de fraude.', 'LexisNexis Risk Solutions (USA; parte di RELX, Regno Unito) — raccoglie dati del dispositivo per valutare il rischio di frode.')
s('trk_human_security', 'HUMAN Security (USA) — overuje, že prevádzka z appky pochádza od ľudí, a pomáha blokovať boty a automatizované útoky.', "HUMAN Security (USA) — checks that the app's traffic comes from real people and helps block bots and automated attacks.", 'HUMAN Security (USA) — prüft, ob der Datenverkehr der App von echten Menschen stammt, und hilft, Bots und automatisierte Angriffe zu blockieren.', "HUMAN Security (États-Unis) — vérifie que le trafic de l'app provient de vraies personnes et aide à bloquer les bots et les attaques automatisées.", 'HUMAN Security (EE. UU.) — comprueba que el tráfico de la app procede de personas reales y ayuda a bloquear bots y ataques automatizados.', "HUMAN Security (USA) — verifica che il traffico dell'app provenga da persone reali e aiuta a bloccare bot e attacchi automatizzati.")
s('trk_rollbar', 'Rollbar (USA) — posiela vývojárovi hlásenia o chybách, pádoch a zamrznutiach (ANR) appky.', 'Rollbar (USA) — sends the developer reports about app errors, crashes and freezes (ANRs).', 'Rollbar (USA) — sendet dem Entwickler Berichte über Fehler, Abstürze und Hänger (ANRs) der App.', "Rollbar (États-Unis) — envoie au développeur des rapports sur les erreurs, les plantages et les blocages (ANR) de l'app.", 'Rollbar (EE. UU.) — envía al desarrollador informes sobre errores, fallos y bloqueos (ANR) de la app.', "Rollbar (USA) — invia allo sviluppatore segnalazioni su errori, crash e blocchi dell'app (ANR).")
s('trk_backtrace', 'Sauce Labs (USA) — posiela vývojárovi hlásenia o pádoch a chybách, často v hrách.', 'Sauce Labs (USA) — sends the developer crash and error reports, often used in games.', 'Sauce Labs (USA) — sendet dem Entwickler Absturz- und Fehlerberichte, oft in Spielen eingesetzt.', "Sauce Labs (États-Unis) — envoie au développeur des rapports de plantages et d'erreurs, souvent utilisé dans les jeux.", 'Sauce Labs (EE. UU.) — envía al desarrollador informes de fallos y errores; se usa a menudo en juegos.', 'Sauce Labs (USA) — invia allo sviluppatore segnalazioni di crash ed errori, spesso usato nei giochi.')
s('trk_appstack', "Appstack (USA) — zisťuje, z ktorej reklamy prišla inštalácia, a meria príjmy z appky.", "Appstack (USA) — attributes installs to ads and measures app revenue.", "Appstack (USA) — ordnet Installationen der Werbung zu und misst die Einnahmen der App.", "Appstack (États-Unis) — attribue les installations aux publicités et mesure les revenus de l'app.", "Appstack (EE. UU.) — atribuye las instalaciones a anuncios y mide los ingresos de la app.", "Appstack (USA) — attribuisce le installazioni agli annunci e misura i ricavi dell'app.")
# v2.11
s('trk_pubmatic', "PubMatic (USA) — predáva reklamný priestor v appke v aukcii v reálnom čase viacerým inzerentom naraz.", "PubMatic (USA) — sells the app's ad space in real-time auctions to many advertisers at once.", "PubMatic (USA) — verkauft die Werbeflächen der App in Echtzeit-Auktionen an viele Werbekunden gleichzeitig.", "PubMatic (États-Unis) — vend les espaces publicitaires de l'app aux enchères en temps réel à de nombreux annonceurs à la fois.", "PubMatic (EE. UU.) — vende el espacio publicitario de la app en subastas en tiempo real a muchos anunciantes a la vez.", "PubMatic (USA) — vende gli spazi pubblicitari dell'app in aste in tempo reale a molti inserzionisti contemporaneamente.")
s('trk_mobilefuse', "MobileFuse (USA) — reklamná platforma, ktorá zobrazuje reklamy v appkách.", "MobileFuse (USA) — ad platform that shows ads in apps.", "MobileFuse (USA) — Werbeplattform, die Anzeigen in Apps einblendet.", "MobileFuse (États-Unis) — plateforme publicitaire qui affiche des pubs dans les apps.", "MobileFuse (EE. UU.) — plataforma publicitaria que muestra anuncios en las apps.", "MobileFuse (USA) — piattaforma pubblicitaria che mostra annunci nelle app.")
s('trk_linkrunner', "Linkrunner (India) — zisťuje, z ktorej reklamy prišla inštalácia, a meria výsledky kampaní.", "Linkrunner (India) — attributes installs to ads and measures campaign results.", "Linkrunner (Indien) — ordnet Installationen der Werbung zu und misst Kampagnenergebnisse.", "Linkrunner (Inde) — attribue les installations aux publicités et mesure les résultats des campagnes.", "Linkrunner (India) — atribuye las instalaciones a anuncios y mide los resultados de las campañas.", "Linkrunner (India) — attribuisce le installazioni agli annunci e misura i risultati delle campagne.")

# ── v2.1: zdieľanie nálezu jednej appky (Zdenko, 5. 11. 2026) ──
s("share_btn", "Zdieľať nález", "Share finding", "Befund teilen", "Partager le résultat", "Compartir resultado", "Condividi il risultato")
s("share_head", "plainkit. audit — nález o appke", "plainkit. audit — finding for an app", "plainkit. audit — Befund zu einer App", "plainkit. audit — résultat pour une app", "plainkit. audit — resultado de una app", "plainkit. audit — risultato per un'app")
s("share_version", "verzia %1$s", "version %1$s", "Version %1$s", "version %1$s", "versión %1$s", "versione %1$s")
s("share_level", "Úroveň: %1$s", "Level: %1$s", "Stufe: %1$s", "Niveau : %1$s", "Nivel: %1$s", "Livello: %1$s")
s("share_findings", "NÁLEZY", "FINDINGS", "BEFUNDE", "RÉSULTATS", "RESULTADOS", "RISULTATI")
s("share_perms", "UDELENÉ POVOLENIA", "GRANTED PERMISSIONS", "ERTEILTE BERECHTIGUNGEN", "AUTORISATIONS ACCORDÉES", "PERMISOS CONCEDIDOS", "AUTORIZZAZIONI CONCESSE")
s("share_perms_none", "žiadne", "none", "keine", "aucune", "ninguno", "nessuna")
s("share_shared", "Zdieľa povolenia a dáta s inou appkou.", "Shares permissions and data with another app.", "Teilt Berechtigungen und Daten mit einer anderen App.", "Partage autorisations et données avec une autre app.", "Comparte permisos y datos con otra app.", "Condivide autorizzazioni e dati con un'altra app.")
s("share_note", "Knižnica nájdená v kóde ešte neznamená, že appka údaje naozaj odosiela — audit číta kód v telefóne, nesleduje sieť.", "A library found in the code does not by itself mean the app actually sends data — audit reads the code on the phone, it does not watch network traffic.", "Eine im Code gefundene Bibliothek bedeutet nicht automatisch, dass die App tatsächlich Daten sendet — audit liest den Code auf dem Telefon, es überwacht nicht den Netzwerkverkehr.", "Une bibliothèque trouvée dans le code ne signifie pas à elle seule que l'app envoie réellement des données — audit lit le code sur le téléphone, il ne surveille pas le trafic réseau.", "Que haya una biblioteca en el código no significa por sí solo que la app envíe datos — audit lee el código en el teléfono, no vigila el tráfico de red.", "Una libreria trovata nel codice non significa di per sé che l'app invii davvero dati — audit legge il codice sul telefono, non controlla il traffico di rete.")
s("share_source", "Zistené appkou plainkit. audit — plainkit.app/audit", "Found with plainkit. audit — plainkit.app/audit", "Ermittelt mit plainkit. audit — plainkit.app/audit", "Trouvé avec plainkit. audit — plainkit.app/audit", "Detectado con plainkit. audit — plainkit.app/audit", "Rilevato con plainkit. audit — plainkit.app/audit")

# ── v1.7: plurály ──
# Android `plurals`: každý jazyk má vlastné tvary. Kľúče: one, few, many, other.
PL = {}
def pl(key, **langs):
    PL[key] = langs
pl("summary_perms",
   sk={"one": "%1$d povolenie", "few": "%1$d povolenia", "many": "%1$d povolenia", "other": "%1$d povolení"},
   en={"one": "%1$d permission", "other": "%1$d permissions"},
   de={"one": "%1$d Berechtigung", "other": "%1$d Berechtigungen"},
   fr={"one": "%1$d autorisation", "many": "%1$d autorisations", "other": "%1$d autorisations"},
   es={"one": "%1$d permiso", "many": "%1$d permisos", "other": "%1$d permisos"},
   it={"one": "%1$d autorizzazione", "many": "%1$d autorizzazioni", "other": "%1$d autorizzazioni"})
pl("summary_trackers",
   sk={"one": "%1$d tracker", "few": "%1$d trackery", "many": "%1$d trackera", "other": "%1$d trackerov"},
   en={"one": "%1$d tracker", "other": "%1$d trackers"},
   de={"one": "%1$d Tracker", "other": "%1$d Tracker"},
   fr={"one": "%1$d traceur", "many": "%1$d traceurs", "other": "%1$d traceurs"},
   es={"one": "%1$d rastreador", "many": "%1$d rastreadores", "other": "%1$d rastreadores"},
   it={"one": "%1$d tracker", "many": "%1$d tracker", "other": "%1$d tracker"})
pl("tech_perms",
   sk={"one": "+ %1$d technické povolenie", "few": "+ %1$d technické povolenia", "many": "+ %1$d technického povolenia", "other": "+ %1$d technických povolení"},
   en={"one": "+ %1$d technical permission", "other": "+ %1$d technical permissions"},
   de={"one": "+ %1$d technische Berechtigung", "other": "+ %1$d technische Berechtigungen"},
   fr={"one": "+ %1$d autorisation technique", "many": "+ %1$d autorisations techniques", "other": "+ %1$d autorisations techniques"},
   es={"one": "+ %1$d permiso técnico", "many": "+ %1$d permisos técnicos", "other": "+ %1$d permisos técnicos"},
   it={"one": "+ %1$d autorizzazione tecnica", "many": "+ %1$d autorizzazioni tecniche", "other": "+ %1$d autorizzazioni tecniche"})
pl("shared_more",
   sk={"one": "a ďalšia %1$d", "few": "a ďalšie %1$d", "many": "a ďalších %1$d", "other": "a ďalších %1$d"},
   en={"one": "and %1$d more", "other": "and %1$d more"},
   de={"one": "und %1$d weitere", "other": "und %1$d weitere"},
   fr={"one": "et %1$d autre", "many": "et %1$d autres", "other": "et %1$d autres"},
   es={"one": "y %1$d más", "many": "y %1$d más", "other": "y %1$d más"},
   it={"one": "e %1$d altra", "many": "e altre %1$d", "other": "e altre %1$d"})
pl("filter_unscanned",
   sk={"one": "%1$d appka ešte nie je oskenovaná — výsledok je neúplný", "few": "%1$d appky ešte nie sú oskenované — výsledok je neúplný", "many": "%1$d appiek ešte nie je oskenovaných — výsledok je neúplný", "other": "%1$d appiek ešte nie je oskenovaných — výsledok je neúplný"},
   en={"one": "%1$d app not scanned yet — the result is incomplete", "other": "%1$d apps not scanned yet — the result is incomplete"},
   de={"one": "%1$d App noch nicht gescannt — das Ergebnis ist unvollständig", "other": "%1$d Apps noch nicht gescannt — das Ergebnis ist unvollständig"},
   fr={"one": "%1$d app pas encore analysée — résultat incomplet", "many": "%1$d apps pas encore analysées — résultat incomplet", "other": "%1$d apps pas encore analysées — résultat incomplet"},
   es={"one": "%1$d app aún sin analizar: el resultado está incompleto", "many": "%1$d apps aún sin analizar: el resultado está incompleto", "other": "%1$d apps aún sin analizar: el resultado está incompleto"},
   it={"one": "%1$d app non ancora analizzata — risultato incompleto", "many": "%1$d app non ancora analizzate — risultato incompleto", "other": "%1$d app non ancora analizzate — risultato incompleto"})

# ── v2.2: zjednodušená čínština (zh-CN) — preklady v tools/strings_zh.py ──
# Každý kľúč musí mať aj čínsky text (inak build textov zlyhá — nový text bez prekladu neprejde).
s("zh_note",
  "Preklad do čínštiny neskontroloval rodený hovoriaci.",
  "The Chinese translation has not been reviewed by a native speaker.",
  "Die chinesische Übersetzung wurde nicht von Muttersprachlern geprüft.",
  "La traduction chinoise n'a pas été relue par un locuteur natif.",
  "La traducción al chino no ha sido revisada por un hablante nativo.",
  "La traduzione cinese non è stata rivista da un madrelingua.")

# ── v2.3: reklamná knižnica v kóde bez stopy v manifeste ──
s("ads_unwired",
  "Reklamné knižnice (%1$s) sú v kóde, ale v manifeste chýbajú ich bežné súčasti — je možné, že sa nepoužívajú.",
  "Ad libraries (%1$s) are in the code, but their usual components are missing from the manifest — they may not be in use.",
  "Werbebibliotheken (%1$s) sind im Code, aber ihre üblichen Komponenten fehlen im Manifest — möglicherweise werden sie nicht verwendet.",
  "Des bibliothèques publicitaires (%1$s) sont dans le code, mais leurs composants habituels manquent dans le manifeste — elles ne sont peut-être pas utilisées.",
  "Hay bibliotecas de anuncios (%1$s) en el código, pero faltan sus componentes habituales en el manifiesto; puede que no se usen.",
  "Le librerie pubblicitarie (%1$s) sono nel codice, ma nel manifest mancano i loro componenti abituali — forse non vengono usate.")

s("lib_unwired", "v manifeste bez stopy — možno sa nepoužíva", "no trace in the manifest — may not be in use", "keine Spur im Manifest — wird evtl. nicht verwendet", "aucune trace dans le manifeste — peut-être inutilisée", "sin rastro en el manifiesto; puede que no se use", "nessuna traccia nel manifest — forse non usata")

# ── v2.3: sviatočný pozdrav ──
s("holiday_xmas", "Veselé Vianoce", "Merry Christmas", "Frohe Weihnachten", "Joyeux Noël", "Feliz Navidad", "Buon Natale")
s("holiday_newyear", "Šťastný nový rok", "Happy New Year", "Frohes neues Jahr", "Bonne année", "Feliz Año Nuevo", "Felice anno nuovo")

# ── v2.3: Môže ma niekto sledovať? (Kontrola telefónu) ──
s("spy_title", "Môže ma niekto sledovať?", "Could someone be spying on me?", "Kann mich jemand überwachen?", "Quelqu'un peut-il m'espionner ?", "¿Alguien podría espiarme?", "Qualcuno potrebbe spiarmi?")
s("spy_note",
  "Tieto appky majú právomoci, ktoré sa dajú zneužiť na sledovanie. Väčšina z nich má legitímny dôvod — hodinky, správca hesiel, automatizácia, klávesnica. Ak niektorú nepoznáš alebo si ju sám neinštaloval, neodinštalovávaj ju hneď — ak ťa niekto sleduje, môže si to všimnúť. Najprv sa poraď s niekým, komu dôveruješ. Audit nevie potvrdiť, že v telefóne nič také nie je; ukazuje len to, čo Android o appkách prezradí.",
  "These apps have powers that can be abused for spying. Most of them have a legitimate reason — a watch, a password manager, automation, a keyboard. If you don't recognise one or didn't install it yourself, don't uninstall it right away — if someone is watching you, they may notice. First talk to someone you trust. Audit can't confirm that there is nothing like this on the phone; it only shows what Android reveals about apps.",
  "Diese Apps haben Befugnisse, die sich zum Überwachen missbrauchen lassen. Die meisten haben einen legitimen Grund — Smartwatch, Passwortmanager, Automatisierung, Tastatur. Wenn du eine nicht kennst oder sie nicht selbst installiert hast, deinstalliere sie nicht sofort — falls dich jemand überwacht, könnte er es bemerken. Sprich zuerst mit jemandem, dem du vertraust. Audit kann nicht bestätigen, dass nichts dergleichen auf dem Telefon ist; es zeigt nur, was Android über Apps verrät.",
  "Ces apps ont des accès qui peuvent servir à espionner. La plupart ont une raison légitime — montre connectée, gestionnaire de mots de passe, automatisation, clavier. Si tu ne reconnais pas l'une d'elles ou si tu ne l'as pas installée toi-même, ne la désinstalle pas tout de suite — si quelqu'un te surveille, il pourrait le remarquer. Parles-en d'abord à une personne de confiance. Audit ne peut pas confirmer qu'il n'y a rien de tel sur le téléphone ; il montre seulement ce qu'Android révèle sur les apps.",
  "Estas apps tienen permisos que se pueden usar para espiar. La mayoría tiene un motivo legítimo: reloj, gestor de contraseñas, automatización, teclado. Si no reconoces alguna o no la instalaste tú, no la desinstales enseguida: si alguien te vigila, podría notarlo. Primero habla con alguien de confianza. Audit no puede confirmar que no haya nada así en el teléfono; solo muestra lo que Android revela sobre las apps.",
  "Queste app hanno accessi che si possono sfruttare per spiare. La maggior parte ha un motivo legittimo: smartwatch, gestore di password, automazione, tastiera. Se non ne riconosci una o non l'hai installata tu, non disinstallarla subito: se qualcuno ti sorveglia, potrebbe accorgersene. Parlane prima con una persona di cui ti fidi. Audit non può confermare che sul telefono non ci sia nulla del genere; mostra solo ciò che Android rivela sulle app.")
s("spy_none", "Žiadna appka nemá tieto právomoci.", "No app has these powers.", "Keine App hat diese Befugnisse.", "Aucune app n'a ces accès.", "Ninguna app tiene estos permisos.", "Nessuna app ha questi accessi.")
s("spy_no_icon", "bez ikony na ploche", "no icon on the home screen", "kein Symbol auf dem Startbildschirm", "pas d'icône sur l'écran d'accueil", "sin icono en la pantalla de inicio", "nessuna icona nella schermata Home")
s("spy_system", "appky, ktoré prišli s telefónom: %1$d", "apps that came with the phone: %1$d", "Apps, die mit dem Telefon kamen: %1$d", "apps fournies avec le téléphone : %1$d", "apps que venían con el teléfono: %1$d", "app arrivate con il telefono: %1$d")
s("spy_non_play", "mimo Google Play", "not from Google Play", "nicht aus Google Play", "hors Google Play", "fuera de Google Play", "non da Google Play")

# ── v2.4: vysvetlivka k štítku (ťuknutie na POZOR / VŠIMNI SI / INFO / OK) ──
s("why_title", "Prečo %1$s:", "Why %1$s:", "Warum %1$s:", "Pourquoi %1$s :", "Por qué %1$s:", "Perché %1$s:")
s("why_ads_granted",
  "reklamná alebo marketingová knižnica a zároveň udelený prístup %1$s",
  "an ad or marketing library plus granted access to: %1$s",
  "eine Werbe- oder Marketingbibliothek und zugleich erteilter Zugriff auf: %1$s",
  "une bibliothèque publicitaire ou marketing, et en même temps un accès accordé à : %1$s",
  "una biblioteca de anuncios o marketing y, a la vez, acceso concedido a: %1$s",
  "una libreria pubblicitaria o di marketing e, insieme, accesso concesso a: %1$s")
s("why_ads",
  "reklamná alebo marketingová knižnica (bez udelených citlivých povolení)",
  "an ad or marketing library (no sensitive permissions granted)",
  "eine Werbe- oder Marketingbibliothek (keine sensiblen Berechtigungen erteilt)",
  "une bibliothèque publicitaire ou marketing (aucune autorisation sensible accordée)",
  "una biblioteca de anuncios o marketing (sin permisos sensibles concedidos)",
  "una libreria pubblicitaria o di marketing (nessun permesso sensibile concesso)")
s("why_analytics_granted",
  "analytická knižnica a zároveň udelený prístup %1$s",
  "an analytics library plus granted access to: %1$s",
  "eine Analysebibliothek und zugleich erteilter Zugriff auf: %1$s",
  "une bibliothèque d'analyse, et en même temps un accès accordé à : %1$s",
  "una biblioteca de analítica y, a la vez, acceso concedido a: %1$s",
  "una libreria di analisi e, insieme, accesso concesso a: %1$s")
s("why_caps",
  "zapnutá služba dostupnosti alebo prístup k notifikáciám",
  "accessibility service or notification access is turned on",
  "Bedienungshilfe oder Benachrichtigungszugriff ist aktiviert",
  "un service d'accessibilité ou l'accès aux notifications est activé",
  "servicio de accesibilidad o acceso a notificaciones activado",
  "servizio di accessibilità o accesso alle notifiche attivo")
s("why_too_many",
  "6 a viac reklamných a analytických knižníc",
  "6 or more ad and analytics libraries",
  "6 oder mehr Werbe- und Analysebibliotheken",
  "6 bibliothèques publicitaires et d'analyse ou plus",
  "6 o más bibliotecas de anuncios y analítica",
  "6 o più librerie pubblicitarie e di analisi")
s("why_info",
  "Nič vážne — len informácie (napr. hlásenie pádov, analytika bez citlivých povolení, neudelené povolenia).",
  "Nothing serious — information only (e.g. crash reporting, analytics without sensitive permissions, permissions not granted).",
  "Nichts Ernstes — nur Informationen (z. B. Absturzberichte, Analyse ohne sensible Berechtigungen, nicht erteilte Berechtigungen).",
  "Rien de grave — simples informations (p. ex. rapports de plantage, analyse sans autorisation sensible, autorisations non accordées).",
  "Nada grave: solo información (p. ej., informes de fallos, analítica sin permisos sensibles, permisos no concedidos).",
  "Niente di grave: solo informazioni (ad es. segnalazione dei crash, analisi senza permessi sensibili, permessi non concessi).")
s("why_ok",
  "Bez známych trackerov a bez udeleného prístupu k citlivým údajom, alebo appka nemá prístup na internet.",
  "No known trackers and no granted access to sensitive data, or the app has no internet access.",
  "Keine bekannten Tracker und kein erteilter Zugriff auf sensible Daten, oder die App hat keinen Internetzugang.",
  "Aucun traceur connu et aucun accès accordé aux données sensibles, ou l'app n'a pas accès à Internet.",
  "Sin rastreadores conocidos ni acceso concedido a datos sensibles, o la app no tiene acceso a internet.",
  "Nessun tracker noto e nessun accesso concesso a dati sensibili, oppure l'app non ha accesso a internet.")
s("why_scale",
  "Poradie: %1$s › %2$s › %3$s › %4$s. Rozhoduje najvážnejší nález.",
  "Order: %1$s › %2$s › %3$s › %4$s. The most serious finding decides.",
  "Reihenfolge: %1$s › %2$s › %3$s › %4$s. Der ernsteste Befund entscheidet.",
  "Ordre : %1$s › %2$s › %3$s › %4$s. C'est la constatation la plus grave qui compte.",
  "Orden: %1$s › %2$s › %3$s › %4$s. Decide el hallazgo más grave.",
  "Ordine: %1$s › %2$s › %3$s › %4$s. Decide il risultato più grave.")

# ── v2.5: čo s tým, história zmien, export CSV ──
s("todo_title", "ČO S TÝM", "WHAT YOU CAN DO", "WAS DU TUN KANNST", "CE QUE TU PEUX FAIRE", "QUÉ PUEDES HACER", "COSA PUOI FARE")
s("todo_revoke",
  "Ak appka prístup %1$s na svoju prácu nepotrebuje, odober ho: Odobrať povolenia → Povolenia.",
  "If the app doesn't need access to %1$s to do its job, take it away: Remove permissions → Permissions.",
  "Braucht die App diesen Zugriff (%1$s) nicht für ihre Aufgabe, entzieh ihn: Berechtigungen entziehen → Berechtigungen.",
  "Si l'app n'a pas besoin de cet accès (%1$s) pour fonctionner, retire-le : Retirer des autorisations → Autorisations.",
  "Si la app no necesita este acceso (%1$s) para funcionar, quítaselo: Quitar permisos → Permisos.",
  "Se l'app non ha bisogno di questo accesso (%1$s) per funzionare, toglilo: Rimuovi autorizzazioni → Autorizzazioni.")
s("todo_location",
  "Pri polohe často stačí „len počas používania aplikácie“ a od Androidu 12 aj vypnutá presná poloha.",
  "For location, “only while using the app” is often enough, and from Android 12 you can also turn off precise location.",
  "Beim Standort reicht oft „nur während der Nutzung der App“, ab Android 12 kannst du auch den genauen Standort ausschalten.",
  "Pour la localisation, « seulement pendant l'utilisation de l'app » suffit souvent, et depuis Android 12 tu peux aussi désactiver la position précise.",
  "Para la ubicación, a menudo basta con «solo mientras se usa la app» y, desde Android 12, también puedes desactivar la ubicación precisa.",
  "Per la posizione spesso basta «solo mentre usi l'app» e, da Android 12, puoi anche disattivare la posizione precisa.")
s("todo_ad_id",
  "Reklamnú knižnicu z appky odstrániť nevieš. Ak ti telefón ponúka zmazanie reklamného ID (Nastavenia → Google → Reklamy), appky ťa budú ťažšie prepájať medzi sebou.",
  "You can't remove the ad library from the app. If your phone lets you delete the advertising ID (Settings → Google → Ads), it gets harder for apps to link your activity across apps.",
  "Die Werbebibliothek kannst du nicht aus der App entfernen. Wenn dein Telefon das Löschen der Werbe-ID anbietet (Einstellungen → Google → Werbung), können Apps deine Aktivität schwerer appübergreifend verknüpfen.",
  "Tu ne peux pas retirer la bibliothèque publicitaire de l'app. Si ton téléphone permet de supprimer l'identifiant publicitaire (Paramètres → Google → Annonces), les apps auront plus de mal à relier ton activité d'une app à l'autre.",
  "No puedes quitar la biblioteca de anuncios de la app. Si tu teléfono permite eliminar el ID de publicidad (Ajustes → Google → Anuncios), a las apps les costará más relacionar tu actividad entre ellas.",
  "Non puoi rimuovere la libreria pubblicitaria dall'app. Se il telefono permette di eliminare l'ID pubblicità (Impostazioni → Google → Annunci), per le app sarà più difficile collegare la tua attività tra un'app e l'altra.")
s("todo_caps",
  "Ak si appke dostupnosť alebo prístup k notifikáciám nezapol vedome a nepotrebuješ ich, vypni ich v nastaveniach telefónu. Ak máš podozrenie, že ťa niekto sleduje, prečítaj si najprv časť „Môže ma niekto sledovať?“ v Kontrole telefónu.",
  "If you didn't knowingly turn on accessibility or notification access for this app and don't need it, turn it off in your phone's settings. If you suspect someone is watching you, first read “Could someone be spying on me?” in the phone check.",
  "Wenn du Bedienungshilfe oder Benachrichtigungszugriff für diese App nicht bewusst eingeschaltet hast und sie nicht brauchst, schalte sie in den Telefoneinstellungen aus. Wenn du vermutest, dass dich jemand überwacht, lies zuerst „Kann mich jemand überwachen?“ im Telefon-Check.",
  "Si tu n'as pas activé sciemment l'accessibilité ou l'accès aux notifications pour cette app et que tu n'en as pas besoin, désactive-les dans les paramètres du téléphone. Si tu soupçonnes qu'on te surveille, lis d'abord « Quelqu'un peut-il m'espionner ? » dans la vérification du téléphone.",
  "Si no activaste a sabiendas la accesibilidad o el acceso a notificaciones para esta app y no los necesitas, desactívalos en los ajustes del teléfono. Si sospechas que alguien te vigila, lee primero «¿Alguien podría espiarme?» en la revisión del teléfono.",
  "Se non hai attivato consapevolmente l'accessibilità o l'accesso alle notifiche per questa app e non ti servono, disattivali nelle impostazioni del telefono. Se sospetti che qualcuno ti sorvegli, leggi prima «Qualcuno potrebbe spiarmi?» nel controllo del telefono.")
s("todo_too_many",
  "Zváž, či appku naozaj potrebuješ, alebo či neexistuje podobná s menej knižnicami.",
  "Consider whether you really need this app, or whether there is a similar one with fewer libraries.",
  "Überleg, ob du die App wirklich brauchst oder ob es eine ähnliche mit weniger Bibliotheken gibt.",
  "Demande-toi si tu as vraiment besoin de cette app, ou s'il en existe une similaire avec moins de bibliothèques.",
  "Piensa si de verdad necesitas esta app o si hay otra parecida con menos bibliotecas.",
  "Valuta se ti serve davvero questa app o se ne esiste una simile con meno librerie.")
s("history_title", "HISTÓRIA ZMIEN", "CHANGE HISTORY", "ÄNDERUNGSVERLAUF", "HISTORIQUE DES CHANGEMENTS", "HISTORIAL DE CAMBIOS", "CRONOLOGIA DELLE MODIFICHE")
s("history_none",
  "Zatiaľ bez zmien. Zmena sa zapíše, keď appku po jej aktualizácii znova oskenuješ a pribudne alebo ubudne tracker či povolenie.",
  "No changes yet. A change is recorded when you scan the app again after it updates and a tracker or permission was added or removed.",
  "Noch keine Änderungen. Eine Änderung wird gespeichert, wenn du die App nach einem Update erneut scannst und ein Tracker oder eine Berechtigung hinzugekommen oder weggefallen ist.",
  "Aucun changement pour l'instant. Un changement est enregistré quand tu analyses de nouveau l'app après une mise à jour et qu'un traceur ou une autorisation a été ajouté ou retiré.",
  "Todavía no hay cambios. Se registra un cambio cuando vuelves a analizar la app tras una actualización y se ha añadido o quitado un rastreador o un permiso.",
  "Ancora nessuna modifica. Una modifica viene registrata quando analizzi di nuovo l'app dopo un aggiornamento e un tracker o un permesso è stato aggiunto o rimosso.")
s("export_csv", "Exportovať do CSV", "Export to CSV", "Als CSV exportieren", "Exporter en CSV", "Exportar a CSV", "Esporta in CSV")
s("export_note",
  "Uloží zoznam appiek s trackermi a povoleniami do súboru, ktorý si vyberieš. Nič sa neodosiela. Neoskenované appky budú bez výsledku.",
  "Saves the list of apps with trackers and permissions to a file you choose. Nothing is sent anywhere. Apps you haven't scanned will have no result.",
  "Speichert die Liste der Apps mit Trackern und Berechtigungen in einer Datei, die du auswählst. Es wird nichts gesendet. Nicht gescannte Apps haben kein Ergebnis.",
  "Enregistre la liste des apps avec leurs traceurs et autorisations dans un fichier que tu choisis. Rien n'est envoyé. Les apps non analysées n'auront pas de résultat.",
  "Guarda la lista de apps con rastreadores y permisos en un archivo que tú eliges. No se envía nada. Las apps sin analizar no tendrán resultado.",
  "Salva l'elenco delle app con tracker e permessi in un file che scegli tu. Non viene inviato nulla. Le app non analizzate non avranno risultato.")
s("export_done", "Uložené.", "Saved.", "Gespeichert.", "Enregistré.", "Guardado.", "Salvato.")
s("export_failed", "Súbor sa nepodarilo uložiť.", "Could not save the file.", "Die Datei konnte nicht gespeichert werden.", "Impossible d'enregistrer le fichier.", "No se pudo guardar el archivo.", "Impossibile salvare il file.")

# ── v2.6: certifikáty CA, podpisové kľúče, nebezpečná kombinácia, Súkromné DNS, odtlačok ──
s("check_ca_none",
  "Do telefónu neboli pridané žiadne vlastné certifikáty (CA).",
  "No custom certificates (CAs) have been added to the phone.",
  "Es wurden keine eigenen Zertifikate (CAs) zum Telefon hinzugefügt.",
  "Aucun certificat personnalisé (CA) n'a été ajouté au téléphone.",
  "No se ha añadido ningún certificado propio (CA) al teléfono.",
  "Non sono stati aggiunti certificati personalizzati (CA) al telefono.")
s("check_ca_some",
  "Do telefónu boli pridané vlastné certifikáty (CA): %1$d. Kto ich pridal, môže čítať šifrovanú komunikáciu appiek, ktoré im dôverujú (od Androidu 7 väčšina appiek nie). Ak nevieš, odkiaľ sú (napríklad z práce alebo školy), odstráň ich — v nastaveniach telefónu vyhľadaj „certifikát“.",
  "Custom certificates (CAs) have been added to the phone: %1$d. Whoever added them can read the encrypted traffic of apps that trust them (since Android 7 most apps don't). If you don't know where they came from (for example work or school), remove them — search your phone's settings for “certificate”.",
  "Eigene Zertifikate (CAs) wurden zum Telefon hinzugefügt: %1$d. Wer sie hinzugefügt hat, kann den verschlüsselten Verkehr von Apps lesen, die ihnen vertrauen (seit Android 7 tun das die meisten Apps nicht). Wenn du nicht weißt, woher sie stammen (z. B. Arbeit oder Schule), entferne sie — suche in den Telefoneinstellungen nach „Zertifikat“.",
  "Des certificats personnalisés (CA) ont été ajoutés au téléphone : %1$d. Celui qui les a ajoutés peut lire le trafic chiffré des apps qui leur font confiance (depuis Android 7, la plupart des apps ne le font pas). Si tu ne sais pas d'où ils viennent (par exemple travail ou école), supprime-les — cherche « certificat » dans les paramètres du téléphone.",
  "Se han añadido certificados propios (CA) al teléfono: %1$d. Quien los añadió puede leer el tráfico cifrado de las apps que confían en ellos (desde Android 7 la mayoría de las apps no lo hacen). Si no sabes de dónde vienen (por ejemplo, del trabajo o la escuela), elimínalos: busca «certificado» en los ajustes del teléfono.",
  "Sono stati aggiunti certificati personalizzati (CA) al telefono: %1$d. Chi li ha aggiunti può leggere il traffico cifrato delle app che si fidano di loro (da Android 7 la maggior parte delle app non lo fa). Se non sai da dove vengono (per esempio lavoro o scuola), rimuovili — cerca «certificato» nelle impostazioni del telefono.")
s("check_sys_key_ok",
  "Systém nie je podpísaný žiadnym zo známych testovacích ani uniknutých kľúčov.",
  "The system is not signed with any of the known test or leaked keys.",
  "Das System ist mit keinem der bekannten Test- oder geleakten Schlüssel signiert.",
  "Le système n'est signé avec aucune des clés de test ou divulguées connues.",
  "El sistema no está firmado con ninguna de las claves de prueba o filtradas conocidas.",
  "Il sistema non è firmato con nessuna delle chiavi di test o trapelate note.")
s("check_sys_key_test",
  "Systém telefónu je podpísaný verejným testovacím kľúčom Androidu. Ten má k dispozícii ktokoľvek, takže cudzia appka podpísaná rovnakým kľúčom môže v tomto telefóne dostať systémové právomoci.",
  "The phone's system is signed with Android's public test key. Anyone has that key, so another app signed with it can get system powers on this phone.",
  "Das System des Telefons ist mit dem öffentlichen Testschlüssel von Android signiert. Diesen Schlüssel hat jeder, daher kann eine fremde App, die damit signiert ist, auf diesem Telefon Systemrechte bekommen.",
  "Le système du téléphone est signé avec la clé de test publique d'Android. N'importe qui possède cette clé, donc une autre app signée avec elle peut obtenir des pouvoirs système sur ce téléphone.",
  "El sistema del teléfono está firmado con la clave de prueba pública de Android. Cualquiera tiene esa clave, así que otra app firmada con ella puede obtener poderes de sistema en este teléfono.",
  "Il sistema del telefono è firmato con la chiave di test pubblica di Android. Chiunque ha quella chiave, quindi un'altra app firmata con essa può ottenere poteri di sistema su questo telefono.")
s("check_sys_key_leaked",
  "Systém telefónu je podpísaný kľúčom výrobcu, ktorým bol podľa Googlu (2022) podpísaný malvér, takže ho nemá v rukách len výrobca. Cudzia appka podpísaná týmto kľúčom môže v tomto telefóne dostať systémové právomoci. Inštaluj appky len z Google Play alebo z obchodu výrobcu, nie zo stiahnutých súborov APK.",
  "The phone's system is signed with a manufacturer key that, according to Google (2022), was used to sign malware, so the manufacturer is not the only one who has it. Another app signed with that key can get system powers on this phone. Install apps only from Google Play or the manufacturer's store, not from downloaded APK files.",
  "Das System des Telefons ist mit einem Herstellerschlüssel signiert, mit dem laut Google (2022) Malware signiert wurde, ihn hat also nicht nur der Hersteller. Eine fremde App mit diesem Schlüssel kann auf diesem Telefon Systemrechte bekommen. Installiere Apps nur aus Google Play oder dem Store des Herstellers, nicht aus heruntergeladenen APK-Dateien.",
  "Le système du téléphone est signé avec une clé du fabricant qui, selon Google (2022), a servi à signer des logiciels malveillants : le fabricant n'est donc pas le seul à la détenir. Une autre app signée avec cette clé peut obtenir des pouvoirs système sur ce téléphone. Installe les apps uniquement depuis Google Play ou la boutique du fabricant, pas depuis des fichiers APK téléchargés.",
  "El sistema del teléfono está firmado con una clave del fabricante que, según Google (2022), se usó para firmar malware, así que no solo la tiene el fabricante. Otra app firmada con esa clave puede obtener poderes de sistema en este teléfono. Instala apps solo desde Google Play o la tienda del fabricante, no desde archivos APK descargados.",
  "Il sistema del telefono è firmato con una chiave del produttore che, secondo Google (2022), è stata usata per firmare malware, quindi non ce l'ha solo il produttore. Un'altra app firmata con quella chiave può ottenere poteri di sistema su questo telefono. Installa app solo da Google Play o dallo store del produttore, non da file APK scaricati.")
s("check_key_apps",
  "Appky podpísané verejným, vývojárskym testovacím alebo zneužitým kľúčom: %1$s. Podpis preto nezaručuje, kto appku alebo jej aktualizáciu vytvoril.",
  "Apps signed with a public, developer test or misused key: %1$s. The signature therefore doesn't prove who made the app or its update.",
  "Apps, die mit einem öffentlichen, einem Entwickler-Test- oder einem missbrauchten Schlüssel signiert sind: %1$s. Die Signatur beweist daher nicht, wer die App oder ihr Update erstellt hat.",
  "Apps signées avec une clé publique, une clé de test de développeur ou une clé détournée : %1$s. La signature ne prouve donc pas qui a créé l'app ou sa mise à jour.",
  "Apps firmadas con una clave pública, de prueba de desarrollador o mal utilizada: %1$s. Por eso la firma no garantiza quién creó la app o su actualización.",
  "App firmate con una chiave pubblica, di test per sviluppatori o usata in modo illecito: %1$s. La firma quindi non garantisce chi ha creato l'app o il suo aggiornamento.")
s("check_key_apps_none",
  "Žiadna nainštalovaná appka nie je podpísaná známym verejným, vývojárskym testovacím ani uniknutým kľúčom.",
  "No installed app is signed with a known public, developer test or leaked key.",
  "Keine installierte App ist mit einem bekannten öffentlichen, einem Entwickler-Test- oder einem geleakten Schlüssel signiert.",
  "Aucune app installée n'est signée avec une clé publique connue, une clé de test de développeur ou une clé divulguée.",
  "Ninguna app instalada está firmada con una clave pública conocida, de prueba de desarrollador o filtrada.",
  "Nessuna app installata è firmata con una chiave pubblica nota, di test per sviluppatori o trapelata.")
s("spy_combo",
  "dostupnosť + kreslenie cez appky alebo SMS: kombinácia, ktorú zneužíva bankový malvér (potrebujú ju aj niektorí správcovia hesiel)",
  "accessibility + drawing over apps or SMS: a combination abused by banking malware (some password managers need it too)",
  "Bedienungshilfe + Einblenden über Apps oder SMS: eine Kombination, die Banking-Malware missbraucht (manche Passwortmanager brauchen sie auch)",
  "accessibilité + superposition aux apps ou SMS : une combinaison exploitée par les malwares bancaires (certains gestionnaires de mots de passe en ont aussi besoin)",
  "accesibilidad + mostrar sobre otras apps o SMS: una combinación que usa el malware bancario (algunos gestores de contraseñas también la necesitan)",
  "accessibilità + sovrapposizione ad altre app o SMS: una combinazione sfruttata dai malware bancari (anche alcuni gestori di password ne hanno bisogno)")
s("todo_dns",
  "Reklamy v appkách (aj videá) môžeš obmedziť pre celý telefón cez Súkromné DNS s blokovaním reklám. Nie všetky (napríklad YouTube) a niektoré appky potom môžu zlyhať.",
  "You can limit ads in apps (videos too) for the whole phone with an ad-blocking Private DNS. Not all of them (for example YouTube), and some apps may then fail.",
  "Werbung in Apps (auch Videos) kannst du für das ganze Telefon mit einem werbeblockierenden privaten DNS einschränken. Nicht jede (z. B. YouTube), und manche Apps können dann versagen.",
  "Tu peux limiter les pubs dans les apps (vidéos comprises) pour tout le téléphone avec un DNS privé qui bloque les pubs. Pas toutes (par exemple YouTube), et certaines apps peuvent alors échouer.",
  "Puedes limitar los anuncios en las apps (también los vídeos) en todo el teléfono con un DNS privado que bloquee anuncios. No todos (por ejemplo, YouTube), y algunas apps pueden fallar.",
  "Puoi limitare gli annunci nelle app (anche i video) in tutto il telefono con un DNS privato che blocca gli annunci. Non tutti (per esempio YouTube), e alcune app potrebbero non funzionare.")
s("todo_dns_on",
  "Máš zapnuté Súkromné DNS. Či blokuje reklamy, závisí od služby, ktorú si zvolil.",
  "You have Private DNS turned on. Whether it blocks ads depends on the service you chose.",
  "Du hast privates DNS eingeschaltet. Ob es Werbung blockiert, hängt vom gewählten Dienst ab.",
  "Tu as activé le DNS privé. Qu'il bloque les pubs dépend du service choisi.",
  "Tienes activado el DNS privado. Que bloquee anuncios depende del servicio que elegiste.",
  "Hai attivato il DNS privato. Se blocca gli annunci dipende dal servizio che hai scelto.")
s("todo_dns_open", "Ako zapnúť Súkromné DNS", "How to turn on Private DNS", "Privates DNS einschalten", "Activer le DNS privé", "Cómo activar el DNS privado", "Come attivare il DNS privato")
s("dns_search",
  "Najrýchlejšie: otvor nastavenia telefónu a do vyhľadávania napíš DNS. Cesta v menu sa líši podľa výrobcu.",
  "Quickest: open your phone's settings and type DNS into the search. The menu path differs by manufacturer.",
  "Am schnellsten: Öffne die Telefoneinstellungen und gib DNS in die Suche ein. Der Menüpfad unterscheidet sich je nach Hersteller.",
  "Le plus rapide : ouvre les paramètres du téléphone et tape DNS dans la recherche. Le chemin dans les menus varie selon le fabricant.",
  "Lo más rápido: abre los ajustes del teléfono y escribe DNS en el buscador. La ruta del menú cambia según el fabricante.",
  "Il modo più rapido: apri le impostazioni del telefono e scrivi DNS nella ricerca. Il percorso nel menu cambia in base al produttore.")
s("cert_title", "PODPIS TEJTO KÓPIE", "SIGNATURE OF THIS COPY", "SIGNATUR DIESER KOPIE", "SIGNATURE DE CETTE COPIE", "FIRMA DE ESTA COPIA", "FIRMA DI QUESTA COPIA")
s("cert_note",
  "Odtlačok SHA-256 porovnaj s plainkit.app/audit. Ak sa nezhoduje, nemáš originál. Verzia z Google Play má iný odtlačok ako verzia z GitHubu, lebo ju podpisuje Google — a podľa telefónu môže ukázať jeden z viacerých odtlačkov Google. Všetky sú na webe.",
  "Compare the SHA-256 fingerprint with plainkit.app/audit. If it doesn't match, you don't have the original. The Google Play version has a different fingerprint than the GitHub version, because Google signs it — and depending on the phone it may show one of several Google fingerprints. All of them are on the website.",
  "Vergleiche den SHA-256-Fingerabdruck mit plainkit.app/audit. Stimmt er nicht überein, hast du nicht das Original. Die Version aus Google Play hat einen anderen Fingerabdruck als die von GitHub, weil Google sie signiert — und je nach Telefon kann sie einen von mehreren Google-Fingerabdrücken zeigen. Alle stehen auf der Website.",
  "Compare l'empreinte SHA-256 avec plainkit.app/audit. Si elle ne correspond pas, tu n'as pas l'original. La version de Google Play a une autre empreinte que celle de GitHub, car c'est Google qui la signe — et selon le téléphone, elle peut afficher l'une de plusieurs empreintes Google. Toutes sont sur le site.",
  "Compara la huella SHA-256 con plainkit.app/audit. Si no coincide, no tienes el original. La versión de Google Play tiene otra huella que la de GitHub, porque la firma Google, y según el teléfono puede mostrar una de varias huellas de Google. Todas están en la web.",
  "Confronta l'impronta SHA-256 con plainkit.app/audit. Se non corrisponde, non hai l'originale. La versione di Google Play ha un'impronta diversa da quella di GitHub, perché la firma Google — e a seconda del telefono può mostrare una tra diverse impronte di Google. Sono tutte sul sito.")

# ── v2.7: testovací podpis, dvojníci systémových appiek, report do PDF ──
s("check_twins",
  "Appky s rovnakým názvom ako systémová appka, ktoré neprišli z obchodu ani od výrobcu: %1$s. Takto sa malvér často vydáva za súčasť telefónu. Ak si ich vedome neinštaloval ty, over, čo sú zač.",
  "Apps with the same name as a system app that didn't come from a store or the manufacturer: %1$s. Malware often poses as part of the phone this way. If you didn't knowingly install them yourself, check what they are.",
  "Apps mit demselben Namen wie eine System-App, die weder aus einem Store noch vom Hersteller stammen: %1$s. So gibt sich Malware oft als Teil des Telefons aus. Wenn du sie nicht bewusst selbst installiert hast, prüfe, was sie sind.",
  "Apps portant le même nom qu'une app système et qui ne viennent ni d'une boutique ni du fabricant : %1$s. C'est souvent ainsi que les malwares se font passer pour une partie du téléphone. Si tu ne les as pas installées toi-même en connaissance de cause, vérifie ce que c'est.",
  "Apps con el mismo nombre que una app del sistema que no vienen de una tienda ni del fabricante: %1$s. Así es como el malware suele hacerse pasar por parte del teléfono. Si no las instalaste tú a sabiendas, comprueba qué son.",
  "App con lo stesso nome di un'app di sistema che non provengono da uno store né dal produttore: %1$s. È così che spesso il malware si spaccia per una parte del telefono. Se non le hai installate tu consapevolmente, verifica cosa sono.")
s("check_twins_none",
  "Žiadna appka mimo obchodu sa nevolá rovnako ako systémová appka.",
  "No app from outside a store has the same name as a system app.",
  "Keine App von außerhalb eines Stores trägt denselben Namen wie eine System-App.",
  "Aucune app installée hors boutique ne porte le même nom qu'une app système.",
  "Ninguna app de fuera de una tienda tiene el mismo nombre que una app del sistema.",
  "Nessuna app installata fuori da uno store ha lo stesso nome di un'app di sistema.")
s("pdf_button",
  "Uložiť report (PDF)",
  "Save report (PDF)",
  "Bericht speichern (PDF)",
  "Enregistrer le rapport (PDF)",
  "Guardar informe (PDF)",
  "Salva il rapporto (PDF)")
s("pdf_note",
  "Prehľadný report: výsledky Kontroly telefónu a appky, ktoré treba preveriť. Uloží sa do súboru, ktorý si vyberieš. Nič sa neodosiela.",
  "A readable report: the phone check results and the apps worth checking. It is saved to a file you choose. Nothing is sent anywhere.",
  "Ein übersichtlicher Bericht: die Ergebnisse des Telefon-Checks und die Apps, die du prüfen solltest. Er wird in einer Datei gespeichert, die du auswählst. Es wird nichts gesendet.",
  "Un rapport lisible : les résultats de la vérification du téléphone et les apps à vérifier. Il est enregistré dans un fichier que tu choisis. Rien n'est envoyé.",
  "Un informe fácil de leer: los resultados de la revisión del teléfono y las apps que conviene revisar. Se guarda en un archivo que tú eliges. No se envía nada.",
  "Un rapporto chiaro: i risultati del controllo del telefono e le app da verificare. Viene salvato in un file che scegli tu. Non viene inviato nulla.")
s("pdf_title",
  "Report o súkromí a bezpečnosti telefónu",
  "Phone privacy and security report",
  "Bericht zu Datenschutz und Sicherheit des Telefons",
  "Rapport sur la confidentialité et la sécurité du téléphone",
  "Informe de privacidad y seguridad del teléfono",
  "Rapporto su privacy e sicurezza del telefono")
s("pdf_privacy",
  "Obsahuje zoznam tvojich appiek a údaje o telefóne. Zváž, komu ho posielaš.",
  "Contains a list of your apps and details about your phone. Think about who you send it to.",
  "Enthält eine Liste deiner Apps und Angaben zu deinem Telefon. Überleg dir, wem du ihn schickst.",
  "Contient la liste de tes apps et des informations sur ton téléphone. Réfléchis à qui tu l'envoies.",
  "Contiene la lista de tus apps y datos de tu teléfono. Piensa bien a quién se lo envías.",
  "Contiene l'elenco delle tue app e dati sul telefono. Pensa bene a chi lo invii.")
s("pdf_spy_only_system",
  "Okrem systémových appiek, ktoré prišli s telefónom, nemá tieto právomoci žiadna appka.",
  "Apart from system apps that came with the phone, no app has these powers.",
  "Außer den System-Apps, die mit dem Telefon kamen, hat keine App diese Befugnisse.",
  "À part les apps système fournies avec le téléphone, aucune app n'a ces accès.",
  "Aparte de las apps del sistema que venían con el teléfono, ninguna app tiene estos permisos.",
  "A parte le app di sistema fornite con il telefono, nessuna app ha questi accessi.")
s("pdf_sec_apps",
  "Appky na preverenie",
  "Apps worth checking",
  "Apps zum Überprüfen",
  "Apps à vérifier",
  "Apps para revisar",
  "App da verificare")
s("pdf_apps_none",
  "Žiadna oskenovaná appka nemá stav %1$s ani %2$s.",
  "No scanned app has the status %1$s or %2$s.",
  "Keine gescannte App hat den Status %1$s oder %2$s.",
  "Aucune app analysée n'a le statut %1$s ou %2$s.",
  "Ninguna app analizada tiene el estado %1$s ni %2$s.",
  "Nessuna app analizzata ha lo stato %1$s o %2$s.")
s("pdf_sec_summary",
  "Súhrn",
  "Summary",
  "Zusammenfassung",
  "Résumé",
  "Resumen",
  "Riepilogo")
s("pdf_sum_apps",
  "Aplikácií v telefóne: %1$d (z toho systémových %2$d)",
  "Apps on the phone: %1$d (system apps among them: %2$d)",
  "Apps auf dem Telefon: %1$d (davon System-Apps: %2$d)",
  "Apps sur le téléphone : %1$d (dont apps système : %2$d)",
  "Apps en el teléfono: %1$d (de ellas, del sistema: %2$d)",
  "App sul telefono: %1$d (di cui di sistema: %2$d)")
s("pdf_sum_scanned",
  "Oskenovaných: %1$d · s trackermi: %2$d",
  "Scanned: %1$d · with trackers: %2$d",
  "Gescannt: %1$d · mit Trackern: %2$d",
  "Analysées : %1$d · avec traceurs : %2$d",
  "Analizadas: %1$d · con rastreadores: %2$d",
  "Analizzate: %1$d · con tracker: %2$d")
s("pdf_footer",
  "Vytvorené appkou plainkit. audit %1$s · plainkit.app/audit",
  "Created with plainkit. audit %1$s · plainkit.app/audit",
  "Erstellt mit plainkit. audit %1$s · plainkit.app/audit",
  "Créé avec plainkit. audit %1$s · plainkit.app/audit",
  "Creado con plainkit. audit %1$s · plainkit.app/audit",
  "Creato con plainkit. audit %1$s · plainkit.app/audit")
s("pdf_qr",
  "Appka a návod na overenie:",
  "The app and how to verify it:",
  "Die App und wie du sie überprüfst:",
  "L'app et comment la vérifier :",
  "La app y cómo verificarla:",
  "L'app e come verificarla:")
s("pdf_fingerprint",
  "Odtlačok podpisu kópie auditu, ktorá report vytvorila (SHA-256): %1$s. Je len informačný — nedokazuje, že report nikto neupravil.",
  "Signing fingerprint of the audit copy that created this report (SHA-256): %1$s. It is for information only — it doesn't prove that nobody edited the report.",
  "Signatur-Fingerabdruck der Audit-Kopie, die diesen Bericht erstellt hat (SHA-256): %1$s. Er dient nur zur Information — er beweist nicht, dass niemand den Bericht bearbeitet hat.",
  "Empreinte de signature de la copie d'audit qui a créé ce rapport (SHA-256) : %1$s. Elle est uniquement informative — elle ne prouve pas que personne n'a modifié le rapport.",
  "Huella de firma de la copia de audit que creó este informe (SHA-256): %1$s. Es solo informativa: no demuestra que nadie haya modificado el informe.",
  "Impronta della firma della copia di audit che ha creato questo rapporto (SHA-256): %1$s. È solo informativa — non dimostra che nessuno abbia modificato il rapporto.")
s("pdf_preinstalled",
  "Predinštalované appky, ktoré prišli s telefónom. Často sa dajú len vypnúť; podrobnosti ukáže appka.",
  "Preinstalled apps that came with the phone. Often they can only be disabled; the app shows the details.",
  "Vorinstallierte Apps, die mit dem Telefon kamen. Oft lassen sie sich nur deaktivieren; Details zeigt die App.",
  "Apps préinstallées fournies avec le téléphone. Souvent, on ne peut que les désactiver ; l'app affiche les détails.",
  "Apps preinstaladas que venían con el teléfono. A menudo solo se pueden desactivar; la app muestra los detalles.",
  "App preinstallate fornite con il telefono. Spesso si possono solo disattivare; l'app mostra i dettagli.")

# ── v2.8: bezdrôtové ladenie, zabezpečené nastavenia, tipy na bezpečnosť (14. 12. 2026) ──
s("check_adb_wifi_on",
  "Bezdrôtové ladenie je zapnuté — telefón sa dá ovládať cez sieť. Zneužíva ho aj bankový malvér. Ak ho práve nepoužívaš, vypni ho.",
  "Wireless debugging is on — the phone can be controlled over the network. Banking malware abuses it too. If you're not using it right now, turn it off.",
  "Drahtloses Debugging ist an — das Telefon lässt sich über das Netzwerk steuern. Auch Banking-Malware missbraucht das. Wenn du es gerade nicht nutzt, schalte es aus.",
  "Le débogage sans fil est activé — le téléphone peut être contrôlé via le réseau. Les malwares bancaires l'exploitent aussi. Si tu ne l'utilises pas en ce moment, désactive-le.",
  "La depuración inalámbrica está activada: el teléfono se puede controlar a través de la red. También la aprovecha el malware bancario. Si no la estás usando, desactívala.",
  "Il debug wireless è attivo — il telefono può essere controllato tramite la rete. Lo sfrutta anche il malware bancario. Se non lo stai usando, disattivalo.")
s("check_secure_settings",
  "Tieto appky smú meniť zabezpečené nastavenia systému: %1$s. Toto právo sa dá appke udeliť len cez počítač (ADB) — takto si ho udeľuje aj malvér. Ak si to nebol ty, over, čo sú zač.",
  "These apps may change protected system settings: %1$s. This right can only be granted to an app via a computer (ADB) — malware grants it to itself the same way. If it wasn't you, check what they are.",
  "Diese Apps dürfen geschützte Systemeinstellungen ändern: %1$s. Dieses Recht lässt sich einer App nur über einen Computer (ADB) erteilen — so verschafft es sich auch Malware. Wenn du es nicht warst, prüfe, was sie sind.",
  "Ces apps peuvent modifier des paramètres système protégés : %1$s. Ce droit ne peut être accordé à une app que via un ordinateur (ADB) — c'est aussi ainsi que les malwares se l'accordent. Si ce n'était pas toi, vérifie ce que c'est.",
  "Estas apps pueden cambiar ajustes protegidos del sistema: %1$s. Este permiso solo se puede dar a una app a través de un ordenador (ADB); así se lo concede también el malware. Si no fuiste tú, comprueba qué son.",
  "Queste app possono modificare impostazioni di sistema protette: %1$s. Questo diritto si può concedere a un'app solo tramite un computer (ADB) — è così che se lo concede anche il malware. Se non sei stato tu, verifica cosa sono.")
s("tip_button",
  "Tip na bezpečnosť",
  "Security tip",
  "Sicherheitstipp",
  "Conseil de sécurité",
  "Consejo de seguridad",
  "Consiglio di sicurezza")
s("tip_counter",
  "Tip %1$d z %2$d",
  "Tip %1$d of %2$d",
  "Tipp %1$d von %2$d",
  "Conseil %1$d sur %2$d",
  "Consejo %1$d de %2$d",
  "Consiglio %1$d di %2$d")
s("tip_prev",
  "Predchádzajúci",
  "Previous",
  "Zurück",
  "Précédent",
  "Anterior",
  "Precedente")
s("tip_next",
  "Ďalší",
  "Next",
  "Weiter",
  "Suivant",
  "Siguiente",
  "Successivo")
s("tip_close",
  "Zavrieť",
  "Close",
  "Schließen",
  "Fermer",
  "Cerrar",
  "Chiudi")
s("tip_01_t",
  "Reštartuj telefón pravidelne",
  "Restart your phone regularly",
  "Starte dein Telefon regelmäßig neu",
  "Redémarre ton téléphone régulièrement",
  "Reinicia el teléfono con regularidad",
  "Riavvia il telefono regolarmente")
s("tip_01_b",
  "Pokojne každý deň. Niektoré útoky sa držia len v pamäti a vypnutím telefónu sa prerušia. Nainštalovanú appku to neodstráni a útočník môže skúsiť znova, no sťaží mu to prácu.",
  "Even every day is fine. Some attacks live only in memory and are interrupted when the phone is turned off. It won't remove an installed app, and an attacker can try again, but it makes their job harder.",
  "Gern auch täglich. Manche Angriffe stecken nur im Arbeitsspeicher und werden durch Ausschalten unterbrochen. Eine installierte App entfernt das nicht, und ein Angreifer kann es erneut versuchen, aber du erschwerst ihm die Arbeit.",
  "Même tous les jours. Certaines attaques ne résident qu'en mémoire et sont interrompues quand le téléphone s'éteint. Cela ne supprime pas une app installée et l'attaquant peut réessayer, mais tu lui compliques la tâche.",
  "Incluso a diario. Algunos ataques viven solo en la memoria y se interrumpen al apagar el teléfono. No elimina una app instalada y el atacante puede volver a intentarlo, pero le pones las cosas más difíciles.",
  "Anche ogni giorno. Alcuni attacchi risiedono solo in memoria e si interrompono spegnendo il telefono. Non rimuove un'app installata e l'aggressore può riprovare, ma gli rendi il lavoro più difficile.")
s("tip_02_t",
  "Nastav automatické vypnutie a zapnutie",
  "Schedule automatic power off and on",
  "Plane automatisches Aus- und Einschalten",
  "Programme l'arrêt et le démarrage automatiques",
  "Programa el apagado y encendido automáticos",
  "Programma lo spegnimento e l'accensione automatici")
s("tip_02_b",
  "Mnohé telefóny sa vedia samy vypnúť a zapnúť v nastavený čas, napríklad v noci. V nastaveniach telefónu vyhľadaj „plánované“ (napíš to do vyhľadávacieho políčka) alebo pozri návod k telefónu.",
  "Many phones can turn themselves off and on at a set time, for example at night. In your phone's settings, search for “schedule” (type it into the search box) or check the phone's manual.",
  "Viele Telefone können sich zu einer festen Zeit selbst aus- und einschalten, zum Beispiel nachts. Suche in den Einstellungen nach „geplant“ (ins Suchfeld eingeben) oder sieh in der Anleitung des Telefons nach.",
  "Beaucoup de téléphones peuvent s'éteindre et se rallumer seuls à une heure fixée, par exemple la nuit. Dans les paramètres, recherche « programmé » (tape-le dans le champ de recherche) ou consulte le manuel du téléphone.",
  "Muchos teléfonos pueden apagarse y encenderse solos a una hora fija, por ejemplo de noche. En los ajustes, busca «programado» (escríbelo en el cuadro de búsqueda) o consulta el manual del teléfono.",
  "Molti telefoni possono spegnersi e riaccendersi da soli a un'ora stabilita, ad esempio di notte. Nelle impostazioni cerca «programmato» (scrivilo nel campo di ricerca) o consulta il manuale del telefono.")
s("tip_03_t",
  "Reštart po troch dňoch nečinnosti",
  "Restart after three days of inactivity",
  "Neustart nach drei Tagen Inaktivität",
  "Redémarrage après trois jours d'inactivité",
  "Reinicio tras tres días de inactividad",
  "Riavvio dopo tre giorni di inattività")
s("tip_03_b",
  "Google pridal do Androidu voliteľnú funkciu, ktorá reštartuje telefón zamknutý tri dni po sebe. Po reštarte sú dáta lepšie chránené, kým nezadáš PIN. Ak ju tvoj telefón ponúka, zapni ju — vyhľadaj v nastaveniach „reštart“.",
  "Google added an optional Android feature that restarts a phone that has been locked for three days in a row. After the restart, your data is better protected until you enter your PIN. If your phone offers it, turn it on — search the settings for “restart”.",
  "Google hat Android eine optionale Funktion hinzugefügt, die ein Telefon neu startet, das drei Tage am Stück gesperrt war. Nach dem Neustart sind die Daten besser geschützt, bis du die PIN eingibst. Wenn dein Telefon sie anbietet, schalte sie ein — suche in den Einstellungen nach „Neustart“.",
  "Google a ajouté à Android une fonction facultative qui redémarre un téléphone verrouillé trois jours de suite. Après le redémarrage, tes données sont mieux protégées jusqu'à ce que tu saisisses ton code. Si ton téléphone la propose, active-la — recherche « redémarrage » dans les paramètres.",
  "Google añadió a Android una función opcional que reinicia un teléfono bloqueado tres días seguidos. Tras el reinicio, tus datos están mejor protegidos hasta que introduzcas el PIN. Si tu teléfono la ofrece, actívala: busca «reiniciar» en los ajustes.",
  "Google ha aggiunto ad Android una funzione facoltativa che riavvia un telefono bloccato per tre giorni di fila. Dopo il riavvio i dati sono più protetti finché non inserisci il PIN. Se il tuo telefono la offre, attivala — cerca «riavvio» nelle impostazioni.")
s("tip_04_t",
  "Zapni ochranu pred krádežou",
  "Turn on theft protection",
  "Schalte den Diebstahlschutz ein",
  "Active la protection contre le vol",
  "Activa la protección contra robos",
  "Attiva la protezione dal furto")
s("tip_04_b",
  "Android vie telefón zamknúť, keď ti ho niekto vytrhne z ruky alebo keď je dlho bez pripojenia. Vyhľadaj v nastaveniach „krádež“ alebo pozri návod k telefónu.",
  "Android can lock the phone when someone snatches it from your hand or when it stays offline for a long time. Search the settings for “theft” or check the phone's manual.",
  "Android kann das Telefon sperren, wenn es dir jemand aus der Hand reißt oder wenn es lange offline ist. Suche in den Einstellungen nach „Diebstahl“ oder sieh in der Anleitung nach.",
  "Android peut verrouiller le téléphone si quelqu'un te l'arrache des mains ou s'il reste longtemps hors ligne. Recherche « vol » dans les paramètres ou consulte le manuel.",
  "Android puede bloquear el teléfono si alguien te lo quita de la mano o si pasa mucho tiempo sin conexión. Busca «robo» en los ajustes o consulta el manual.",
  "Android può bloccare il telefono se qualcuno te lo strappa di mano o se resta a lungo offline. Cerca «furto» nelle impostazioni o consulta il manuale.")
s("tip_05_t",
  "Nechaj zapnuté hľadanie zariadenia",
  "Keep Find My Device on",
  "Lass „Gerät finden“ eingeschaltet",
  "Garde « Localiser mon appareil » activé",
  "Mantén activado «Encontrar mi dispositivo»",
  "Tieni attivo «Trova il mio dispositivo»")
s("tip_05_b",
  "Stratený alebo ukradnutý telefón tak vieš na diaľku nájsť, zamknúť alebo vymazať. Vyhľadaj v nastaveniach „nájsť“.",
  "That way you can find, lock or erase a lost or stolen phone remotely. Search the settings for “find”.",
  "So kannst du ein verlorenes oder gestohlenes Telefon aus der Ferne orten, sperren oder löschen. Suche in den Einstellungen nach „finden“.",
  "Tu peux ainsi localiser, verrouiller ou effacer à distance un téléphone perdu ou volé. Recherche « localiser » dans les paramètres.",
  "Así puedes encontrar, bloquear o borrar a distancia un teléfono perdido o robado. Busca «encontrar» en los ajustes.",
  "Così puoi trovare, bloccare o cancellare a distanza un telefono perso o rubato. Cerca «trova» nelle impostazioni.")
s("tip_06_t",
  "Daj PIN na SIM kartu",
  "Set a PIN on your SIM card",
  "Aktiviere die SIM-PIN",
  "Active le code PIN de ta carte SIM",
  "Activa el PIN de la tarjeta SIM",
  "Attiva il PIN della SIM")
s("tip_06_b",
  "Kto ukradne telefón, nevloží tvoju SIM kartu do iného telefónu a nebudú mu chodiť tvoje SMS s kódmi z banky. Vyhľadaj v nastaveniach „SIM“. Pôvodný PIN je v balíku od operátora; po troch zlých pokusoch treba PUK.",
  "Someone who steals your phone can't put your SIM into another phone and receive your bank code texts. Search the settings for “SIM”. The original PIN is in the pack from your carrier; after three wrong attempts you need the PUK.",
  "Wer dein Telefon stiehlt, kann deine SIM nicht in ein anderes Telefon stecken und deine SMS mit Bankcodes empfangen. Suche in den Einstellungen nach „SIM“. Die ursprüngliche PIN steht in den Unterlagen deines Anbieters; nach drei Fehlversuchen brauchst du die PUK.",
  "Celui qui vole ton téléphone ne pourra pas mettre ta carte SIM dans un autre téléphone et recevoir tes SMS avec les codes de la banque. Recherche « SIM » dans les paramètres. Le code PIN d'origine figure dans le pack de l'opérateur ; après trois erreurs, il faut le code PUK.",
  "Quien robe tu teléfono no podrá poner tu SIM en otro teléfono y recibir tus SMS con códigos del banco. Busca «SIM» en los ajustes. El PIN original viene en el paquete del operador; tras tres intentos fallidos necesitas el PUK.",
  "Chi ruba il telefono non potrà inserire la tua SIM in un altro telefono e ricevere i tuoi SMS con i codici della banca. Cerca «SIM» nelle impostazioni. Il PIN originale è nella confezione dell'operatore; dopo tre tentativi errati serve il PUK.")
s("tip_07_t",
  "Zapni dvojstupňové overenie",
  "Turn on two-step verification",
  "Aktiviere die Zwei-Faktor-Anmeldung",
  "Active la validation en deux étapes",
  "Activa la verificación en dos pasos",
  "Attiva la verifica in due passaggi")
s("tip_07_b",
  "Pre Google účet a ďalšie dôležité účty. Najlepšie prístupový kľúč alebo potvrdenie v telefóne; kód cez SMS je slabší, ale stále lepší ako nič.",
  "For your Google account and other important accounts. Best is a passkey or a confirmation on your phone; a code by SMS is weaker but still better than nothing.",
  "Für dein Google-Konto und andere wichtige Konten. Am besten ein Passkey oder eine Bestätigung auf dem Telefon; ein Code per SMS ist schwächer, aber immer noch besser als nichts.",
  "Pour ton compte Google et tes autres comptes importants. Le mieux : une clé d'accès ou une confirmation sur le téléphone ; un code par SMS est plus faible, mais vaut mieux que rien.",
  "Para tu cuenta de Google y otras cuentas importantes. Lo mejor es una llave de acceso o una confirmación en el teléfono; un código por SMS es más débil, pero mejor que nada.",
  "Per l'account Google e gli altri account importanti. Meglio una passkey o una conferma sul telefono; un codice via SMS è più debole, ma sempre meglio di niente.")
s("tip_08_t",
  "Pozri, kde si prihlásený",
  "Check where you're signed in",
  "Prüfe, wo du angemeldet bist",
  "Vérifie où tu es connecté",
  "Comprueba dónde has iniciado sesión",
  "Controlla dove hai effettuato l'accesso")
s("tip_08_b",
  "Na stránke myaccount.google.com v časti Zabezpečenie vidíš všetky zariadenia s tvojím Google účtom. Tie, ktoré nepoznáš, odhlás a zmeň heslo.",
  "On myaccount.google.com, under Security, you can see every device signed in to your Google account. Sign out the ones you don't recognise and change your password.",
  "Auf myaccount.google.com siehst du unter Sicherheit alle Geräte mit deinem Google-Konto. Melde unbekannte ab und ändere dein Passwort.",
  "Sur myaccount.google.com, dans Sécurité, tu vois tous les appareils connectés à ton compte Google. Déconnecte ceux que tu ne reconnais pas et change ton mot de passe.",
  "En myaccount.google.com, en Seguridad, ves todos los dispositivos con tu cuenta de Google. Cierra la sesión en los que no reconozcas y cambia la contraseña.",
  "Su myaccount.google.com, nella sezione Sicurezza, vedi tutti i dispositivi collegati al tuo account Google. Esci da quelli che non riconosci e cambia la password.")
s("tip_09_t",
  "Kód z SMS nikomu nediktuj",
  "Never read out an SMS code to anyone",
  "Gib einen SMS-Code nie weiter",
  "Ne donne jamais un code reçu par SMS",
  "No le des a nadie un código de SMS",
  "Non comunicare a nessuno un codice SMS")
s("tip_09_b",
  "Banka, kuriér ani „technická podpora“ ho od teba nikdy nepotrebujú. Kto ho chce, chce sa prihlásiť alebo platiť za teba.",
  "Your bank, a courier or “tech support” will never need it from you. Whoever asks for it wants to sign in or pay as you.",
  "Weder deine Bank noch ein Paketdienst oder „technischer Support“ braucht ihn je von dir. Wer ihn will, will sich als du anmelden oder bezahlen.",
  "Ni ta banque, ni un livreur, ni un « support technique » n'en ont jamais besoin. Celui qui le demande veut se connecter ou payer à ta place.",
  "Ni tu banco, ni un repartidor, ni el «soporte técnico» lo necesitan nunca. Quien lo pide quiere iniciar sesión o pagar en tu nombre.",
  "Né la banca, né un corriere, né il «supporto tecnico» ne hanno mai bisogno. Chi lo chiede vuole accedere o pagare al posto tuo.")
s("tip_10_t",
  "Skry obsah upozornení na zamknutej obrazovke",
  "Hide notification content on the lock screen",
  "Blende Inhalte von Benachrichtigungen auf dem Sperrbildschirm aus",
  "Masque le contenu des notifications sur l'écran de verrouillage",
  "Oculta el contenido de las notificaciones en la pantalla de bloqueo",
  "Nascondi il contenuto delle notifiche sulla schermata di blocco")
s("tip_10_b",
  "Inak kódy z SMS a správy vidí každý, kto má telefón v ruke, aj bez odomknutia. Vyhľadaj v nastaveniach „zamknutá obrazovka“ alebo „upozornenia“.",
  "Otherwise anyone holding your phone can see SMS codes and messages without unlocking it. Search the settings for “lock screen” or “notifications”.",
  "Sonst sieht jeder, der dein Telefon in der Hand hat, SMS-Codes und Nachrichten auch ohne Entsperren. Suche in den Einstellungen nach „Sperrbildschirm“ oder „Benachrichtigungen“.",
  "Sinon, quiconque tient ton téléphone voit les codes SMS et les messages sans le déverrouiller. Recherche « écran de verrouillage » ou « notifications » dans les paramètres.",
  "Si no, cualquiera que tenga tu teléfono ve los códigos SMS y los mensajes sin desbloquearlo. Busca «pantalla de bloqueo» o «notificaciones» en los ajustes.",
  "Altrimenti chiunque abbia in mano il telefono vede codici SMS e messaggi senza sbloccarlo. Cerca «schermata di blocco» o «notifiche» nelle impostazioni.")
s("tip_11_t",
  "Nepoužívaj rovnaké heslo dvakrát",
  "Don't reuse passwords",
  "Verwende kein Passwort doppelt",
  "N'utilise pas deux fois le même mot de passe",
  "No repitas contraseñas",
  "Non riutilizzare le password")
s("tip_11_b",
  "Keď unikne z jednej služby, útočníci ho skúsia aj na ostatných. Pomôže správca hesiel. Silu hesla si vieš overiť priamo v prehliadači na plainkit.app/heslo.",
  "When it leaks from one service, attackers try it on the others too. A password manager helps. You can check a password's strength right in your browser at plainkit.app/heslo.",
  "Wenn es bei einem Dienst geleakt wird, probieren Angreifer es auch bei anderen. Ein Passwortmanager hilft. Die Stärke eines Passworts kannst du direkt im Browser auf plainkit.app/heslo prüfen.",
  "Quand il fuit d'un service, les attaquants l'essaient aussi ailleurs. Un gestionnaire de mots de passe aide. Tu peux vérifier la solidité d'un mot de passe directement dans le navigateur sur plainkit.app/heslo.",
  "Cuando se filtra de un servicio, los atacantes la prueban también en otros. Ayuda un gestor de contraseñas. Puedes comprobar la solidez de una contraseña directamente en el navegador en plainkit.app/heslo.",
  "Quando trapela da un servizio, gli aggressori la provano anche sugli altri. Aiuta un gestore di password. Puoi verificare la robustezza di una password direttamente nel browser su plainkit.app/heslo.")
s("tip_12_t",
  "Inštaluj appky z obchodu",
  "Install apps from a store",
  "Installiere Apps aus einem Store",
  "Installe les apps depuis une boutique",
  "Instala apps desde una tienda",
  "Installa le app da uno store")
s("tip_12_b",
  "Najbezpečnejšie je Google Play alebo obchod výrobcu telefónu. Ak niekedy nainštaluješ súbor APK, potom prehliadaču alebo správcovi súborov odober právo inštalovať appky — Kontrola telefónu ukáže, kto ho má.",
  "Google Play or your phone maker's store is safest. If you ever install an APK file, take away the browser's or file manager's right to install apps afterwards — the Phone check shows who has it.",
  "Am sichersten sind Google Play oder der Store des Herstellers. Wenn du einmal eine APK-Datei installierst, entziehe danach dem Browser oder Dateimanager das Recht, Apps zu installieren — der Telefon-Check zeigt, wer es hat.",
  "Le plus sûr : Google Play ou la boutique du fabricant. Si tu installes un jour un fichier APK, retire ensuite au navigateur ou au gestionnaire de fichiers le droit d'installer des apps — la vérification du téléphone montre qui l'a.",
  "Lo más seguro es Google Play o la tienda del fabricante. Si alguna vez instalas un archivo APK, quita después al navegador o al gestor de archivos el permiso para instalar apps; la revisión del teléfono muestra quién lo tiene.",
  "La scelta più sicura è Google Play o lo store del produttore. Se installi un file APK, togli poi al browser o al gestore file il diritto di installare app — il controllo del telefono mostra chi ce l'ha.")
s("tip_13_t",
  "Nechaj zapnutý Play Protect",
  "Keep Play Protect on",
  "Lass Play Protect eingeschaltet",
  "Garde Play Protect activé",
  "Mantén activado Play Protect",
  "Tieni attivo Play Protect")
s("tip_13_b",
  "Kontroluje appky v telefóne, aj tie mimo obchodu. Funguje však tak, že Googlu posiela údaje o appkách v telefóne a pri neznámych appkách aj ich kód. Za ochranu teda platíš kúskom súkromia. Nájdeš ho v appke Obchod Play.",
  "It checks the apps on your phone, including those from outside the store. But it works by sending Google information about the apps on your phone, and for unknown apps also their code. So you pay for the protection with a bit of privacy. You'll find it in the Play Store app.",
  "Es prüft die Apps auf dem Telefon, auch solche außerhalb des Stores. Dafür sendet es aber Google Informationen über die Apps auf dem Telefon und bei unbekannten Apps auch deren Code. Den Schutz bezahlst du also mit etwas Privatsphäre. Du findest es in der Play Store-App.",
  "Il vérifie les apps du téléphone, y compris celles hors boutique. Mais pour cela, il envoie à Google des informations sur les apps du téléphone et, pour les apps inconnues, leur code. Tu paies donc la protection avec un peu de vie privée. Tu le trouves dans l'app Play Store.",
  "Revisa las apps del teléfono, también las de fuera de la tienda. Pero para ello envía a Google información sobre las apps del teléfono y, en el caso de apps desconocidas, también su código. Pagas la protección con un poco de privacidad. Lo encontrarás en la app Play Store.",
  "Controlla le app del telefono, anche quelle esterne allo store. Ma per farlo invia a Google informazioni sulle app del telefono e, per le app sconosciute, anche il loro codice. Paghi quindi la protezione con un po' di privacy. Lo trovi nell'app Play Store.")
s("tip_14_t",
  "Aktualizuj appky",
  "Keep your apps updated",
  "Halte deine Apps aktuell",
  "Mets tes apps à jour",
  "Mantén tus apps actualizadas",
  "Tieni aggiornate le app")
s("tip_14_b",
  "Staré verzie mávajú známe bezpečnostné diery. Zapni automatické aktualizácie v nastaveniach appky Obchod Play.",
  "Old versions often have known security holes. Turn on automatic updates in the Play Store app's settings.",
  "Alte Versionen haben oft bekannte Sicherheitslücken. Schalte automatische Updates in den Einstellungen der Play Store-App ein.",
  "Les anciennes versions ont souvent des failles de sécurité connues. Active les mises à jour automatiques dans les paramètres de l'app Play Store.",
  "Las versiones antiguas suelen tener fallos de seguridad conocidos. Activa las actualizaciones automáticas en los ajustes de la app Play Store.",
  "Le versioni vecchie hanno spesso falle di sicurezza note. Attiva gli aggiornamenti automatici nelle impostazioni dell'app Play Store.")
s("tip_15_t",
  "Odinštaluj appky, ktoré nepoužívaš",
  "Uninstall apps you don't use",
  "Deinstalliere Apps, die du nicht nutzt",
  "Désinstalle les apps que tu n'utilises pas",
  "Desinstala las apps que no usas",
  "Disinstalla le app che non usi")
s("tip_15_b",
  "Každá appka navyše má svoje povolenia aj knižnice. Čo zmazať nejde, aspoň vypni.",
  "Every extra app brings its own permissions and libraries. If something can't be deleted, at least disable it.",
  "Jede zusätzliche App bringt eigene Berechtigungen und Bibliotheken mit. Was sich nicht löschen lässt, deaktiviere zumindest.",
  "Chaque app en plus apporte ses autorisations et ses bibliothèques. Ce qui ne peut pas être supprimé, désactive-le au moins.",
  "Cada app de más trae sus permisos y bibliotecas. Lo que no se pueda borrar, al menos desactívalo.",
  "Ogni app in più porta i suoi permessi e le sue librerie. Ciò che non si può eliminare, almeno disattivalo.")
s("tip_16_t",
  "Nechaj Android odoberať povolenia nepoužívaným appkám",
  "Let Android remove permissions from unused apps",
  "Lass Android ungenutzten Apps Berechtigungen entziehen",
  "Laisse Android retirer les autorisations des apps inutilisées",
  "Deja que Android quite permisos a las apps sin usar",
  "Lascia che Android tolga i permessi alle app inutilizzate")
s("tip_16_b",
  "Android vie appke, ktorú dlho nepoužívaš, sám odobrať povolenia. Vyhľadaj v nastaveniach „nepoužívané aplikácie“.",
  "Android can automatically remove permissions from an app you haven't used for a long time. Search the settings for “unused apps”.",
  "Android kann einer App, die du lange nicht genutzt hast, selbst Berechtigungen entziehen. Suche in den Einstellungen nach „nicht verwendete Apps“.",
  "Android peut retirer lui-même les autorisations d'une app que tu n'as pas utilisée depuis longtemps. Recherche « applis inutilisées » dans les paramètres.",
  "Android puede quitar por sí solo los permisos a una app que llevas mucho sin usar. Busca «aplicaciones sin usar» en los ajustes.",
  "Android può togliere da solo i permessi a un'app che non usi da tempo. Cerca «app inutilizzate» nelle impostazioni.")
s("tip_17_t",
  "Zelená bodka v rohu obrazovky",
  "The green dot in the corner of the screen",
  "Der grüne Punkt in der Bildschirmecke",
  "Le point vert dans le coin de l'écran",
  "El punto verde en la esquina de la pantalla",
  "Il punto verde nell'angolo dello schermo")
s("tip_17_b",
  "Znamená, že nejaká appka práve používa kameru alebo mikrofón. Ak ju vidíš a nevieš prečo, potiahni panel nadol a ťukni na ňu: ukáže, ktorá appka to je.",
  "It means an app is using the camera or microphone right now. If you see it and don't know why, pull down the panel and tap it: it shows which app it is.",
  "Er bedeutet, dass gerade eine App Kamera oder Mikrofon nutzt. Wenn du ihn siehst und nicht weißt warum, ziehe das Feld nach unten und tippe darauf: Es zeigt, welche App es ist.",
  "Il signifie qu'une app utilise en ce moment la caméra ou le micro. Si tu le vois sans savoir pourquoi, déroule le panneau et touche-le : il indique de quelle app il s'agit.",
  "Significa que alguna app está usando la cámara o el micrófono. Si lo ves y no sabes por qué, desliza el panel hacia abajo y tócalo: te muestra qué app es.",
  "Significa che un'app sta usando la fotocamera o il microfono. Se lo vedi e non sai perché, trascina giù il pannello e toccalo: ti mostra quale app è.")
s("tip_18_t",
  "Kamera a mikrofón pre celý telefón",
  "Camera and microphone for the whole phone",
  "Kamera und Mikrofon für das ganze Telefon",
  "Caméra et micro pour tout le téléphone",
  "Cámara y micrófono para todo el teléfono",
  "Fotocamera e microfono per tutto il telefono")
s("tip_18_b",
  "Na mnohých telefónoch ich vieš vypnúť jedným ťuknutím v rýchlych nastaveniach (vysúvací panel). Appky ich potom nedostanú, kým ich znova nezapneš.",
  "On many phones you can turn them off with one tap in Quick Settings (the pull-down panel). Apps then can't use them until you turn them back on.",
  "Auf vielen Telefonen kannst du sie mit einem Tippen in den Schnelleinstellungen (Feld zum Herunterziehen) ausschalten. Apps bekommen sie dann erst wieder, wenn du sie einschaltest.",
  "Sur beaucoup de téléphones, tu peux les couper d'un geste dans les réglages rapides (panneau déroulant). Les apps n'y ont plus accès jusqu'à ce que tu les réactives.",
  "En muchos teléfonos puedes desactivarlos con un toque en los ajustes rápidos (el panel desplegable). Las apps no podrán usarlos hasta que los vuelvas a activar.",
  "Su molti telefoni puoi disattivarli con un tocco nelle impostazioni rapide (il pannello a discesa). Le app non potranno usarli finché non li riattivi.")
s("tip_19_t",
  "Neotváraj odkazy v SMS o balíku či pokute",
  "Don't open links in texts about parcels or fines",
  "Öffne keine Links in SMS zu Paketen oder Strafzetteln",
  "N'ouvre pas les liens des SMS de colis ou d'amende",
  "No abras enlaces de SMS sobre paquetes o multas",
  "Non aprire link negli SMS su pacchi o multe")
s("tip_19_b",
  "Podvodné SMS sa vydávajú za kuriéra, poštu, banku alebo úrad. Ak si nie si istý, otvor appku alebo web firmy sám, nie cez odkaz zo správy.",
  "Scam texts pretend to be from a courier, the post office, a bank or an authority. If you're not sure, open the company's app or website yourself, not via the link in the message.",
  "Betrügerische SMS geben sich als Paketdienst, Post, Bank oder Behörde aus. Wenn du unsicher bist, öffne die App oder Website der Firma selbst, nicht über den Link in der Nachricht.",
  "Les SMS frauduleux se font passer pour un livreur, la poste, une banque ou une administration. En cas de doute, ouvre toi-même l'app ou le site de l'entreprise, pas le lien du message.",
  "Los SMS fraudulentos se hacen pasar por una empresa de mensajería, Correos, un banco o una administración. Si dudas, abre tú mismo la app o la web de la empresa, no el enlace del mensaje.",
  "Gli SMS truffa fingono di essere un corriere, le poste, una banca o un ente pubblico. Se hai dubbi, apri tu stesso l'app o il sito dell'azienda, non il link nel messaggio.")
s("tip_20_t",
  "Na verejnej Wi-Fi nerieš banku",
  "No banking on public Wi-Fi",
  "Kein Banking im öffentlichen WLAN",
  "Pas de banque sur un Wi-Fi public",
  "Nada de banca en una wifi pública",
  "Niente banca sul Wi-Fi pubblico")
s("tip_20_b",
  "Na otvorenej sieti bez hesla radšej použi mobilné dáta. Šifrované spojenie dnes veľa rizík rieši, ale nie všetky.",
  "On an open network without a password, use mobile data instead. Encrypted connections solve many risks today, but not all of them.",
  "In einem offenen Netz ohne Passwort nutze lieber mobile Daten. Verschlüsselte Verbindungen lösen heute viele Risiken, aber nicht alle.",
  "Sur un réseau ouvert sans mot de passe, utilise plutôt les données mobiles. Les connexions chiffrées règlent aujourd'hui beaucoup de risques, mais pas tous.",
  "En una red abierta sin contraseña, mejor usa los datos móviles. Las conexiones cifradas resuelven hoy muchos riesgos, pero no todos.",
  "Su una rete aperta senza password usa piuttosto i dati mobili. Le connessioni cifrate oggi risolvono molti rischi, ma non tutti.")
s("tip_21_t",
  "Cudzia nabíjačka len na nabíjanie",
  "Someone else's charger: charging only",
  "Fremdes Ladegerät: nur laden",
  "Chargeur inconnu : recharge uniquement",
  "Cargador ajeno: solo carga",
  "Caricatore altrui: solo ricarica")
s("tip_21_b",
  "Keď sa telefón po pripojení k cudziemu USB spýta, čo s pripojením, nechaj „len nabíjanie“ a prenos údajov nepovoľuj.",
  "When your phone asks what to do after you plug it into an unknown USB port, leave it on “charging only” and don't allow data transfer.",
  "Wenn das Telefon nach dem Anschließen an einen fremden USB-Anschluss fragt, was es tun soll, lass „nur laden“ und erlaube keine Datenübertragung.",
  "Quand le téléphone demande quoi faire après branchement sur un port USB inconnu, laisse « recharge uniquement » et n'autorise pas le transfert de données.",
  "Cuando el teléfono pregunte qué hacer tras conectarlo a un USB ajeno, deja «solo carga» y no permitas la transferencia de datos.",
  "Quando il telefono chiede cosa fare dopo averlo collegato a una porta USB sconosciuta, lascia «solo ricarica» e non consentire il trasferimento dati.")

# ── v2.11: kontrola súboru APK pred inštaláciou ──
s("apk_button", "Skontrolovať súbor APK", "Check an APK file", "APK-Datei prüfen", "Vérifier un fichier APK", "Revisar un archivo APK", "Controlla un file APK")
s("apk_button_sub", "Pred inštaláciou ukáže, čo v ňom je", "Shows what's inside before you install it", "Zeigt vor der Installation, was drin ist", "Montre ce qu'il contient avant l'installation", "Muestra qué contiene antes de instalarlo", "Mostra cosa contiene prima di installarlo")
s("apk_title", "Kontrola súboru APK", "APK file check", "APK-Datei-Prüfung", "Vérification du fichier APK", "Revisión del archivo APK", "Controllo del file APK")
s("apk_note",
  "Audit nie je antivírus. Ukáže, čo súbor obsahuje a o čo požiada, ale nevie potvrdiť, že je bezpečný. Nič sa neodosiela ani neinštaluje; kópia súboru sa po zatvorení zmaže.",
  "Audit is not an antivirus. It shows what the file contains and what it will ask for, but it can't confirm that it's safe. Nothing is sent or installed; the copy of the file is deleted when you close this.",
  "Audit ist kein Virenscanner. Er zeigt, was die Datei enthält und was sie verlangen wird, kann aber nicht bestätigen, dass sie sicher ist. Nichts wird gesendet oder installiert; die Kopie der Datei wird beim Schließen gelöscht.",
  "Audit n'est pas un antivirus. Il montre ce que contient le fichier et ce qu'il demandera, mais ne peut pas confirmer qu'il est sûr. Rien n'est envoyé ni installé ; la copie du fichier est supprimée à la fermeture.",
  "Audit no es un antivirus. Muestra qué contiene el archivo y qué pedirá, pero no puede confirmar que sea seguro. No se envía ni se instala nada; la copia del archivo se borra al cerrar.",
  "Audit non è un antivirus. Mostra cosa contiene il file e cosa chiederà, ma non può confermare che sia sicuro. Non viene inviato né installato nulla; la copia del file viene eliminata alla chiusura.")
s("apk_reading", "Čítam súbor…", "Reading the file…", "Datei wird gelesen…", "Lecture du fichier…", "Leyendo el archivo…", "Lettura del file…")
s("apk_error",
  "Súbor sa nedá prečítať ako appka. Audit vie skontrolovať jeden súbor .apk, nie balíky .apks ani .xapk.",
  "The file can't be read as an app. Audit can check a single .apk file, not .apks or .xapk bundles.",
  "Die Datei lässt sich nicht als App lesen. Audit kann eine einzelne .apk-Datei prüfen, keine .apks- oder .xapk-Pakete.",
  "Le fichier ne peut pas être lu comme une app. Audit peut vérifier un seul fichier .apk, pas les paquets .apks ni .xapk.",
  "El archivo no se puede leer como una app. Audit puede revisar un solo archivo .apk, no paquetes .apks ni .xapk.",
  "Il file non può essere letto come un'app. Audit può controllare un singolo file .apk, non pacchetti .apks o .xapk.")
s("apk_version", "Verzia %1$s", "Version %1$s", "Version %1$s", "Version %1$s", "Versión %1$s", "Versione %1$s")
s("apk_sig_title", "Podpis", "Signature", "Signatur", "Signature", "Firma", "Firma")
s("apk_sig_test", "Podpísaná verejne známym testovacím kľúčom Androidu. Takým kľúčom vie podpisovať ktokoľvek, takže nevieš, kto appku vytvoril.", "Signed with a publicly known Android test key. Anyone can sign with such a key, so you can't tell who made the app.", "Mit einem öffentlich bekannten Android-Testschlüssel signiert. Damit kann jeder signieren, du weißt also nicht, wer die App erstellt hat.", "Signée avec une clé de test Android connue de tous. N'importe qui peut signer avec, tu ne sais donc pas qui a créé l'app.", "Firmada con una clave de prueba de Android conocida públicamente. Cualquiera puede firmar con ella, así que no sabes quién creó la app.", "Firmata con una chiave di test di Android pubblicamente nota. Chiunque può firmare con essa, quindi non sai chi ha creato l'app.")
s("apk_sig_leaked",
  "Podpísaná kľúčom výrobcu, ktorým bol podľa Googlu podpísaný malvér.",
  "Signed with a manufacturer key that, according to Google, was used to sign malware.",
  "Mit einem Herstellerschlüssel signiert, mit dem laut Google Schadsoftware signiert wurde.",
  "Signée avec une clé de fabricant qui, selon Google, a servi à signer des logiciels malveillants.",
  "Firmada con una clave de fabricante que, según Google, se usó para firmar malware.",
  "Firmata con una chiave del produttore che, secondo Google, è stata usata per firmare malware.")
s("apk_sig_debug",
  "Podpísaná vývojárskym testovacím kľúčom. Takú appku Google Play neprijme a nevieš, kto ju vytvoril.",
  "Signed with a developer test key. Google Play doesn't accept such apps, and you can't tell who made it.",
  "Mit einem Entwickler-Testschlüssel signiert. Google Play nimmt solche Apps nicht an, und du weißt nicht, wer sie erstellt hat.",
  "Signée avec une clé de test de développeur. Google Play n'accepte pas ces apps, et tu ne sais pas qui l'a créée.",
  "Firmada con una clave de prueba de desarrollador. Google Play no acepta estas apps y no sabes quién la creó.",
  "Firmata con una chiave di test da sviluppatore. Google Play non accetta queste app e non sai chi l'ha creata.")
s("apk_sig_same", "Podpísaná tým istým kľúčom ako appka %1$s, ktorú už máš nainštalovanú.", "Signed with the same key as %1$s, which you already have installed.", "Mit demselben Schlüssel signiert wie %1$s, die du bereits installiert hast.", "Signée avec la même clé que %1$s, déjà installée.", "Firmada con la misma clave que %1$s, que ya tienes instalada.", "Firmata con la stessa chiave di %1$s, già installata.")
s("apk_sig_other", "Podpísaná iným kľúčom ako appka %1$s, ktorú už máš. Android takú aktualizáciu odmietne. Ak ťa niekto nabáda pôvodnú appku najprv odinštalovať, je to podozrivé.", "Signed with a different key from %1$s, which you already have. Android will refuse such an update. If someone urges you to uninstall the original app first, that's suspicious.", "Mit einem anderen Schlüssel signiert als %1$s, die du bereits hast. Android lehnt ein solches Update ab. Wenn dich jemand drängt, die Original-App zuerst zu deinstallieren, ist das verdächtig.", "Signée avec une autre clé que %1$s, déjà installée. Android refusera cette mise à jour. Si quelqu'un te pousse à désinstaller d'abord l'app d'origine, c'est suspect.", "Firmada con otra clave distinta de %1$s, que ya tienes. Android rechazará esa actualización. Si alguien insiste en que desinstales antes la app original, es sospechoso.", "Firmata con una chiave diversa da %1$s, già installata. Android rifiuterà questo aggiornamento. Se qualcuno ti spinge a disinstallare prima l'app originale, è sospetto.")
s("apk_sig_unknown",
  "Nepodarilo sa porovnať podpisový kľúč s kľúčom appky %1$s, ktorú už máš. Nevieme povedať, či ide o ten istý kľúč.",
  "Couldn't compare the signing key with the one used by %1$s, which you already have. We can't tell whether it's the same key.",
  "Der Signaturschlüssel konnte nicht mit dem der bereits installierten App %1$s verglichen werden. Ob es derselbe Schlüssel ist, lässt sich nicht sagen.",
  "Impossible de comparer la clé de signature avec celle de l'application %1$s déjà installée. On ne peut pas dire si c'est la même clé.",
  "No se pudo comparar la clave de firma con la de %1$s, que ya tienes. No se puede saber si es la misma clave.",
  "Non è stato possibile confrontare la chiave di firma con quella di %1$s, già installata. Non si può dire se sia la stessa chiave.")
s("apk_twin", "Volá sa rovnako ako systémová appka „%1$s“, ale je to iná appka. Takto sa môže maskovať malvér.", "It has the same name as the system app “%1$s”, but it's a different app. Malware can disguise itself this way.", "Sie heißt genauso wie die System-App „%1$s“, ist aber eine andere App. So kann sich Schadsoftware tarnen.", "Elle porte le même nom que l'app système « %1$s », mais c'est une autre app. Un logiciel malveillant peut se déguiser ainsi.", "Se llama igual que la app del sistema «%1$s», pero es otra app. El malware puede disfrazarse así.", "Ha lo stesso nome dell'app di sistema «%1$s», ma è un'altra app. Il malware può mascherarsi così.")
s("apk_cap_title", "O čo požiada", "What it will ask for", "Was sie verlangen wird", "Ce qu'elle demandera", "Qué pedirá", "Cosa chiederà")
s("apk_a11y", "Obsahuje službu dostupnosti. Ak ju zapneš, môže podľa svojho nastavenia čítať obsah obrazovky a ovládať telefón za teba.", "Contains an accessibility service. If you turn it on, depending on how it's set up, it can read the screen content and control the phone for you.", "Enthält einen Bedienungshilfe-Dienst. Wenn du ihn einschaltest, kann er je nach Einrichtung den Bildschirminhalt lesen und das Telefon für dich steuern.", "Contient un service d'accessibilité. Si tu l'actives, selon sa configuration, il peut lire le contenu de l'écran et contrôler le téléphone à ta place.", "Contiene un servicio de accesibilidad. Si lo activas, según cómo esté configurado, puede leer el contenido de la pantalla y controlar el teléfono por ti.", "Contiene un servizio di accessibilità. Se lo attivi, a seconda di come è configurato, può leggere il contenuto dello schermo e controllare il telefono al posto tuo.")
s("apk_notif", "Obsahuje prístup k upozorneniam. Ak ho povolíš, môže čítať všetky upozornenia, aj kódy z SMS a správ.", "Contains notification access. If you allow it, it can read all notifications, including codes from SMS and messages.", "Enthält einen Benachrichtigungszugriff. Wenn du ihn erlaubst, kann sie alle Benachrichtigungen lesen, auch Codes aus SMS und Nachrichten.", "Contient un accès aux notifications. Si tu l'autorises, elle peut lire toutes les notifications, y compris les codes des SMS et des messages.", "Contiene acceso a las notificaciones. Si lo permites, puede leer todas las notificaciones, también los códigos de SMS y mensajes.", "Contiene l'accesso alle notifiche. Se lo consenti, può leggere tutte le notifiche, anche i codici di SMS e messaggi.")
s("apk_ime",
  "Obsahuje klávesnicu. Ak ju zapneš, môže zbierať všetko, čo na nej píšeš, aj heslá.",
  "Contains a keyboard. If you turn it on, it may collect everything you type with it, including passwords.",
  "Enthält eine Tastatur. Wenn du sie einschaltest, kann sie alles erfassen, was du damit tippst, auch Passwörter.",
  "Contient un clavier. Si tu l'actives, il peut collecter tout ce que tu tapes avec, y compris les mots de passe.",
  "Contiene un teclado. Si lo activas, puede recopilar todo lo que escribes con él, también las contraseñas.",
  "Contiene una tastiera. Se la attivi, può raccogliere tutto ciò che digiti con essa, anche le password.")
s("apk_admin", "Obsahuje správcu zariadenia. Ak mu to povolíš, appka sa bude ťažšie odinštalovať.", "Contains a device admin. If you allow it, the app will be harder to uninstall.", "Enthält einen Geräteadministrator. Wenn du ihn erlaubst, lässt sich die App schwerer deinstallieren.", "Contient un administrateur de l'appareil. Si tu l'autorises, l'app sera plus difficile à désinstaller.", "Contiene un administrador del dispositivo. Si lo permites, la app será más difícil de desinstalar.", "Contiene un amministratore del dispositivo. Se lo consenti, l'app sarà più difficile da disinstallare.")
s("apk_install", "Môže inštalovať ďalšie appky (s tvojím súhlasom).", "Can install other apps (with your consent).", "Kann weitere Apps installieren (mit deiner Zustimmung).", "Peut installer d'autres apps (avec ton accord).", "Puede instalar otras apps (con tu permiso).", "Può installare altre app (con il tuo consenso).")
s("apk_overlay", "Môže požiadať o kreslenie cez iné appky.", "Can ask to draw over other apps.", "Kann darum bitten, über anderen Apps einzublenden.", "Peut demander à s'afficher par-dessus d'autres apps.", "Puede pedir mostrarse sobre otras apps.", "Può chiedere di sovrapporsi ad altre app.")
s("apk_combo", "Služba dostupnosti spolu s kreslením cez appky alebo čítaním SMS je kombinácia, ktorú zneužíva bankový malvér. Službu dostupnosti používajú aj niektoré legitímne appky, napríklad správcovia hesiel.", "An accessibility service together with drawing over apps or reading SMS is a combination abused by banking malware. Some legitimate apps, such as password managers, also use an accessibility service.", "Ein Bedienungshilfe-Dienst zusammen mit Einblenden über Apps oder SMS-Lesen ist eine Kombination, die Banking-Schadsoftware missbraucht. Auch manche seriöse Apps wie Passwortmanager nutzen einen Bedienungshilfe-Dienst.", "Un service d'accessibilité combiné à l'affichage par-dessus les apps ou à la lecture des SMS est une combinaison exploitée par les malwares bancaires. Certaines apps légitimes, comme les gestionnaires de mots de passe, utilisent aussi un service d'accessibilité.", "Un servicio de accesibilidad junto con mostrarse sobre otras apps o leer SMS es una combinación que usa el malware bancario. Algunas apps legítimas, como los gestores de contraseñas, también usan un servicio de accesibilidad.", "Un servizio di accessibilità insieme alla sovrapposizione ad altre app o alla lettura degli SMS è una combinazione sfruttata dal malware bancario. Anche alcune app legittime, come i gestori di password, usano un servizio di accessibilità.")
s("apk_perms", "Citlivé povolenia: %1$s", "Sensitive permissions: %1$s", "Sensible Berechtigungen: %1$s", "Autorisations sensibles : %1$s", "Permisos sensibles: %1$s", "Autorizzazioni sensibili: %1$s")
s("apk_perms_none",
  "Nežiada žiadne z citlivých povolení (poloha, kontakty, mikrofón, kamera, SMS a ďalšie).",
  "Asks for none of the sensitive permissions (location, contacts, microphone, camera, SMS and others).",
  "Verlangt keine der sensiblen Berechtigungen (Standort, Kontakte, Mikrofon, Kamera, SMS und weitere).",
  "Ne demande aucune des autorisations sensibles (position, contacts, micro, caméra, SMS et autres).",
  "No pide ninguno de los permisos sensibles (ubicación, contactos, micrófono, cámara, SMS y otros).",
  "Non chiede nessuna delle autorizzazioni sensibili (posizione, contatti, microfono, fotocamera, SMS e altre).")
s("apk_trackers_title", "Sledovacie knižnice", "Tracking libraries", "Tracking-Bibliotheken", "Bibliothèques de pistage", "Bibliotecas de rastreo", "Librerie di tracciamento")
s("apk_trackers", "V kóde: %1$s", "In the code: %1$s", "Im Code: %1$s", "Dans le code : %1$s", "En el código: %1$s", "Nel codice: %1$s")
s("apk_trackers_none",
  "V kóde sa nenašla žiadna zo známych sledovacích knižníc. Zoznam nie je úplný.",
  "None of the known tracking libraries were found in the code. The list isn't complete.",
  "Im Code wurde keine der bekannten Tracking-Bibliotheken gefunden. Die Liste ist nicht vollständig.",
  "Aucune des bibliothèques de pistage connues n'a été trouvée dans le code. La liste n'est pas complète.",
  "No se encontró ninguna de las bibliotecas de rastreo conocidas en el código. La lista no es completa.",
  "Nel codice non è stata trovata nessuna delle librerie di tracciamento note. L'elenco non è completo.")
s("apk_nocode",
  "Kód appky sa nedá prečítať, takže knižnice audit nevie zistiť.",
  "The app's code can't be read, so Audit can't tell which libraries it uses.",
  "Der Code der App lässt sich nicht lesen, daher kann Audit die Bibliotheken nicht feststellen.",
  "Le code de l'app ne peut pas être lu ; Audit ne peut donc pas savoir quelles bibliothèques elle utilise.",
  "El código de la app no se puede leer, así que Audit no puede saber qué bibliotecas usa.",
  "Il codice dell'app non può essere letto, quindi Audit non può sapere quali librerie usa.")

# ── v2.11: tip 25 (NBÚ, Polícia SR + SLSP, ESET NGate) ──
s("tip_25_t",
  "Kartu k telefónu na pokyn neprikladaj",
  "Don't hold your card to the phone on request",
  "Halte deine Karte nicht auf Aufforderung ans Telefon",
  "Ne pose pas ta carte contre le téléphone sur demande",
  "No acerques la tarjeta al teléfono si te lo piden",
  "Non avvicinare la carta al telefono su richiesta")
s("tip_25_b",
  "Ak ťa volajúci, správa alebo appka vyzve, aby si priložil platobnú kartu k telefónu a zadal PIN, je to podvod. Falošná appka tak prečíta kartu a útočník s ňou na diaľku platí alebo vyberá z bankomatu. Banka ani polícia to nikdy nežiada; polož a zavolaj banke na číslo z karty.",
  "If a caller, message or app asks you to hold your payment card to the phone and enter your PIN, it's a scam. A fake app reads the card that way, and the attacker uses it remotely to pay or withdraw cash. Your bank and the police never ask for this; hang up and call your bank on the number on your card.",
  "Wenn dich ein Anrufer, eine Nachricht oder eine App auffordert, deine Bankkarte ans Telefon zu halten und die PIN einzugeben, ist das Betrug. Eine gefälschte App liest so die Karte aus, und der Angreifer bezahlt damit aus der Ferne oder hebt Geld ab. Deine Bank und die Polizei verlangen das nie; leg auf und ruf deine Bank unter der Nummer auf der Karte an.",
  "Si un appelant, un message ou une app te demande de coller ta carte bancaire au téléphone et de saisir ton code, c'est une arnaque. Une fausse app lit ainsi la carte, et l'escroc s'en sert à distance pour payer ou retirer de l'argent. Ta banque et la police ne le demandent jamais ; raccroche et appelle ta banque au numéro inscrit sur la carte.",
  "Si te llaman, o un mensaje o una app te piden que acerques la tarjeta al teléfono y escribas el PIN, es una estafa. Una app falsa lee así la tarjeta y el atacante la usa a distancia para pagar o sacar dinero. Tu banco y la policía nunca lo piden; cuelga y llama al banco al número de la tarjeta.",
  "Se una persona al telefono, un messaggio o un'app ti chiede di avvicinare la carta al telefono e inserire il PIN, è una truffa. Un'app falsa legge così la carta e il truffatore la usa a distanza per pagare o prelevare. La tua banca e le forze dell'ordine non te lo chiederanno mai; riattacca e chiama la banca al numero sulla carta.")

# ── v2.12: tip 26 (zdroje v audit-tipy.md) ──
s("tip_26_t",
  "Na číslo zo správy o platbe nevolaj",
  "Don't call the number in a payment alert",
  "Ruf nicht die Nummer aus einer Nachricht über eine verdächtige Zahlung an",
  "N'appelle pas le numéro d'une alerte de paiement",
  "No llames al número de una alerta sobre un cargo sospechoso",
  "Non chiamare il numero di un avviso su un pagamento sospetto")
s("tip_26_b",
  "Podvodná SMS alebo e-mail hlási podozrivú platbu a dá ti číslo, na ktoré máš hneď zavolať. Ozve sa podvodník, nie banka, aj keď správa vyzerá, že prišla od banky. Platbu si pozri v bankovej appke a banke zavolaj na číslo z karty alebo z jej webu.",
  "A scam text or email reports a suspicious payment and gives you a number to call right away. A scammer answers, not your bank, even if the message seems to come from your bank. Check the payment in your banking app and call your bank at the number printed on your card or listed on its website.",
  "Eine betrügerische SMS oder E-Mail meldet eine verdächtige Zahlung und nennt eine Nummer, die du sofort anrufen sollst. Dort meldet sich ein Betrüger, nicht deine Bank – auch wenn die Nachricht scheinbar von deiner Bank kommt. Prüfe die Zahlung in deiner Banking-App und ruf deine Bank unter der Nummer auf deiner Karte oder ihrer Website an.",
  "Un SMS ou un e-mail frauduleux signale un paiement suspect et te donne un numéro à appeler tout de suite. C'est un escroc qui répond, pas ta banque, même si le message semble venir de ta banque. Vérifie le paiement dans l'app de ta banque et appelle ta banque au numéro inscrit sur ta carte ou sur son site.",
  "Un SMS o correo fraudulento avisa de un cargo sospechoso y te da un número para llamar enseguida. Contesta un estafador, no tu banco, aunque el mensaje parezca venir de tu banco. Revisa el cargo en la app de tu banco y llama a tu banco al número que aparece en tu tarjeta o en su web.",
  "Un SMS o un'e-mail truffa segnala un pagamento sospetto e ti dà un numero da chiamare subito. Risponde un truffatore, non la tua banca, anche se il messaggio sembra arrivare dalla tua banca. Controlla il pagamento nell'app della banca e chiama la banca al numero sulla tua carta o sul suo sito.")

# ── v2.13: tip 27 a zdroje tipov (variant A, len názov; zdroje v audit-tipy.md) ──
s("tip_27_t",
  "Pri QR kóde si najprv skontroluj adresu",
  "Check the web address before opening a QR code link",
  "Prüfe die Webadresse, bevor du einen QR-Code-Link öffnest",
  "Vérifie l'adresse web avant d'ouvrir le lien d'un QR code",
  "Comprueba la dirección web antes de abrir el enlace de un código QR",
  "Controlla l'indirizzo web prima di aprire il link di un codice QR")
s("tip_27_b",
  "Podvodníci prelepujú QR kódy na parkomatoch alebo lepia na autá nálepky s QR kódom ako od úradu. Po naskenovaní si pred otvorením skontroluj adresu, ktorú ti telefón ukáže. Ak si nie si istý, nezadávaj kartu ani osobné údaje a radšej otvor appku alebo web sám.",
  "Scammers stick fake QR codes over the real ones on parking meters, or put QR stickers on cars that look like they're from an authority. After scanning, check the web address your phone shows you before you open the link. If you're not sure, don't enter your card or personal details, and open the app or website yourself instead.",
  "Betrüger überkleben QR-Codes an Parkautomaten oder kleben QR-Aufkleber an Autos, die wie von einer Behörde aussehen. Prüfe nach dem Scannen die Webadresse, die dein Telefon anzeigt, bevor du den Link öffnest. Wenn du unsicher bist, gib keine Karten- oder persönlichen Daten ein und öffne die App oder Website lieber selbst.",
  "Des escrocs collent de faux QR codes sur les horodateurs ou des autocollants avec QR code sur les voitures, comme s'ils venaient d'une administration. Après le scan, vérifie l'adresse web affichée par ton téléphone avant d'ouvrir le lien. En cas de doute, ne saisis ni ta carte ni tes données personnelles, et ouvre plutôt l'app ou le site toi-même.",
  "Los estafadores pegan códigos QR falsos sobre los de los parquímetros o ponen en los coches pegatinas con QR que parecen de una administración. Después de escanear, comprueba la dirección web que te muestra el teléfono antes de abrir el enlace. Si no estás seguro, no introduzcas la tarjeta ni datos personales, y abre tú mismo la app o la web.",
  "I truffatori incollano codici QR falsi sui parcometri o attaccano sulle auto adesivi con QR che sembrano di un ente pubblico. Dopo la scansione, controlla l'indirizzo web che ti mostra il telefono prima di aprire il link. Se non sei sicuro, non inserire la carta né dati personali e apri tu stesso l'app o il sito.")
s("tip_source",
  "Zdroj: %1$s",
  "Source: %1$s",
  "Quelle: %1$s",
  "Source : %1$s",
  "Fuente: %1$s",
  "Fonte: %1$s")
s("src_google",
  "Google Pomocník",
  "Google Help",
  "Google-Hilfe",
  "Aide Google",
  "Ayuda de Google",
  "Guida di Google")
s("src_google_notes",
  "Google, poznámky k aktualizáciám systému",
  "Google System Release Notes",
  "Google-Systemupdates: Versionshinweise",
  "Notes de version du système Google",
  "Notas de la versión del sistema de Google",
  "Note di rilascio del sistema Google")
s("src_vendor",
  "pomocník výrobcu (Xiaomi, Huawei)",
  "manufacturer help (Xiaomi, Huawei)",
  "Hilfe des Herstellers (Xiaomi, Huawei)",
  "aide du fabricant (Xiaomi, Huawei)",
  "ayuda del fabricante (Xiaomi, Huawei)",
  "guida del produttore (Xiaomi, Huawei)")
s("src_nsa",
  "NSA (USA)",
  "NSA (USA)",
  "NSA (USA)",
  "NSA (États-Unis)",
  "NSA (EE. UU.)",
  "NSA (USA)")
s("src_bsi",
  "BSI (Nemecko)",
  "BSI (Germany)",
  "BSI",
  "BSI (Allemagne)",
  "BSI (Alemania)",
  "BSI (Germania)")
s("src_eba",
  "EBA (Európsky orgán pre bankovníctvo)",
  "EBA (European Banking Authority)",
  "EBA (Europäische Bankenaufsichtsbehörde)",
  "ABE (Autorité bancaire européenne)",
  "ABE (Autoridad Bancaria Europea)",
  "ABE (Autorità bancaria europea)")
s("src_skcert",
  "SK-CERT",
  "SK-CERT (Slovakia)",
  "SK-CERT (Slowakei)",
  "SK-CERT (Slovaquie)",
  "SK-CERT (Eslovaquia)",
  "SK-CERT (Slovacchia)")
s("src_csirt",
  "CSIRT.SK",
  "CSIRT.SK (Slovakia)",
  "CSIRT.SK (Slowakei)",
  "CSIRT.SK (Slovaquie)",
  "CSIRT.SK (Eslovaquia)",
  "CSIRT.SK (Slovacchia)")
s("src_nbu",
  "NBÚ",
  "NBÚ (Slovak National Security Authority)",
  "NBÚ (Slowakische Nationale Sicherheitsbehörde)",
  "NBÚ (Autorité nationale de sécurité slovaque)",
  "NBÚ (Autoridad Nacional de Seguridad de Eslovaquia)",
  "NBÚ (Autorità nazionale per la sicurezza slovacca)")
s("src_police",
  "Polícia SR",
  "Slovak Police",
  "Slowakische Polizei",
  "Police slovaque",
  "Policía de Eslovaquia",
  "Polizia slovacca")

# ── v2.10: tip 24 (zdroje v audit-tipy.md) ──
s("tip_24_t",
  "Dohodni si s rodinou bezpečnostné heslo",
  "Agree on a family safe word",
  "Vereinbare ein Familien-Codewort",
  "Choisis avec ta famille un mot secret",
  "Acuerda una palabra clave con tu familia",
  "Concorda con i tuoi familiari una parola segreta")
s("tip_24_b",
  "Podvodníci sa vydávajú za vnuka či dieťa v núdzi a hlas aj číslo vedia napodobniť. Dohodni si s najbližšími slovo, ktoré poznáte len vy, a pri nečakanej prosbe o peniaze nech ho povie volajúci, nenapovedaj mu. Istejšie je zložiť a zavolať na číslo, ktoré máš uložené.",
  "Scammers pose as a grandchild or a child in trouble, and both the voice and the number can be faked. Agree with your family on a word only you know, and when someone unexpectedly asks for money, let the caller say it, don't give hints. Safer still: hang up and call the number you have saved.",
  "Betrüger geben sich als Enkel oder Kind in Not aus, Stimme und Nummer lassen sich fälschen. Vereinbare mit deinen Nächsten ein Wort, das nur ihr kennt, und lass es bei einer unerwarteten Bitte um Geld den Anrufer sagen, ohne Hinweise. Noch sicherer: auflegen und die gespeicherte Nummer anrufen.",
  "Des escrocs se font passer pour un petit-enfant ou un enfant en détresse, et la voix comme le numéro peuvent être imités. Mets-toi d'accord avec tes proches sur un mot que vous seuls connaissez et, face à une demande d'argent inattendue, laisse l'appelant le dire sans l'aider. Plus sûr encore : raccroche et appelle le numéro enregistré.",
  "Los estafadores se hacen pasar por un nieto o un hijo en apuros, y la voz y el número se pueden imitar. Acuerda con los tuyos una palabra que solo conozcáis vosotros y, ante una petición de dinero inesperada, que la diga quien llama, sin pistas. Aún más seguro: cuelga y llama al número que tienes guardado.",
  "I truffatori si fingono nipoti o figli in difficoltà, e voce e numero si possono imitare. Concorda con i tuoi cari una parola che conoscete solo voi e, davanti a una richiesta di soldi inattesa, falla dire a chi chiama, senza suggerimenti. Ancora più sicuro: riattacca e chiama il numero che hai salvato.")

# ── v2.10: Kto drží kľúče (predvolené appky) ──
s("def_title", "Kto drží kľúče", "Who holds the keys", "Wer die Schlüssel hat", "Qui détient les clés", "Quién tiene las llaves", "Chi ha le chiavi")
s("def_note",
  "Predvolené appky vybavujú citlivé úlohy. Ak tu vidíš appku, ktorú si nevyberal, pozri si ju. Audit nevie zistiť, kto a kedy ju nastavil. Zmeniť ich môžeš v nastaveniach telefónu: vyhľadaj „predvolené aplikácie“ (napíš to do vyhľadávacieho políčka) alebo pozri návod k telefónu.",
  "Default apps handle sensitive tasks. If you see an app here you didn't choose, take a look at it. Audit can't tell who set it or when. To change them, search the phone's settings for “default apps” (type it into the search field) or check your phone's manual.",
  "Standard-Apps erledigen heikle Aufgaben. Wenn du hier eine App siehst, die du nicht ausgewählt hast, sieh sie dir an. Audit kann nicht feststellen, wer sie wann eingestellt hat. Ändern kannst du sie in den Einstellungen des Telefons: Suche nach „Standard-Apps“ (ins Suchfeld eingeben) oder sieh in der Anleitung deines Telefons nach.",
  "Les apps par défaut gèrent des tâches sensibles. Si tu vois ici une app que tu n'as pas choisie, jette un œil. Audit ne peut pas savoir qui l'a définie ni quand. Pour les changer, recherche « applis par défaut » dans les paramètres du téléphone (tape-le dans le champ de recherche) ou consulte le manuel du téléphone.",
  "Las apps predeterminadas se encargan de tareas delicadas. Si ves aquí una app que no elegiste, échale un vistazo. Audit no puede saber quién la configuró ni cuándo. Para cambiarlas, busca «aplicaciones predeterminadas» en los ajustes del teléfono (escríbelo en el campo de búsqueda) o consulta el manual del teléfono.",
  "Le app predefinite svolgono compiti delicati. Se qui vedi un'app che non hai scelto, dai un'occhiata. Audit non può sapere chi l'ha impostata né quando. Per cambiarle, cerca «app predefinite» nelle impostazioni del telefono (scrivilo nel campo di ricerca) o consulta il manuale del telefono.")
s("def_browser", "Prehliadač", "Browser", "Browser", "Navigateur", "Navegador", "Browser")
s("def_browser_what", "Otvára odkazy z iných appiek.", "Opens links from other apps.", "Öffnet Links aus anderen Apps.", "Ouvre les liens venant d'autres apps.", "Abre los enlaces de otras apps.", "Apre i link delle altre app.")
s("def_sms", "SMS", "SMS", "SMS", "SMS", "SMS", "SMS")
s("def_sms_what", "Prijíma a odosiela SMS, aj kódy z banky.", "Receives and sends SMS, including codes from your bank.", "Empfängt und sendet SMS, auch Codes deiner Bank.", "Reçoit et envoie les SMS, y compris les codes de ta banque.", "Recibe y envía SMS, también los códigos del banco.", "Riceve e invia gli SMS, anche i codici della banca.")
s("def_dialer", "Telefón", "Phone", "Telefon", "Téléphone", "Teléfono", "Telefono")
s("def_dialer_what", "Spravuje hovory.", "Handles calls.", "Verwaltet Anrufe.", "Gère les appels.", "Gestiona las llamadas.", "Gestisce le chiamate.")
s("def_home", "Domovská obrazovka", "Home screen", "Startbildschirm", "Écran d'accueil", "Pantalla de inicio", "Schermata Home")
s("def_home_what", "Zobrazuje plochu a spúšťa appky.", "Shows the home screen and launches apps.", "Zeigt den Startbildschirm und startet Apps.", "Affiche l'écran d'accueil et lance les apps.", "Muestra la pantalla de inicio y abre las apps.", "Mostra la schermata Home e avvia le app.")
s("def_ime", "Klávesnica", "Keyboard", "Tastatur", "Clavier", "Teclado", "Tastiera")
s("def_ime_what", "Môže zbierať všetko, čo na nej píšeš, aj heslá.", "May be able to collect all the text you type with it, including passwords.", "Kann alles erfassen, was du damit tippst, auch Passwörter.", "Peut collecter tout ce que tu tapes avec, y compris les mots de passe.", "Puede recopilar todo lo que escribes con él, también las contraseñas.", "Può raccogliere tutto ciò che digiti con essa, anche le password.")
s("def_assist", "Asistent", "Assistant", "Assistent", "Assistant", "Asistente", "Assistente")
s("def_assist_what", "Keď ho vyvoláš, môže dostať obsah obrazovky a tvoj hlas.", "When you call it up, it can get the screen content and your voice.", "Wenn du ihn aufrufst, kann er den Bildschirminhalt und deine Stimme bekommen.", "Quand tu l'appelles, il peut recevoir le contenu de l'écran et ta voix.", "Cuando lo llamas, puede recibir el contenido de la pantalla y tu voz.", "Quando lo richiami, può ricevere il contenuto dello schermo e la tua voce.")
s("def_none", "nenastavené", "not set", "nicht festgelegt", "non défini", "sin configurar", "non impostato")

# ── v2.9: tipy 22–23 (zdroje v audit-tipy.md) ──
s("tip_22_t",
  "Obrazovku nezdieľaj s volajúcim",
  "Don't share your screen with a caller",
  "Bildschirm nicht mit Anrufern teilen",
  "Ne partage pas ton écran avec un appelant",
  "No compartas la pantalla con quien te llama",
  "Non condividere lo schermo con chi ti chiama")
s("tip_22_b",
  "Ak ťa niekto sám kontaktuje kvôli problému s účtom, nezdieľaj s ním obrazovku a na jeho pokyn si neinštaluj appku na vzdialenú pomoc. Počas zdieľania vidí aj to, čo píšeš do bankovej appky. Banka ťa o to nikdy nepožiada; ak potrebuješ pomoc, kontakt na firmu si vyhľadaj sám.",
  "If someone contacts you out of the blue about a problem with your account, don't share your screen and don't install a remote help app because they tell you to. While sharing, they also see what you type into your banking app. Your bank will never ask for this; if you need help, look up the company's contact yourself.",
  "Wenn dich jemand von sich aus wegen eines Problems mit deinem Konto kontaktiert, teile nicht deinen Bildschirm und installiere auf seine Anweisung keine Fernwartungs-App. Beim Teilen sieht er auch, was du in deine Banking-App eingibst. Deine Bank verlangt das nie; wenn du Hilfe brauchst, such den Kontakt der Firma selbst heraus.",
  "Si quelqu'un te contacte de lui-même pour un problème de compte, ne partage pas ton écran et n'installe pas d'appli d'assistance à distance sur ses instructions. Pendant le partage, il voit aussi ce que tu tapes dans ton appli bancaire. Ta banque ne te le demandera jamais ; si tu as besoin d'aide, cherche toi-même le contact de l'entreprise.",
  "Si alguien te contacta por su cuenta por un problema con tu cuenta, no compartas la pantalla ni instales una app de asistencia remota porque te lo pida. Mientras compartes, ve también lo que escribes en la app del banco. Tu banco nunca te lo pedirá; si necesitas ayuda, busca tú mismo el contacto de la empresa.",
  "Se qualcuno ti contatta di sua iniziativa per un problema con il tuo conto, non condividere lo schermo e non installare un'app di assistenza remota su sua indicazione. Durante la condivisione vede anche ciò che digiti nell'app della banca. La tua banca non te lo chiederà mai; se hai bisogno di aiuto, cerca tu il contatto dell'azienda.")
s("tip_23_t",
  "Upozornenia na neznámy lokátor",
  "Unknown tracker alerts",
  "Warnungen vor unbekannten Trackern",
  "Alertes de traceur inconnu",
  "Alertas de rastreadores desconocidos",
  "Avvisi sui tracker sconosciuti")
s("tip_23_b",
  "Android vie upozorniť na neznámy Bluetooth lokátor, ktorý sa pohybuje s tebou, no len pri podporovaných typoch. Upozornenie si pozri včas, po 48 hodinách sa maže; údaje o ňom podľa Googlu neopustia telefón. Vypnutie Bluetooth majiteľovi nezabráni lokátor nájsť. Vyhľadaj v nastaveniach „lokátory“.",
  "Android can warn you about an unknown Bluetooth tracker moving with you, but only for supported types. Check the alert in time: it's deleted after 48 hours; according to Google, the data about it never leaves your phone. Turning off Bluetooth won't stop the owner from finding the tracker. Search the settings for “tracker”.",
  "Android kann dich vor einem unbekannten Bluetooth-Tracker warnen, der sich mit dir bewegt – aber nur bei unterstützten Typen. Sieh dir die Warnung rechtzeitig an, nach 48 Stunden wird sie gelöscht; laut Google verlassen die Daten dazu das Telefon nicht. Bluetooth auszuschalten hindert den Besitzer nicht daran, den Tracker zu finden. Suche in den Einstellungen nach „Tracker“.",
  "Android peut t'avertir d'un traceur Bluetooth inconnu qui se déplace avec toi, mais seulement pour les types pris en charge. Consulte l'alerte à temps : elle est supprimée après 48 heures ; selon Google, ces données ne quittent pas ton téléphone. Désactiver le Bluetooth n'empêche pas le propriétaire de localiser le traceur. Recherche « traceur » dans les paramètres.",
  "Android puede avisarte de un rastreador Bluetooth desconocido que se mueve contigo, pero solo de los tipos compatibles. Mira el aviso a tiempo: se borra a las 48 horas; según Google, esos datos no salen del teléfono. Desactivar el Bluetooth no impide que el dueño encuentre el rastreador. Busca «rastreadores» en los ajustes.",
  "Android può avvisarti di un tracker Bluetooth sconosciuto che si sposta con te, ma solo per i tipi supportati. Guarda l'avviso in tempo: viene eliminato dopo 48 ore; secondo Google, questi dati non lasciano il telefono. Spegnere il Bluetooth non impedisce al proprietario di trovare il tracker. Cerca «tracker» nelle impostazioni.")

# ── v2.9: novinky s robotom ──
s("news_button", "Novinky", "What's new", "Neuigkeiten", "Nouveautés", "Novedades", "Novità")
s("news_next", "Ďalej", "Next", "Weiter", "Suivant", "Siguiente", "Avanti")
s("news_skip", "Preskočiť", "Skip", "Überspringen", "Passer", "Omitir", "Salta")
s("news_robot_desc", "Robot plainkit. audit", "plainkit. audit robot", "Roboter von plainkit. audit", "Robot de plainkit. audit", "Robot de plainkit. audit", "Robot di plainkit. audit")
s("news_hello",
  "Ahoj, som robot z plainkit. audit. Po každej aktualizácii ti poviem, čo je nové. Ťukni a pokračujem.",
  "Hi, I'm the plainkit. audit robot. After every update I'll tell you what's new. Tap and I'll go on.",
  "Hallo, ich bin der Roboter von plainkit. audit. Nach jedem Update erzähle ich dir, was neu ist. Tippe, dann geht's weiter.",
  "Salut, je suis le robot de plainkit. audit. Après chaque mise à jour, je te dis ce qui est nouveau. Touche l'écran pour continuer.",
  "Hola, soy el robot de plainkit. audit. Después de cada actualización te cuento las novedades. Toca y sigo.",
  "Ciao, sono il robot di plainkit. audit. Dopo ogni aggiornamento ti racconto le novità. Tocca e continuo.")
# ── v2.14 ──
s("trk_google_ima",
  "Google (USA) — prehráva reklamy vo videách a meria ich (Interactive Media Ads); podľa Googlu zbiera aj identifikátory zariadenia.",
  "Google (USA) — plays and measures ads in videos (Interactive Media Ads); according to Google it also collects device identifiers.",
  "Google (USA) — spielt Werbung in Videos aus und misst sie (Interactive Media Ads); laut Google erfasst es auch Gerätekennungen.",
  "Google (États-Unis) — diffuse et mesure les publicités dans les vidéos (Interactive Media Ads) ; selon Google, la bibliothèque collecte aussi des identifiants de l'appareil.",
  "Google (EE. UU.) — reproduce y mide anuncios en vídeos (Interactive Media Ads); según Google, también recopila identificadores del dispositivo.",
  "Google (USA) — riproduce e misura gli annunci nei video (Interactive Media Ads); secondo Google raccoglie anche identificatori del dispositivo.")
s("trk_npaw",
  "NPAW (Španielsko) — meria sledovanie videa: čo pozeráš, ako dlho a v akej kvalite (Youbora).",
  "NPAW (Spain) — measures video viewing: what you watch, for how long and in what quality (Youbora).",
  "NPAW (Spanien) — misst, wie Videos angesehen werden: was du schaust, wie lange und in welcher Qualität (Youbora).",
  "NPAW (Espagne) — mesure le visionnage des vidéos : ce que tu regardes, combien de temps et en quelle qualité (Youbora).",
  "NPAW (España) — mide cómo se ven los vídeos: qué ves, durante cuánto tiempo y con qué calidad (Youbora).",
  "NPAW (Spagna) — misura la visione dei video: cosa guardi, per quanto tempo e con quale qualità (Youbora).")
s("no_trackers_own_code",
  "Trackery sú knižnice cudzích firiem. Čo appka zbiera pre vlastnú firmu, sa v kóde rozoznať nedá — pozri jej „Bezpečnosť údajov“ v Obchode Play.",
  "Trackers are libraries from other companies. What the app collects for its own company can't be recognized in the code — see its “Data safety” section on Google Play.",
  "Tracker sind Bibliotheken fremder Firmen. Was die App für das eigene Unternehmen erhebt, lässt sich im Code nicht erkennen — sieh dir ihre „Datensicherheit“ bei Google Play an.",
  "Les traceurs sont des bibliothèques d'autres entreprises. Ce que l'app collecte pour sa propre entreprise ne se reconnaît pas dans le code — consulte sa section « Sécurité des données » sur Google Play.",
  "Los rastreadores son bibliotecas de otras empresas. Lo que la app recopila para su propia empresa no se puede reconocer en el código: consulta su sección «Seguridad de los datos» en Google Play.",
  "I tracker sono librerie di altre aziende. Ciò che l'app raccoglie per la propria azienda non si riconosce nel codice — guarda la sua sezione «Sicurezza dei dati» su Google Play.")
s("wait_for_scan",
  "Počkaj, kým skončí skenovanie.",
  "Wait until the scan finishes.",
  "Warte, bis der Scan fertig ist.",
  "Attends la fin de l'analyse.",
  "Espera a que termine el análisis.",
  "Aspetta che l'analisi finisca.")
s("revoke_perms", "Odobrať povolenia", "Remove permissions", "Berechtigungen entziehen", "Retirer des autorisations", "Quitar permisos", "Rimuovi autorizzazioni")
s("tip_28_t",
  "Pred predajom telefón obnov do výrobných nastavení",
  "Factory reset your phone before you sell it",
  "Setze dein Telefon vor dem Verkauf auf Werkseinstellungen zurück",
  "Rétablis la configuration d'usine avant de vendre ton téléphone",
  "Restablece el estado de fábrica antes de vender el teléfono",
  "Ripristina le impostazioni di fabbrica prima di vendere il telefono")
s("tip_28_b",
  "Než starý telefón predáš, daruješ alebo odnesieš do zberu, zálohuj si, čo chceš ponechať, a vyber SIM aj pamäťovú kartu. Potom obnov výrobné nastavenia, mazať fotky a appky po jednom nestačí. V nastaveniach telefónu vyhľadaj „obnoviť“, „reset“ alebo „vymazať“ (napíš to do vyhľadávacieho políčka) alebo pozri návod k telefónu. Predtým si over, že poznáš heslo k účtu Google.",
  "Before you sell, give away or recycle your old phone, back up what you want to keep and take out the SIM and memory card. Then do a factory reset; deleting photos and apps one by one isn't enough. In your phone's settings, search for “reset” or “factory” (type it into the search box) or check the phone's manual. Before that, make sure you know your Google Account password.",
  "Bevor du dein altes Telefon verkaufst, verschenkst oder entsorgst, sichere, was du behalten willst, und nimm SIM- und Speicherkarte heraus. Setze es dann auf Werkseinstellungen zurück; Fotos und Apps einzeln zu löschen reicht nicht. Suche in den Einstellungen nach „zurücksetzen“ (ins Suchfeld eingeben) oder sieh in der Anleitung des Telefons nach. Prüfe vorher, ob du das Passwort deines Google-Kontos kennst.",
  "Avant de vendre, donner ou recycler ton ancien téléphone, sauvegarde ce que tu veux garder et retire la carte SIM et la carte mémoire. Rétablis ensuite la configuration d'usine ; supprimer photos et apps une par une ne suffit pas. Dans les paramètres, recherche « réinitialiser » ou « usine » (tape-le dans le champ de recherche) ou consulte le manuel du téléphone. Avant cela, vérifie que tu connais le mot de passe de ton compte Google.",
  "Antes de vender, regalar o reciclar tu teléfono viejo, haz una copia de lo que quieras conservar y saca la SIM y la tarjeta de memoria. Después restablece el estado de fábrica; borrar fotos y apps una a una no basta. En los ajustes, busca «restablecer» (escríbelo en el cuadro de búsqueda) o consulta el manual del teléfono. Antes, comprueba que sabes la contraseña de tu cuenta de Google.",
  "Prima di vendere, regalare o riciclare il vecchio telefono, fai il backup di ciò che vuoi tenere e togli la SIM e la scheda di memoria. Poi ripristina le impostazioni di fabbrica; cancellare foto e app una alla volta non basta. Nelle impostazioni cerca «ripristino» (scrivilo nel campo di ricerca) o consulta il manuale del telefono. Prima verifica di conoscere la password del tuo account Google.")

# PRI KAŽDOM VYDANÍ PREPÍSAŤ: novinky danej verzie, odseky oddelené prázdnym riadkom (\n\n) = jedna bublina
s("news_text",
  "Nové vo v2.14: audit pozná ďalšie knižnice, napríklad reklamy vo videách od Googlu a meranie sledovania videa. Spolu ich je 160.\n\nKeď appka nemá žiadny známy tracker, pripomeniem, čo audit nevidí: čo appka zbiera pre vlastnú firmu, nájdeš v jej „Bezpečnosti údajov“ v Obchode Play.\n\nPri appke s udeleným citlivým prístupom je teraz tlačidlo Odobrať povolenia. Pribudol aj tip, ako pripraviť telefón na predaj.\n\nMáš nápad alebo tip? Napíš ho do hodnotenia v obchode alebo na GitHub, kde sa o ňom dá aj debatovať.",
  "New in v2.14: the audit knows more libraries, for example Google's video ads and video viewing analytics. That makes 160 in total.\n\nWhen an app has no known tracker, I'll remind you what the audit can't see: what the app collects for its own company is listed in its “Data safety” section on Google Play.\n\nApps with sensitive access granted now have a Remove permissions button. There's also a new tip on getting your phone ready to sell.\n\nGot an idea or a tip? Write it in a review in the store or on GitHub, where it can also be discussed.",
  "Neu in v2.14: Das Audit kennt weitere Bibliotheken, zum Beispiel Videowerbung von Google und die Messung, wie Videos angesehen werden. Insgesamt sind es 160.\n\nWenn eine App keinen bekannten Tracker hat, erinnere ich dich daran, was das Audit nicht sieht: Was die App für das eigene Unternehmen erhebt, steht in ihrem Abschnitt „Datensicherheit“ bei Google Play.\n\nBei Apps mit erteiltem sensiblem Zugriff gibt es jetzt die Schaltfläche Berechtigungen entziehen. Außerdem gibt es einen neuen Tipp, wie du dein Telefon für den Verkauf vorbereitest.\n\nHast du eine Idee oder einen Tipp? Schreib ihn in eine Bewertung im Store oder auf GitHub, wo man auch darüber diskutieren kann.",
  "Nouveau dans la v2.14 : l'audit reconnaît d'autres bibliothèques, par exemple les publicités vidéo de Google et la mesure du visionnage des vidéos. Cela fait 160 au total.\n\nQuand une app n'a aucun traceur connu, je te rappelle ce que l'audit ne voit pas : ce que l'app collecte pour sa propre entreprise figure dans sa section « Sécurité des données » sur Google Play.\n\nLes apps avec un accès sensible accordé ont maintenant un bouton Retirer des autorisations. Il y a aussi un nouveau conseil pour préparer ton téléphone avant de le vendre.\n\nTu as une idée ou un conseil ? Écris-le dans un avis sur le store ou sur GitHub, où l'on peut aussi en discuter.",
  "Novedad en la v2.14: la auditoría reconoce más bibliotecas, por ejemplo los anuncios en vídeo de Google y la medición de cómo se ven los vídeos. Son 160 en total.\n\nCuando una app no tiene ningún rastreador conocido, te recordaré lo que la auditoría no ve: lo que la app recopila para su propia empresa aparece en su sección «Seguridad de los datos» en Google Play.\n\nLas apps con un acceso sensible concedido tienen ahora un botón Quitar permisos. También hay un consejo nuevo para preparar el teléfono antes de venderlo.\n\n¿Tienes una idea o un consejo? Escríbelo en una reseña en la tienda o en GitHub, donde también se puede debatir.",
  "Novità della v2.14: l'audit riconosce altre librerie, ad esempio gli annunci video di Google e la misurazione della visione dei video. In totale sono 160.\n\nQuando un'app non ha tracker noti, ti ricordo cosa l'audit non vede: ciò che l'app raccoglie per la propria azienda è indicato nella sua sezione «Sicurezza dei dati» su Google Play.\n\nLe app con un accesso sensibile concesso hanno ora il pulsante Rimuovi autorizzazioni. C'è anche un nuovo consiglio per preparare il telefono prima di venderlo.\n\nHai un'idea o un consiglio? Scrivilo in una recensione nello store o su GitHub, dove se ne può anche discutere.")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from strings_zh import ZH, ZH_PL
_miss = [k for k in S if k not in ZH]
_extra = [k for k in ZH if k not in S]
assert not _miss and not _extra, ("chýba čínsky text", _miss[:10], "navyše", _extra[:10])
for _k in S:
    S[_k] = S[_k] + (ZH[_k],)
for _k in PL:
    PL[_k]["zh"] = ZH_PL[_k]
LANGS.append("zh")
FOLDER["zh"] = "values-zh-rCN"

def esc(v):
    v = v.replace("\\", "\\\\").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    v = v.replace("'", "\\'").replace('"', '\\"').replace("\n", "\\n")
    if v[:1] in ("@", "?"):
        v = "\\" + v
    return v


def main(res_dir):
    for i, lang in enumerate(LANGS):
        d = os.path.join(res_dir, FOLDER[lang])
        os.makedirs(d, exist_ok=True)
        lines = ['<?xml version="1.0" encoding="utf-8"?>',
                 '<!-- Generované skriptom gen_strings.py. Uprav skript, nie tento súbor. -->',
                 '<resources>']
        if lang == "en":
            lines.append('    <string name="app_name" translatable="false">Audit</string>')
        for key, vals in S.items():
            lines.append(f'    <string name="{key}">{esc(vals[i])}</string>')
        for key, langs in PL.items():
            lines.append(f'    <plurals name="{key}">')
            for q in ("zero", "one", "two", "few", "many", "other"):
                if q in langs[lang]:
                    lines.append(f'        <item quantity="{q}">{esc(langs[lang][q])}</item>')
            lines.append('    </plurals>')
        lines.append('</resources>')
        with open(os.path.join(d, "strings.xml"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    print(len(S), "kľúčov +", len(PL), "plurálov ×", len(LANGS), "jazykov")


if __name__ == "__main__":
    main(sys.argv[1])
