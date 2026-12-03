# Stand: Lebensmittel-Retter (Werkzeug-App)
Zuletzt bearbeitet: 03.12.2026

## Fertig
- App gebaut: Start mit „Läuft bald ab“, Vorrat, Hinzufügen (56 Lebensmittel zum Antippen + eigene), Rezepte (49 Gerichte), Tipps (MHD/VD, Sinne-Test, Kühlschrank-Zonen, Einfrieren, Nachschlagen), Statistik.
- Getestet in Handygröße (Dunkel und Hell) und am PC: keine Fehler, nichts ragt über den Rand. Klicks geprüft: Gegessen, Rückgängig, Hinzufügen, Gekocht, Ändern, Einfrieren, Beispiele löschen, Einstellungen.
- Als Artefakt veröffentlicht (ohne Kalender-Knopf, ohne Mitteilungen, Sicherung als Text zum Kopieren).
- Webseiten-Dateien fertig: index.html, manifest.json, sw.js, CNAME, 4 Symbole. Lokal getestet: Service Worker startet, keine Fehler.

## Entschieden (mit Grund)
- Aufbau wie ein Werkzeug (Kacheln + Liste) statt Lektionen und Quiz, weil es keine Lern-App ist.
- Daten nur im Browser-Speicher (localStorage). Sicherung als Datei möglich, kein Server.
- Erinnerung: Die Mitteilung kommt nur, wenn die App geöffnet wird. Für feste Erinnerungen gibt es pro Lebensmittel eine Kalender-Datei (.ics) mit Wecker. Ohne Server kann eine Webseite nicht von selbst klingeln.
- Gewicht und Preis sind grobe Durchschnittswerte pro Packung, in der App als Schätzung gekennzeichnet.
- Keine Shorts, keine Reels, keine Vorlese-Stimme (Wunsch von Tekin).

## Offen / als Nächstes
1. Erledigt 03.12.2026: hochgeladen nach BayTek1982/reste (Zweig main).
2. GitHub Pages einschalten (Tekin, Einstellung nicht per Werkzeug möglich): Source main / root, Custom domain reste.kompassapps.de, HTTPS erzwingen. Danach Seite am Handy prüfen und installieren.

## Warten auf Tekin
- Repo und DNS: erledigt (03.12.2026).

## Verbrauch bisher
- 03.12.2026 · Konzept, Bau, Test, Artefakt, Webseiten-Dateien · Opus, hoch · geschätzt 15–25 % des 5-Stunden-Fensters (nicht gemessen)

## Wo liegt was
- App-Ordner: reste/ (app.html = Artefakt-Version, index.html = Webseiten-Version)
- Artefakt: https://claude.ai/artifact/6wQ22L3TPpZ2Qw2c3FMFC7
- Adresse später: https://reste.kompassapps.de
- Bei Änderungen: app.html bearbeiten, index.html neu erzeugen (SITE=true, Kopfzeilen, Service Worker), in sw.js VERSION erhöhen.
