# Buchungssystem in Betrieb nehmen

Voraussetzung: Webhosting mit PHP 8.1 oder neuer (mit SQLite) und HTTPS.

1. `konfig.beispiel.php` kopieren, die Kopie `konfig.php` nennen und ausfüllen: eigenen Einrichtungscode (mindestens 12 Zeichen), Adresse der Website und E-Mail-Adressen eintragen. Diese Datei nur auf den Server laden, nie auf GitHub.
2. Website hochladen, ohne `_build/` und ohne diese Anleitung.
3. `https://deine-adresse.de/buchung/` öffnen, mit dem Code das Team-Passwort festlegen.
4. Eine Testbuchung machen und prüfen, ob beide E-Mails ankommen (auch Spam-Ordner). Danach im Kalender stornieren.
5. `https://deine-adresse.de/buchung/konfig.php` und `/buchung/daten/` aufrufen. Beides muss gesperrt sein. Wenn nicht: in `konfig.php` bei `daten` einen Ordner außerhalb des Webordners eintragen.

## Alltag
- Telefonbuchungen immer sofort im Team-Kalender eintragen. Sonst hält die Website den Platz für frei.
- Wartung, Rennen oder geschlossene Feiern über "Zeit sperren" eintragen.

## Regeln ändern
Preise, Öffnungszeiten, Feiertage und Dauer stehen in `regeln.json`. Danach `python3 _build/build.py` ausführen und `buchung/regeln.json` samt `assets/js/config.js` neu hochladen. `block` ist die Zeit in Minuten, die eine Fahrt die Bahn belegt.

## Sicherung
Bei Updates den Ordner `daten` und die `konfig.php` auf dem Server nie überschreiben. Die Datenbank `daten/db-….sqlite` regelmäßig sichern.

## Passwort vergessen
In der Datenbank in der Tabelle `wert` die Zeile `passwort` löschen, dann Schritt 3 wiederholen.
