# Formula Kartbahn Nürnberg

Website mit eigener Online-Buchung und Team-Kalender. HTML, CSS, JavaScript und PHP, ohne Framework.

## Vorschau mit GitHub Pages
Settings, Pages, "Deploy from a branch", `main` und `/ (root)`.

GitHub Pages kann kein PHP. Die Buchungsseite zeigt dort keine freien Plätze und schickt Anfragen per WhatsApp oder E-Mail an die Kartbahn. Der Team-Kalender läuft dort nicht.

## Livebetrieb
Webhosting mit PHP 8.1 oder neuer. Schritte: [buchung/ANLEITUNG.md](buchung/ANLEITUNG.md).

`buchung/konfig.php` und die Datenbank in `buchung/daten/` enthalten Zugangs- und Kundendaten. Sie gehören nie in dieses Repository.

## Ändern
- Texte und Seiten: `_build/build.py`
- Preise, Zeiten und Feiertage der Buchung: `buchung/regeln.json`
- Danach `python3 _build/build.py` ausführen. Die HTML-Dateien und `assets/js/config.js` werden dabei neu erzeugt.
