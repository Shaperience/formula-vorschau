<?php
/* Vorlage: auf dem Server als konfig.php speichern und dort ausfüllen. konfig.php gehört nie auf GitHub. */
return [
    // Eigenen, langen Code eintragen. Er wird einmal gebraucht, um das Team-Passwort festzulegen.
    'einrichtungscode' => '',

    // Adresse der Website, ohne Schrägstrich am Ende. Sie steht in den Links der E-Mails.
    'adresse' => 'https://www.formula.de',

    // 'senden' verschickt E-Mails, 'datei' schreibt sie nur in daten/mails.log (zum Testen)
    'mail' => 'senden',
    'absender' => 'buero@formula.de',
    'team_mail' => 'buero@formula.de',

    // Ordner für die Datenbank. Am sichersten außerhalb des öffentlichen Webordners.
    'daten' => __DIR__ . '/daten',

    // So viele Tage nach dem Termin werden Name, Kontakt und Nachricht gelöscht
    'loeschen_nach_tagen' => 90,
];
