<?php
/* Kalender für das Team */
require __DIR__ . '/kern.php';
if (!is_file(__DIR__ . '/konfig.php')) { http_response_code(503); header('Content-Type: text/plain; charset=utf-8'); exit('Es fehlt noch die Datei buchung/konfig.php. Bitte konfig.beispiel.php kopieren, umbenennen und ausfüllen.'); }
header('Cache-Control: no-store'); header('X-Frame-Options: DENY'); header('X-Robots-Tag: noindex'); header('Referrer-Policy: same-origin');
header("Content-Security-Policy: default-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; form-action 'self'");
$https = ($_SERVER['HTTPS'] ?? '') === 'on' || ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https';
session_name('formula_team');
session_set_cookie_params(['httponly' => true, 'samesite' => 'Strict', 'secure' => $https]);
ini_set('session.use_strict_mode', '1');
session_start();
$_SESSION['csrf'] ??= bin2hex(random_bytes(16));
$post = $_SERVER['REQUEST_METHOD'] === 'POST'; $f = fn(string $k) => is_string($_POST[$k] ?? null) ? trim($_POST[$k]) : '';
if ($post && !hash_equals($_SESSION['csrf'], $f('csrf'))) { http_response_code(400); exit('Die Seite war zu lange offen. Bitte neu laden.'); }
$csrf = '<input type="hidden" name="csrf" value="' . h($_SESSION['csrf']) . '">';
$fehler = ''; $hash = wert('passwort');
$drin = $hash && hash_equals(hash('sha256', $hash), $_SESSION['team'] ?? '');
$rein = function (string $hash) { session_regenerate_id(true); $_SESSION['team'] = hash('sha256', $hash); $_SESSION['csrf'] = bin2hex(random_bytes(16)); header('Location: index.php'); exit; };

if (!$drin && $post) {
    if (zuviel('login', 6, 900)) $fehler = 'Zu viele Versuche. Bitte warte 15 Minuten.';
    elseif (!$hash && $f('was') === 'einrichten') {
        $c = (string)konfig('einrichtungscode');
        if (strlen($c) < 12 || !hash_equals($c, $f('code'))) { merke('login'); $fehler = 'Der Einrichtungscode stimmt nicht.'; }
        elseif (mb_strlen($f('passwort')) < 12) $fehler = 'Das Passwort braucht mindestens 12 Zeichen.';
        else { $n = password_hash($f('passwort'), PASSWORD_DEFAULT); setze('passwort', $n); $rein($n); }
    } elseif ($hash && $f('was') === 'login') {
        if (password_verify($f('passwort'), $hash)) $rein($hash);
        merke('login'); $fehler = 'Das Passwort stimmt nicht.';
    }
}
$kopf = function (string $titel, bool $drin) use ($csrf) { ?><!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title><?= h($titel) ?> | Formula Team</title><link rel="stylesheet" href="team.css"><link rel="icon" href="../assets/img/icon.svg"></head><body><header><a href="index.php"><img src="../assets/img/logo.jpg" width="190" height="39" alt="Formula Team-Kalender"></a><?php if ($drin): ?><form method="post"><?= $csrf ?><button name="was" value="raus" class="leise">Abmelden</button></form><?php endif ?></header><?php };

if (!$drin) {
    $kopf('Anmelden', false); ?>
<main class="tuer"><form method="post"><?= $csrf ?>
<?php if (!$hash && strlen((string)konfig('einrichtungscode')) < 12): ?><h1>Fast startklar</h1><p>Trage in der Datei konfig.php einen Einrichtungscode mit mindestens 12 Zeichen ein und lade diese Seite neu.</p>
<?php elseif (!$hash): ?><h1>Team-Passwort festlegen</h1><label>Einrichtungscode aus konfig.php<input type="password" name="code" required autocomplete="off"></label><label>Neues Passwort, mindestens 12 Zeichen<input type="password" name="passwort" minlength="12" required autocomplete="new-password"></label><button name="was" value="einrichten">Passwort speichern</button>
<?php else: ?><h1>Team-Kalender</h1><label>Passwort<input type="password" name="passwort" required autofocus autocomplete="current-password"></label><button name="was" value="login">Anmelden</button><?php endif ?>
<p class="fehler" role="alert"><?= h($fehler) ?></p></form></main></body></html><?php exit;
}

aufraeumen();
$tag = datum(is_string($_GET['tag'] ?? null) ? $_GET['tag'] : '') ?? new DateTimeImmutable('today');
$T = $tag->format('Y-m-d'); $ok = $_SESSION['ok'] ?? ''; unset($_SESSION['ok']);
$fertig = function (string $s, string $t) { $_SESSION['ok'] = $s; header("Location: index.php?tag=$t"); exit; };
if ($post) try {
    switch ($f('was')) {
        case 'raus': $_SESSION = []; session_destroy(); header('Location: index.php'); exit;
        case 'neu':
            $b = speichere(pruefe($_POST, true) + ['quelle' => 'team']);
            $m = $b['mail'] !== '' && bestaetige($b);
            $fertig("Eingetragen: {$b['name']}, " . uhr($b['von']) . ' Uhr.' . ($m ? ' Die Bestätigung ist per E-Mail raus.' : ''), $b['tag']);
        case 'sperren':
            $d = datum($f('tag')); $von = $f('von'); $bis = $f('bis');
            if (!$d || !preg_match('/^([01]\d|2[0-3]):[0-5]\d$/', $von) || !preg_match('/^([01]\d|2[0-3]):[0-5]\d$/', $bis) || minuten($von) >= minuten($bis)) throw new Fehler('Bitte prüfe Tag und Uhrzeiten der Sperre.');
            speichere(['tag' => $d->format('Y-m-d'), 'von' => minuten($von), 'bis' => minuten($bis), 'ticket' => 'sperre', 'klasse' => 'sperre', 'fahrer' => 0, 'name' => mb_substr($f('grund'), 0, 80) ?: 'Gesperrt', 'quelle' => 'team']);
            $fertig("Gesperrt von $von bis $bis Uhr.", $d->format('Y-m-d'));
        case 'storno':
            $b = frage('SELECT * FROM buchung WHERE id=?', [(int)$f('id')])->fetch();
            if (!$b || !storniere((int)$b['id'])) throw new Fehler('Der Eintrag war schon storniert.');
            if ($b['klasse'] === 'sperre') $fertig('Die Sperre ist aufgehoben.', $b['tag']);
            $m = $f('mailen') && $b['mail'] !== '' && mailen($b['mail'], 'Deine Buchung wurde storniert', "Hallo {$b['name']},\n\ndiese Buchung haben wir storniert:\n\n" . fahrttext($b) . "\n\nFragen? Ruf uns an: 0911 3663030\n\nDein Formula-Team\n", konfig('team_mail'));
            $fertig("Storniert: {$b['name']}." . ($m ? ' Der Kunde hat eine E-Mail bekommen.' : ' Der Kunde hat keine E-Mail bekommen.'), $b['tag']);
    }
} catch (Voll $x) { $fehler = $f('was') === 'sperren' ? 'In diesem Zeitraum gibt es schon Buchungen. Storniere sie zuerst.' : 'Zu dieser Zeit ist nicht genug Platz, oder eine andere Gruppe hat die Bahn.';
} catch (Fehler $x) { $fehler = $x->getMessage(); }

$liste = frage("SELECT * FROM buchung WHERE status='fest' AND tag=? ORDER BY von,id", [$T])->fetchAll();
$bel = belegung($T, $T)[$T] ?? []; $o = oeffnung($tag);
$montag = $tag->modify('monday this week');
$woche = frage("SELECT tag, SUM(fahrer) n FROM buchung WHERE status='fest' AND tag BETWEEN ? AND ? GROUP BY tag", [$montag->format('Y-m-d'), $montag->modify('+6 days')->format('Y-m-d')])->fetchAll(PDO::FETCH_KEY_PAIR);
$start = []; if ($o) for ($x = minuten($o['ab']); $x <= minuten(regeln()['letzterStart']) && (empty($o['bis']) || $x < minuten($o['bis'])); $x += regeln()['taktMinuten']) $start[uhr($x)] = [];
foreach ($liste as $b) $start[uhr((int)$b['von'])][] = $b; ksort($start);
$fahrer = array_sum(array_column($liste, 'fahrer')); $summe = array_sum(array_column($liste, 'preis'));
$alt = fn(string $k, string $s = '') => h($fehler && $post ? $f($k) : $s);
$art = ['erwachsene' => 'Erwachsene', 'kinder' => 'Kinder', 'basiskurs' => 'Basiskurs', 'exklusiv' => 'Exklusiv', 'sperre' => 'Gesperrt'];
$kopf('Kalender', true); ?>
<main class="team"><section>
<div class="oben"><h1><?= h(schoen($T)) ?></h1><form method="get"><label>Tag <input type="date" name="tag" value="<?= h($T) ?>"></label><button class="leise">Anzeigen</button></form></div>
<nav aria-label="Woche"><a href="?tag=<?= $tag->modify('-7 days')->format('Y-m-d') ?>" aria-label="Woche zurück">‹</a><?php foreach (['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'] as $i => $w): $d = $montag->modify("+$i days"); $k = $d->format('Y-m-d'); ?><a href="?tag=<?= $k ?>"<?= $k === $T ? ' aria-current="date"' : '' ?>><b><?= $w ?> <?= $d->format('j.n.') ?></b><small><?= (int)($woche[$k] ?? 0) ?> Fahrer</small></a><?php endforeach ?><a href="?tag=<?= $tag->modify('+7 days')->format('Y-m-d') ?>" aria-label="Woche vor">›</a></nav>
<?php if ($ok): ?><p class="ok" role="status"><?= h($ok) ?></p><?php endif ?><?php if ($fehler): ?><p class="fehler" role="alert"><?= h($fehler) ?></p><?php endif ?>
<p><?= $o ? 'Geöffnet ab ' . h($o['ab']) . ' Uhr' . (empty($o['bis']) ? '' : ' bis ' . h($o['bis']) . ' Uhr') : 'Geschlossen' ?>. <?= $fahrer ?> Fahrer, <?= h(euro((float)$summe)) ?> erwartet.</p>
<table><thead><tr><th>Start</th><th>Belegung</th><th>Buchungen</th></tr></thead><tbody>
<?php foreach ($start as $z => $bs): $s = $bel[$z] ?? null; $voll = $s ? regeln()['karts'] - $s['frei'] : 0; ?>
<tr<?= $s ? '' : ' class="leer"' ?>><th scope="row"><?= $z ?></th><td><div class="karts" role="img" aria-label="<?= $voll ?> von <?= regeln()['karts'] ?> Karts belegt"><?php for ($i = 0; $i < regeln()['karts']; $i++) echo $i < $voll ? '<i class="an"></i>' : '<i></i>' ?></div><small><?= $s ? h($art[$s['klasse']] ?? '') : 'frei' ?></small></td><td>
<?php foreach ($bs as $b): ?><details><summary><b><?= h($b['name'] ?: 'Daten gelöscht') ?></b> <?= h(ticketname($b['ticket'])) ?><?= $b['klasse'] === 'sperre' ? ', bis ' . uhr((int)$b['bis']) . ' Uhr' : ", {$b['fahrer']} Fahrer" ?></summary>
<?php if ($b['klasse'] !== 'sperre'): ?><p><?php if ($b['telefon']): ?><a href="tel:<?= h(preg_replace('/[^\d+]/', '', $b['telefon'])) ?>"><?= h($b['telefon']) ?></a><br><?php endif ?><?php if ($b['mail']): ?><a href="mailto:<?= h($b['mail']) ?>"><?= h($b['mail']) ?></a><br><?php endif ?><?= h(euro((float)$b['preis'])) ?>, <?= (int)$b['erstbesuch'] ?> zum ersten Mal da<br>Nummer <?= h($b['nr']) ?>, <?= $b['quelle'] === 'web' ? 'online gebucht' : 'vom Team eingetragen' ?></p><?php if ($b['notiz']): ?><p class="notiz"><?= nl2br(h($b['notiz'])) ?></p><?php endif ?><?php endif ?>
<form method="post" action="?tag=<?= $T ?>"><?= $csrf ?><input type="hidden" name="id" value="<?= (int)$b['id'] ?>"><?php if ($b['mail']): ?><label class="hak"><input type="checkbox" name="mailen" value="1" checked> Kunden per E-Mail informieren</label><?php endif ?><button name="was" value="storno" class="weg"><?= $b['klasse'] === 'sperre' ? 'Sperre aufheben' : 'Buchung stornieren' ?></button></form></details><?php endforeach ?></td></tr>
<?php endforeach ?></tbody></table><?php if (!$start): ?><p>An diesem Tag ist geschlossen.</p><?php endif ?></section>
<aside><form method="post" action="?tag=<?= $T ?>"><?= $csrf ?><h2>Buchung eintragen</h2>
<label>Fahrt<select name="ticket"><?php foreach (regeln()['tickets'] as $t): ?><option value="<?= h($t['id']) ?>"<?= $fehler && $f('ticket') === $t['id'] ? ' selected' : '' ?>><?= h(ticketname($t['id'])) ?></option><?php endforeach ?></select></label>
<div class="paar"><label>Tag<input type="date" name="tag" required value="<?= $alt('tag', $T) ?>"></label><label>Uhrzeit<input type="time" name="zeit" step="1800" required value="<?= $alt('zeit', array_key_first($start) ?? '') ?>"></label></div>
<div class="paar"><label>Fahrer<input type="number" name="fahrer" min="1" max="10" required value="<?= $alt('fahrer', '2') ?>"></label><label>Zum ersten Mal<input type="number" name="erstbesuch" min="0" max="10" value="<?= $alt('erstbesuch', '0') ?>"></label></div>
<label>Name<input name="name" required maxlength="80" value="<?= $alt('name') ?>"></label><label>Telefon<input name="telefon" type="tel" maxlength="40" value="<?= $alt('telefon') ?>"></label><label>E-Mail, für die Bestätigung<input name="mail" type="email" maxlength="120" value="<?= $alt('mail') ?>"></label><label>Notiz<textarea name="text" rows="2" maxlength="600"><?= $alt('text') ?></textarea></label><button name="was" value="neu">Eintragen</button></form>
<form method="post" action="?tag=<?= $T ?>"><?= $csrf ?><h2>Zeit sperren</h2><label>Tag<input type="date" name="tag" required value="<?= h($T) ?>"></label><div class="paar"><label>Von<input type="time" name="von" required value="<?= h($o['ab'] ?? '11:00') ?>"></label><label>Bis<input type="time" name="bis" required value="23:00"></label></div><label>Grund<input name="grund" maxlength="80" placeholder="Wartung, Rennen, Feier"></label><button name="was" value="sperren" class="leise">Sperren</button></form></aside></main></body></html>
