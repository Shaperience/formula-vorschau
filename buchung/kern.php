<?php
/* Gemeinsamer Kern: Datenbank, Regeln, Belegung, E-Mails. */
declare(strict_types=1);
date_default_timezone_set('Europe/Berlin');
ini_set('display_errors', '0');

const KONFIG_STANDARD = ['einrichtungscode' => '', 'adresse' => '', 'mail' => 'datei', 'absender' => '', 'team_mail' => '', 'daten' => __DIR__ . '/daten', 'loeschen_nach_tagen' => 90];
class Voll extends RuntimeException {}
class Fehler extends RuntimeException {}

function konfig(string $k) { static $c; if (!is_file(__DIR__ . '/konfig.php')) throw new RuntimeException('buchung/konfig.php fehlt'); $c ??= array_merge(KONFIG_STANDARD, require __DIR__ . '/konfig.php'); return $c[$k]; }
function regeln(): array { static $r; return $r ??= json_decode(file_get_contents(__DIR__ . '/regeln.json'), true, 32, JSON_THROW_ON_ERROR); }
function h($s): string { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); }

function db(): PDO {
    static $d;
    if ($d) return $d;
    $o = konfig('daten');
    if (!is_dir($o)) mkdir($o, 0700, true);
    if (!is_file("$o/.htaccess")) file_put_contents("$o/.htaccess", "Require all denied\n");
    /* Zufälliger Dateiname, falls der Server .htaccess ignoriert. Sperre gegen doppeltes Anlegen. */
    $f = glob("$o/db-*.sqlite")[0] ?? null;
    if (!$f) {
        $l = fopen("$o/anlegen.lock", 'c'); flock($l, LOCK_EX);
        $f = glob("$o/db-*.sqlite")[0] ?? "$o/db-" . bin2hex(random_bytes(12)) . '.sqlite';
        if (!is_file($f)) { touch($f); chmod($f, 0600); }
        flock($l, LOCK_UN);
    }
    $d = new PDO("sqlite:$f", null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
    $d->exec('PRAGMA busy_timeout=8000');
    $d->exec("CREATE TABLE IF NOT EXISTS buchung(
        id INTEGER PRIMARY KEY AUTOINCREMENT, nr TEXT UNIQUE NOT NULL, token TEXT NOT NULL, tag TEXT NOT NULL, von INTEGER NOT NULL, bis INTEGER NOT NULL,
        ticket TEXT NOT NULL, klasse TEXT NOT NULL, fahrer INTEGER NOT NULL, erstbesuch INTEGER NOT NULL DEFAULT 0, preis REAL NOT NULL DEFAULT 0,
        name TEXT NOT NULL DEFAULT '', telefon TEXT NOT NULL DEFAULT '', mail TEXT NOT NULL DEFAULT '', notiz TEXT NOT NULL DEFAULT '',
        quelle TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'fest', angelegt TEXT NOT NULL)");
    $d->exec('CREATE INDEX IF NOT EXISTS buchung_tag ON buchung(tag,status)');
    $d->exec('CREATE TABLE IF NOT EXISTS wert(k TEXT PRIMARY KEY, v TEXT NOT NULL)');
    $d->exec('CREATE TABLE IF NOT EXISTS versuch(art TEXT NOT NULL, wer TEXT NOT NULL, zeit INTEGER NOT NULL)');
    return $d;
}
function frage(string $sql, array $p = []): PDOStatement { $s = db()->prepare($sql); $s->execute($p); return $s; }
function wert(string $k): ?string { $v = frage('SELECT v FROM wert WHERE k=?', [$k])->fetchColumn(); return $v === false ? null : $v; }
function setze(string $k, string $v): void { frage('INSERT OR REPLACE INTO wert(k,v) VALUES(?,?)', [$k, $v]); }

/* ---------- Zeiten ---------- */
function minuten(string $s): int { [$a, $b] = explode(':', $s); return (int)$a * 60 + (int)$b; }
function uhr(int $m): string { return sprintf('%02d:%02d', intdiv($m, 60), $m % 60); }
function datum(string $s): ?DateTimeImmutable { $d = DateTimeImmutable::createFromFormat('!Y-m-d', $s); return $d && $d->format('Y-m-d') === $s ? $d : null; }
function schoen(string $tag): string {
    $d = datum($tag); $w = ['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'];
    $m = ['', 'Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];
    return $w[(int)$d->format('w')] . ', ' . $d->format('j') . '. ' . $m[(int)$d->format('n')] . ' ' . $d->format('Y');
}
function euro(float $n): string { return number_format($n, fmod($n, 1.0) ? 2 : 0, ',', '.') . ' €'; }
function ticket(string $id): ?array { foreach (regeln()['tickets'] as $t) if ($t['id'] === $id) return $t; return null; }
function ticketname(string $id): string {
    if ($id === 'sperre') return 'Gesperrt';
    $t = ticket($id); if (!$t) return $id;
    return (['erwachsene' => 'Erwachsene, ', 'kinder' => 'Kinder & Teens, ', 'bahn' => 'Ganze Bahn, '][$t['g']] ?? '') . $t['name'];
}
function oeffnung(DateTimeImmutable $d): ?array {
    $r = regeln(); $k = $d->format('Y-m-d');
    return array_key_exists($k, $r['sonder']) ? $r['sonder'][$k] : ['ab' => $r['oeffnung'][$d->format('w')]];
}
/* Startzeiten in Minuten. Das Team darf auch kurzfristig eintragen. */
function startzeiten(DateTimeImmutable $d, array $t, bool $team = false): array {
    $r = regeln(); $o = oeffnung($d); $heute = new DateTimeImmutable('today');
    if (!$o || (!$team && ($d < $heute || $d > $heute->modify("+{$r['tageImVoraus']} days")))) return [];
    $ab = !$team && $d == $heute ? (int)date('G') * 60 + (int)date('i') + $r['vorlaufMinuten'] : 0;
    if (!empty($t['basis'])) {
        if ($d->format('w') !== '0' || (int)$d->format('j') > 7 || in_array($d->format('Y-m'), $r['basiskursEntfaellt'], true)) return [];
        return 660 >= $ab ? [660] : [];
    }
    $bis = minuten($r['letzterStart']);
    if (!empty($o['bis'])) $bis = min($bis, minuten($o['bis']) - $t['dauer']);
    if (!empty($t['kind'])) $bis = min($bis, minuten($r['kinderEnde']) - $t['dauer']);
    $z = [];
    for ($x = minuten($o['ab']); $x <= $bis; $x += $r['taktMinuten']) if ($x >= $ab) $z[] = $x;
    return $z;
}
function preis(array $t, int $n, int $erst): float {
    $p = match ($t['art']) { 'person' => $t['preis'] * $n, 'geburtstag' => $t['preis'] * ($n - 1), default => $t['preis'] + max(0, $n - 8) * $t['extra'] };
    return (float)($p + (!empty($t['erst']) ? $erst * regeln()['erstbesuch'] : 0));
}

/* ---------- Belegung ----------
   Je Takt gilt: Nur gleiche Klasse teilt sich die Bahn, höchstens 10 Karts. Exklusiv und Sperre teilen nie. */
function belegung(string $von, string $bis): array {
    $k = regeln()['karts']; $takt = regeln()['taktMinuten']; $r = [];
    foreach (frage("SELECT tag,von,bis,klasse,fahrer FROM buchung WHERE status='fest' AND tag BETWEEN ? AND ?", [$von, $bis]) as $b)
        for ($x = intdiv($b['von'], $takt) * $takt; $x < $b['bis']; $x += $takt) {
            $z = &$r[$b['tag']][uhr($x)];
            $z ??= ['klasse' => $b['klasse'], 'frei' => $k];
            $z['frei'] = in_array($b['klasse'], ['exklusiv', 'sperre'], true) ? 0 : max(0, $z['frei'] - $b['fahrer']);
            if ($z['klasse'] !== $b['klasse']) { $z['klasse'] = 'exklusiv'; $z['frei'] = 0; }
            unset($z);
        }
    return $r;
}
function passt(array $tagbelegung, int $von, int $bis, string $klasse, int $n): bool {
    $takt = regeln()['taktMinuten'];
    for ($x = intdiv($von, $takt) * $takt; $x < $bis; $x += $takt) {
        $z = $tagbelegung[uhr($x)] ?? null;
        if ($z && ($klasse === 'exklusiv' || $klasse === 'sperre' || $z['klasse'] !== $klasse || $z['frei'] < $n)) return false;
    }
    return $n <= regeln()['karts'];
}
/* Prüfen und Speichern in einer Transaktion: Zwei gleichzeitige Buchungen können denselben Platz nicht bekommen. */
function speichere(array $b): array {
    $token = bin2hex(random_bytes(20)); $d = db();
    $d->exec('BEGIN IMMEDIATE');
    try {
        if (!passt(belegung($b['tag'], $b['tag'])[$b['tag']] ?? [], $b['von'], $b['bis'], $b['klasse'], $b['fahrer'])) throw new Voll('Dieser Termin ist gerade nicht mehr frei.');
        do { $nr = 'F' . strtoupper(substr(strtr(base64_encode(random_bytes(9)), '+/01OIl', 'XYZWVUT'), 0, 6)); } while (frage('SELECT 1 FROM buchung WHERE nr=?', [$nr])->fetchColumn());
        frage('INSERT INTO buchung(nr,token,tag,von,bis,ticket,klasse,fahrer,erstbesuch,preis,name,telefon,mail,notiz,quelle,angelegt) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
            [$nr, hash('sha256', $token), $b['tag'], $b['von'], $b['bis'], $b['ticket'], $b['klasse'], $b['fahrer'], $b['erstbesuch'] ?? 0, $b['preis'] ?? 0, $b['name'] ?? '', $b['telefon'] ?? '', $b['mail'] ?? '', $b['notiz'] ?? '', $b['quelle'], date('Y-m-d H:i:s')]);
        $d->exec('COMMIT');
    } catch (Throwable $e) { $d->exec('ROLLBACK'); throw $e; }
    return $b + ['nr' => $nr, 'token_klar' => $token];
}
/* Eingaben für eine Fahrt prüfen, für Website und Team gleich */
function pruefe(array $e, bool $team = false): array {
    $s = fn(string $k, int $max) => mb_substr(trim(is_scalar($e[$k] ?? null) ? (string)$e[$k] : ''), 0, $max);
    $zeile = fn(string $k, int $max) => preg_replace('/[\x00-\x1F\x7F]+/u', ' ', $s($k, $max)) ?? '';
    $t = ticket($s('ticket', 20)); if (!$t) throw new Fehler('Bitte wähle eine Fahrt.');
    $d = datum($s('tag', 10)); if (!$d) throw new Fehler('Bitte wähle einen Tag.');
    $z = $s('zeit', 5); $von = preg_match('/^\d\d:\d\d$/', $z) ? minuten($z) : -1;
    if (!in_array($von, startzeiten($d, $t, $team), true)) throw new Fehler('Diese Uhrzeit gibt es für die Fahrt nicht.');
    $n = filter_var($e['fahrer'] ?? null, FILTER_VALIDATE_INT, ['options' => ['min_range' => $t['min'], 'max_range' => regeln()['karts']]]);
    if ($n === false) throw new Fehler("Für diese Fahrt braucht es {$t['min']} bis " . regeln()['karts'] . ' Fahrer.');
    $erst = empty($t['erst']) ? 0 : max(0, min($n, (int)$s('erstbesuch', 3)));
    $name = $zeile('name', 80); if (mb_strlen($name) < 2) throw new Fehler('Bitte gib einen Namen ein.');
    $tel = $zeile('telefon', 40); if (strlen(preg_replace('/\D/', '', $tel)) < 6 && !$team) throw new Fehler('Bitte gib eine Telefonnummer ein.');
    $mail = $zeile('mail', 120); if (($mail !== '' || !$team) && !filter_var($mail, FILTER_VALIDATE_EMAIL)) throw new Fehler('Bitte prüfe die E-Mail-Adresse.');
    return ['tag' => $d->format('Y-m-d'), 'von' => $von, 'bis' => $von + $t['block'], 'ticket' => $t['id'], 'klasse' => $t['klasse'], 'fahrer' => $n, 'erstbesuch' => $erst,
        'preis' => preis($t, $n, $erst), 'name' => $name, 'telefon' => $tel, 'mail' => $mail, 'notiz' => $s('text', 600)];
}
function storniere(int $id): bool { return frage("UPDATE buchung SET status='storniert' WHERE id=? AND status='fest'", [$id])->rowCount() === 1; }

/* ---------- Schutz ---------- */
function wer(): string {
    if (!wert('salz')) frage('INSERT OR IGNORE INTO wert(k,v) VALUES(?,?)', ['salz', bin2hex(random_bytes(16))]);
    return hash_hmac('sha256', $_SERVER['REMOTE_ADDR'] ?? '', wert('salz'));
}
function zuviel(string $art, int $max, int $sekunden): bool { return (int)frage('SELECT COUNT(*) FROM versuch WHERE art=? AND wer=? AND zeit>?', [$art, wer(), time() - $sekunden])->fetchColumn() >= $max; }
function merke(string $art): void { frage('INSERT INTO versuch VALUES(?,?,?)', [$art, wer(), time()]); }
/* Läuft höchstens einmal am Tag */
function aufraeumen(): void {
    frage('DELETE FROM versuch WHERE zeit<?', [time() - 86400]);
    if (wert('aufgeraeumt') === date('Y-m-d')) return;
    frage("UPDATE buchung SET name='',telefon='',mail='',notiz='',token='' WHERE tag<? AND klasse<>'sperre'", [date('Y-m-d', strtotime('-' . (int)konfig('loeschen_nach_tagen') . ' days'))]);
    setze('aufgeraeumt', date('Y-m-d'));
}

/* ---------- E-Mail ---------- */
function mailen(string $an, string $betreff, string $text, string $antwort = ''): bool {
    if (!filter_var($an, FILTER_VALIDATE_EMAIL)) return false;
    if (konfig('mail') !== 'senden') return file_put_contents(konfig('daten') . '/mails.log', "An: $an\nAntwort an: $antwort\nBetreff: $betreff\n\n$text\n=====\n", FILE_APPEND | LOCK_EX) !== false;
    $k = ['From' => 'Formula Kartbahn <' . konfig('absender') . '>', 'MIME-Version' => '1.0', 'Content-Type' => 'text/plain; charset=UTF-8', 'Content-Transfer-Encoding' => 'base64'];
    if (filter_var($antwort, FILTER_VALIDATE_EMAIL)) $k['Reply-To'] = $antwort;
    return @mail($an, mb_encode_mimeheader($betreff, 'UTF-8', 'B', "\r\n"), chunk_split(base64_encode($text)), $k);
}
function fahrttext(array $b): string {
    return schoen($b['tag']) . ', ' . uhr((int)$b['von']) . " Uhr\n" . ticketname($b['ticket']) . "\nFahrer: {$b['fahrer']}" . ($b['erstbesuch'] ? ", davon zum ersten Mal: {$b['erstbesuch']}" : '') . "\nPreis: " . euro((float)$b['preis']) . ", Zahlung vor Ort\nBuchungsnummer: {$b['nr']}";
}
function stornolink(string $token): string { return rtrim(konfig('adresse'), '/') . '/buchung/storno.php?t=' . $token; }
function bestaetige(array $b): bool {
    $kind = in_array($b['ticket'], ['k20', 'k30', 'basis', 'gk', 'gt'], true) ? "\n\nBitte bringt für jedes Kind die unterschriebene Haftungserklärung mit:\n" . rtrim(konfig('adresse'), '/') . '/assets/docs/Haftungserklaerung-2025.pdf' : '';
    return mailen($b['mail'], "Dein Startplatz am " . datum($b['tag'])->format('d.m.Y') . ', ' . uhr($b['von']) . ' Uhr',
        "Hallo {$b['name']},\n\ndein Startplatz ist gebucht.\n\n" . fahrttext($b) . "$kind\n\nFormula Kartbahn, Kilianstraße 102, 90425 Nürnberg\nTelefon 0911 3663030\n\nDoch keine Zeit? Hier kannst du stornieren:\n" . stornolink($b['token_klar']) . "\n\nBis bald auf der Strecke\nDein Formula-Team\n", konfig('team_mail'));
}
