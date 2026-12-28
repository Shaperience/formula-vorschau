<?php
require __DIR__ . '/kern.php';
header('Cache-Control: no-store'); header('Referrer-Policy: no-referrer'); header('X-Robots-Tag: noindex'); header('X-Frame-Options: DENY');
$t = is_string($_REQUEST['t'] ?? null) ? $_REQUEST['t'] : '';
$b = preg_match('/^[0-9a-f]{40}$/', $t) ? frage('SELECT * FROM buchung WHERE token=?', [hash('sha256', $t)])->fetch() : false;
$vorbei = $b && strtotime("{$b['tag']} " . uhr((int)$b['von'])) <= time(); $neu = false;
if ($b && !$vorbei && $b['status'] === 'fest' && $_SERVER['REQUEST_METHOD'] === 'POST' && storniere((int)$b['id'])) {
    $neu = true; $b['status'] = 'storniert';
    mailen(konfig('team_mail'), "Storniert: {$b['nr']}, " . datum($b['tag'])->format('d.m.') . ' ' . uhr((int)$b['von']), "Der Kunde hat storniert.\n\n" . fahrttext($b) . "\n\n{$b['name']}\n{$b['telefon']}\n", $b['mail']);
}
[$titel, $satz] = !$b ? ['Nicht gefunden', 'Zu diesem Link gibt es keine Buchung. Ruf uns gern an.'] : ($b['status'] !== 'fest' ? ['Storniert', $neu ? 'Dein Startplatz ist wieder frei. Vielleicht klappt es ein anderes Mal.' : 'Diese Buchung wurde schon storniert.'] : ($vorbei ? ['Schon vorbei', 'Diese Fahrt lässt sich nicht mehr stornieren.'] : ['Fahrt stornieren?', '']));
?><!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title><?= h($titel) ?> | Formula Kartbahn</title><link rel="stylesheet" href="../assets/css/style.css"><link rel="icon" href="../assets/img/icon.svg"></head>
<body class="beton" style="padding:0;min-height:100vh"><header class="kopf dunkel" style="position:static"><a class="logo" href="../index.html"><img src="../assets/img/logo.jpg" width="475" height="98" alt="Formula.de, zur Startseite"></a></header>
<main class="w luft"><h1 style="font-size:clamp(1.7rem,5vw,4.6rem)"><?= h($titel) ?></h1><?php if ($satz): ?><p class="vor"><?= h($satz) ?></p><?php endif ?>
<?php if ($b): ?><p class="vor" style="white-space:pre-line;font-weight:700"><?= h(fahrttext($b)) ?></p><?php endif ?>
<div class="reihe"><?php if ($b && $b['status'] === 'fest' && !$vorbei): ?><form method="post"><input type="hidden" name="t" value="<?= h($t) ?>"><button class="k">Ja, stornieren</button></form><?php else: ?><a class="k" href="../buchen.html">Neu buchen</a><?php endif ?></div><p class="vor">Fragen? <a href="tel:+499113663030">0911 3663030</a></p></main></body></html>
