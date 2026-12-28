<?php
/* GET: freie Plätze ohne persönliche Daten. POST: Buchung anlegen. */
require __DIR__ . '/kern.php';
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
function raus(int $c, array $d): never { http_response_code($c); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }
try {
    if ($_SERVER['REQUEST_METHOD'] === 'GET') {
        $h = new DateTimeImmutable('today');
        raus(200, ['belegung' => (object)belegung($h->format('Y-m-d'), $h->modify('+' . regeln()['tageImVoraus'] . ' days')->format('Y-m-d'))]);
    }
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') raus(405, ['fehler' => 'Nicht erlaubt.']);
    if (!str_starts_with($_SERVER['CONTENT_TYPE'] ?? '', 'application/json')) raus(415, ['fehler' => 'Falsches Format.']);
    $e = json_decode((string)file_get_contents('php://input', false, null, 0, 10000), true);
    if (!is_array($e)) raus(400, ['fehler' => 'Die Angaben sind unvollständig.']);
    if (!empty($e['firma'])) raus(400, ['fehler' => 'Die Buchung wurde nicht angenommen.']); // Falle für Spam
    aufraeumen();
    if (zuviel('buchung', 8, 3600)) raus(429, ['fehler' => 'Das waren viele Buchungen in kurzer Zeit. Bitte ruf uns an: 0911 3663030.']);
    if (empty($e['einwilligung'])) raus(422, ['fehler' => 'Bitte bestätige den Datenschutzhinweis.']);
    $b = pruefe($e) + ['quelle' => 'web'];
    if ((int)frage("SELECT COUNT(*) FROM buchung WHERE status='fest' AND lower(mail)=lower(?) AND tag>=?", [$b['mail'], date('Y-m-d')])->fetchColumn() >= 5) raus(429, ['fehler' => 'Mit dieser E-Mail-Adresse gibt es schon mehrere Buchungen. Bitte ruf uns an: 0911 3663030.']);
    $b = speichere($b);
    merke('buchung');
    $mail = false;
    try {
        $mail = bestaetige($b);
        mailen(konfig('team_mail'), "Neue Buchung {$b['nr']}: " . datum($b['tag'])->format('d.m.') . ' ' . uhr($b['von']), fahrttext($b) . "\n\n{$b['name']}\n{$b['telefon']}\n{$b['mail']}\n\n{$b['notiz']}\n", $b['mail']);
    } catch (Throwable $x) { error_log((string)$x); }
    raus(201, ['nr' => $b['nr'], 'preis' => $b['preis'], 'mail' => $mail, 'storno' => 'buchung/storno.php?t=' . $b['token_klar']]);
} catch (Voll $x) { raus(409, ['fehler' => 'Dieser Termin ist gerade weg. Bitte wähle eine andere Uhrzeit.']);
} catch (Fehler $x) { raus(422, ['fehler' => $x->getMessage()]);
} catch (Throwable $x) { error_log((string)$x); raus(500, ['fehler' => 'Das hat nicht geklappt. Bitte ruf uns an: 0911 3663030.']); }
