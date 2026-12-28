#!/usr/bin/env python3
"""Baut alle Seiten. Aufruf: python3 _build/build.py [Zielordner]"""
import os, sys, hashlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ZIEL=sys.argv[1] if len(sys.argv)>1 else ROOT
TEL='<a href="tel:+499113663030">0911 3663030</a>'
WA='https://wa.me/4915124129325'
NAV=[('kartfahren.html','Kartfahren'),('kinder.html','Kinder & Teens'),('events.html','Events'),('bistro.html','Bistro'),('gutscheine.html','Gutscheine'),('kontakt.html','Kontakt')]
import json
R=json.load(open(f'{ROOT}/buchung/regeln.json',encoding='utf8'))
R.update(tel='0911 3663030',telLink='+499113663030',whatsapp='4915124129325',mail='buero@formula.de',api='buchung/api.php',zeitenKey='Zm9ybXVsYS1udWVybmJlcmc6OTUyN2Q1ODAtZmNkMi00NTZjLWI0YmQtZDY5OGQ5OWVhNWZl')
open(f'{ROOT}/assets/js/config.js','w',encoding='utf8').write('/* Erzeugt aus buchung/regeln.json, bitte dort ändern und neu bauen */\nwindow.FORMULA = '+json.dumps(R,ensure_ascii=False,indent=1)+';\n')
V=hashlib.md5(b''.join(open(f'{ROOT}/assets/{f}','rb').read() for f in('css/style.css','js/app.js','js/config.js','js/buchen.js'))).hexdigest()[:8]
esc=lambda s:s.replace('&','&amp;')
def img(n,alt,sizes='100vw',extra='loading="lazy"'):
    return f'<img src="assets/img/{n}.jpg" srcset="assets/img/{n}-s.jpg 900w, assets/img/{n}.jpg 2000w" sizes="{sizes}" alt="{alt}" {extra}>'
BANDE='<div class="bande" aria-hidden="true"><i></i></div>'
def seite(datei,titel,beschr,body,aktiv=None,klasse='',js=''):
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==(aktiv or datei) else ""}>{esc(t)}</a>' for h,t in NAV)
    html=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(titel)}</title><meta name="description" content="{esc(beschr)}"><meta name="theme-color" content="#111214">
<meta property="og:title" content="{esc(titel)}"><meta property="og:description" content="{esc(beschr)}"><meta property="og:image" content="assets/img/drift.jpg"><meta property="og:locale" content="de_DE">
<link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/archivo-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css?v={V}"><script>document.documentElement.classList.add('js')</script></head>
<body class="{klasse}"><a class="sprung" href="#inhalt">Zum Inhalt</a>
<header class="kopf dunkel"><a class="logo" href="index.html"><img src="assets/img/logo.jpg" width="475" height="98" alt="Formula.de, zur Startseite"></a>
<nav aria-label="Hauptmenü">{nav}</nav><a class="k" href="buchen.html">Jetzt buchen</a>
<button class="menue" type="button" aria-label="Menü öffnen" aria-expanded="false"><i></i></button></header>
<main id="inhalt">{body}</main>
{FUSS}
<div class="daumen"><a href="tel:+499113663030">Anrufen</a><a href="buchen.html">Jetzt buchen</a></div>
<script src="assets/js/config.js?v={V}"></script><script src="assets/js/app.js?v={V}"></script>{js}</body></html>'''
    open(f'{ZIEL}/{datei}','w',encoding='utf8').write(html)
FUSS=f'''<footer class="fuss dunkel">{BANDE}<div class="w spalten">
<div><h3>Formula Nürnberg</h3><p>Kart Mohnlein GmbH &amp; Co. KG<br>Kilianstraße 102<br>90425 Nürnberg</p><p style="margin-top:14px">{TEL}<br><a href="{WA}">WhatsApp 0151 24129325</a><br><a href="mailto:buero@formula.de">buero@formula.de</a></p></div>
<div><h3>Öffnungszeiten</h3><ul class="std"><li>Mo bis Do</li><li>ab 17:00 Uhr</li><li>Freitag</li><li>ab 15:00 Uhr</li><li>Samstag</li><li>ab 11:00 Uhr</li><li>Sonntag</li><li>ab 12:00 Uhr</li></ul><p style="margin-top:14px">Büro: Mo bis Fr, 9:00 bis 15:30 Uhr</p></div>
<div><h3>Fahren &amp; feiern</h3><ul><li><a href="kartfahren.html">Erwachsene</a></li><li><a href="kinder.html">Kinder &amp; Teens</a></li><li><a href="kinder.html#geburtstag">Kindergeburtstag</a></li><li><a href="junggesellenabschied.html">Junggesellenabschied</a></li><li><a href="firmenevents.html">Firmenevents</a></li><li><a href="weihnachtsfeier.html">Weihnachtsfeier</a></li><li><a href="rennen.html">Rennveranstaltungen</a></li><li><a href="mobile-kartbahn.html">Mobile Kartbahn</a></li></ul></div>
<div><h3>Gut zu wissen</h3><ul><li><a href="sicherheit.html">Sicherheit</a></li><li><a href="assets/docs/Haftungserklaerung-2025.pdf">Haftungserklärung (PDF)</a></li><li><a href="https://www.instagram.com/formulakartbahnnuernberg/">Instagram</a></li><li><a href="https://www.facebook.com/formulakartbahn">Facebook</a></li><li><a href="https://www.tiktok.com/@formulanuernbergkartbahn">TikTok</a></li><li><a href="impressum.html">Impressum</a></li><li><a href="datenschutz.html">Datenschutz</a></li></ul></div>
</div><div class="riese gross" aria-hidden="true">FORMULA<i>.</i>DE</div></footer>'''
def kopf(bild,alt,h1,sub,pos='50% 40%'):
    return f'<section class="seite"><figure>{img(bild,alt,extra=f"""data-zug style="object-position:{pos}" fetchpriority="high" """)}</figure><div class="schild rot"><h1>{h1}</h1><p class="vor">{sub}</p></div></section>'
def halb(bild,alt,h2,html,links=False,klasse='',id=''):
    return f'<section class="halb {"links" if links else ""} {klasse}" {f"id={id}" if id else ""}><figure>{img(bild,alt,"(max-width:820px) 100vw, 50vw")}</figure><div class="innen"><h2 class="ein">{h2}</h2>{html}</div></section>'
def haken(*a): return '<ul class="haken">'+''.join(f'<li class="ein">{x}</li>' for x in a)+'</ul>'
def tafel(h2,sub,rows,klasse='dunkel'):
    li=''.join(f'<li class="ein"><h3>{n}</h3><p>{t}</p><b class="num">{p}</b><a class="k" href="buchen.html?ticket={i}&amp;n={k}" aria-label="{n} buchen">Buchen</a></li>' for n,t,p,i,k in rows)
    return f'<section class="{klasse}" style="padding-top:var(--luft)"><div class="w"><h2 class="ein">{h2}</h2><p class="vor ein">{sub}</p></div><ul class="tafel">{li}</ul></section>'
def schluss(h2='Bereit für den Start?',btn='Startplatz buchen',href='buchen.html'):
    return f'<section class="rot"><div class="w schluss"><h2 class="ein">{h2}</h2><div class="reihe"><a class="k hell" href="{href}">{btn}</a></div></div></section>'
def anfrage(anlass,h2,sub):
    return f'''<section class="beton luft" id="anfrage"><div class="w karte"><div><h2 class="ein">{h2}</h2><p class="vor ein">{sub}</p><p class="vor">Lieber direkt? {TEL}<br>Mo bis Fr, 9:00 bis 15:30 Uhr</p></div>
<form data-anfrage class="felder" style="margin:0"><input type="hidden" name="anlass" value="{anlass}"><label class="feld">Name<input name="name" autocomplete="name" required></label><label class="feld">Telefon<input name="telefon" type="tel" autocomplete="tel" required></label><label class="feld">Wunschtermin<input name="datum" type="date"></label><label class="feld">Personen<input name="personen" type="number" min="1" inputmode="numeric"></label><label class="feld ganz">Was ist geplant?<textarea name="text" rows="4"></textarea></label><div class="ganz reihe" style="margin-top:8px"><button class="k" value="mail">Per E-Mail anfragen</button><button class="k stumm" value="wa">Per WhatsApp</button></div></form></div></section>'''
def modul():
    return f'''<section class="dunkel luft"><div class="w modul"><div><h2 class="ein">Wer ist schnell?</h2><p class="vor ein">Jede Runde wird gemessen. Schau live zu, wer auf der Strecke ist, oder sieh dir die Bestzeiten an. Nach der Fahrt bekommst du deine Zeiten als Ausdruck.</p><p class="vor ein">Zum ersten Mal hier? <a href="https://kiosk.sms-timing.com/formula-nuernberg/register">Fahrer online registrieren</a> und vor Ort Zeit sparen.</p></div>
<div class="rahmen ein">{img('helm8','Fahrer mit gelbem Helm in Kart Nummer 8, dahinter die Startreihe','(max-width:900px) 100vw, 55vw')}<div class="reihe"><button class="k" type="button" data-modul="besttimes">Bestzeiten zeigen</button><button class="k hell" type="button" data-modul="livetiming">Live-Timing zeigen</button></div></div></div><p class="w" style="margin-top:18px">Beim Klick werden Daten von SMS-Timing geladen.</p></section>'''

# ---------- Startseite
laufe=[('grid','Fahrer mit Helmen sitzen aufgereiht in ihren Karts','Einweisung','Check-in, Helm auf, kurze Einweisung. Helm und Rennoverall leihst du kostenlos.'),
('pulk','Drei Karts auf der Strecke','Warm-up','8 Minuten, um Kart und Strecke kennenzulernen.'),
('gelb','Kart fährt schräg an der rot-weißen Bande entlang','Qualifying','5 Minuten Vollgas. Deine beste Runde entscheidet über den Startplatz.'),
('karts','Aufgereihte Karts mit Startnummern','Ampelstart','Startaufstellung, rote Lichter, Stille. Dann gehen sie aus.'),
('rennen111','Zwei Karts im Zweikampf','Rennen','25 Minuten Rad an Rad. Zuschauer verfolgen alles live auf der Ergebnistafel.'),
('podium','Siegerehrung auf dem Podium vor dem Formula-Banner','Siegerehrung','Ab aufs Podium. Auf Wunsch mit Pokalen und Medaillen.')]
lam=[('kinder.html#geburtstag','nachwuchs','Kindergeburtstag','Qualifying, Startaufstellung, Rennen. Das Geburtstagskind fährt gratis.','40% 50%'),
('junggesellenabschied.html','jga','Junggesellenabschied','45 Minuten Rennen für bis zu 8 Leute, 592 €.','50% 50%'),
('firmenevents.html','gruppe','Firmenevent','Tagen auf 200 m², danach gegen den Chef antreten.','50% 60%'),
('weihnachtsfeier.html','sieger','Weihnachtsfeier','Erst Rennen, dann Buffet im geschmückten Bistro.','50% 50%'),
('rennen.html','weiss','Rennen für alle','111-Runden-Rennen, Vater-Sohn-Kartevent und mehr.','50% 50%'),
('mobile-kartbahn.html','truck','Mobile Kartbahn','Wir bauen die Strecke bei dir auf.','60% 50%')]
def pl(rows): return '<ul class="preisl">'+''.join(f'<li><span>{a}</span><b class="num">{b}</b></li>' for a,b in rows)+'</ul>'
def _lam(h,b,n,t,pos):
    x='loading="lazy" style="object-position:'+pos+'"'
    return '<a href="'+h+'">'+img(b,'','(max-width:900px) 100vw, 60vw',x)+'<span><span class="n">'+n+'</span><span class="d">'+t+'</span></span></a>'
LAM=''.join(_lam(*x) for x in lam)
HOME=f'''<section class="hero"><picture>{img('drift','Kart driftet mit Tempo an der rot-weißen Bande der Formula Kartbahn entlang',extra='data-zug fetchpriority="high"')}</picture>
<div class="w"><h1><span>Vollgas</span> <span>in Nürnberg</span></h1><div class="unter"><p class="vor">Deine Indoor-Kartbahn in der Kilianstraße. 6,5 PS, Zeitnahme auf jeder Runde und ein echter Ampelstart. Ab 35 € für 20 Minuten.</p><div class="reihe"><a class="k" href="buchen.html">Startplatz buchen</a></div></div></div></section>
{BANDE}<div class="dunkel"><div class="w heute"><strong data-heute>Täglich geöffnet</strong><span>Lieber anrufen? {TEL}</span></div></div>
<section class="luft"><div class="w aufst" data-mini><h2 class="ein">Auf die Plätze, <br>fertig, buchen …</h2><div><p class="vor ein">Besetzt eure Startplätze. 10 Karts passen gleichzeitig auf die Strecke.</p></div><div class="gridfeld ein" role="group" aria-label="Startaufstellung"></div>
<div><div class="wahl ein" role="group" aria-label="Ticket"><button data-t="e20" aria-pressed="true"><span>20 Minuten</span></button><button data-t="e30" aria-pressed="false"><span>30 Minuten</span></button><button data-t="k20" aria-pressed="false"><span>Kinder, 20 Minuten</span></button><button data-t="b30" aria-pressed="false"><span>Ganze Bahn</span></button></div>
<p class="summe gross num" data-summe aria-live="polite">140 €</p><p data-satz>4 Startplätze zu je 35 €</p><div class="reihe"><a class="k" data-weiter href="buchen.html?n=4">Weiter zum Termin</a></div></div></div></section>
<section class="lauf dunkel"><div class="fest"><div class="w titel"><h2>So läuft dein Rennen</h2><p class="vor">Wie in der Formel 1, nur dass du selbst fährst. Dieser Ablauf gilt für Gruppen, die die ganze Bahn mieten.</p></div><ol tabindex="-1">{''.join(f'<li>{img(b,a,"(max-width:900px) 84vw, 60vw")}<div><h3>{h}</h3><p>{t}</p></div></li>' for b,a,h,t in laufe)}</ol>{BANDE}</div></section>
<section class="zwei"><div class="rot"><figure>{img('profil','Kart in voller Fahrt von der Seite','(max-width:760px) 100vw, 50vw')}</figure><div class="innen"><h2 class="ein">Ab 16 Jahren</h2>{pl([('20 Minuten','35 €'),('30 Minuten','50 €'),('3er-Karte, 3 × 20 Minuten','95 €'),('5er-Karte, 5 × 20 Minuten','160 €'),('Ganze Bahn, ab 30 Minuten','384 €')])}<a class="k hell" href="kartfahren.html">Alle Preise ansehen</a></div></div>
<div class="beton"><figure>{img('kid','Junger Fahrer im Kart auf der Strecke','(max-width:760px) 100vw, 50vw')}</figure><div class="innen"><h2 class="ein">Kinder &amp; Teens</h2>{pl([('20 Minuten','27 €'),('30 Minuten','37 €'),('3er-Karte, 3 × 20 Minuten','70 €'),('5er-Karte, 5 × 20 Minuten','120 €'),('Basiskurs für Einsteiger ab 7','50 €')])}<a class="k" href="kinder.html">Mehr für Kinder &amp; Teens</a></div></div></section>
<section class="ampel dunkel">{img('karts','',extra='loading="lazy" aria-hidden="true"')}<div class="w"><h2 class="ein">Wie schnell startest du?</h2></div>
<div class="w"><div class="lampen" aria-hidden="true">{'<span><i></i><i></i></span>'*5}</div></div>
<div class="w unten"><output aria-live="polite"><strong>Bereit?</strong><span>Fünf rote Lichter gehen an. Sobald sie ausgehen, gibst du Gas.</span></output><button class="k gas" type="button"><span>Ampel an</span></button></div></section>
<section style="padding-top:var(--luft)"><div class="w"><h2 class="ein">Feiern mit Bestzeit</h2><p class="vor ein">Geburtstag, Junggesellenabschied oder die ganze Firma: Ihr fahrt, wir kümmern uns um den Rest.</p></div>
<div class="lam">{LAM}</div></section>
<section class="onb"><video data-auto muted loop playsinline preload="none" poster="assets/img/tempo.jpg" src="assets/video/onboard.mp4" aria-label="Onboard-Aufnahme aus einem Kart auf der Formula Kartbahn"></video><div class="w titel"><h2 class="ein">Sitz im Kart</h2></div>
<div class="w daten num"><p class="ein"><b>6,5 PS</b>pro Kart</p><p class="ein"><b>60 km/h</b>Spitze</p><p class="ein"><b>10 Karts</b>gleichzeitig</p><p class="ein"><b>25 Jahre</b>und mehr in Nürnberg</p></div></section>
{modul()}
{halb('bistro','Runde Bar im Formula Bistro','Boxenstopp im Bistro','<p class="vor ein">Hausgemachte Steinofenpizza, kalte Getränke und der Blick auf das nächste Rennen. Für Gruppen gibt es Buffets und Catering.</p><div class="reihe"><a class="k" href="bistro.html">Zum Bistro</a></div>')}
{halb('jubel','Fahrer mit rotem Helm jubelt im Kart','Verschenk Vollgas','<p class="vor ein">Gutscheine gibt es ab 10 €. Sie gelten für alle Fahrten auf der Kartbahn, Wertgutscheine auch im Bistro.</p><div class="reihe"><a class="k hell" href="gutscheine.html">Gutschein holen</a></div>',True,'rot')}
<section class="beton luft"><div class="w fragen"><div><h2 class="ein">Vor dem ersten Start</h2>{img('helme','Regal mit Leihhelmen in Rot, Grün und Schwarz','(max-width:820px) 100vw, 40vw')}</div><div>
<details open><summary>Muss ich reservieren?</summary><div><p>Ja, bitte immer vorher reservieren. So ist dein Platz sicher und du kommst nicht umsonst. Online geht das rund um die Uhr, telefonisch unter {TEL}.</p></div></details>
<details><summary>Was kostet der erste Besuch extra?</summary><div><p>Einmalig 2,50 € für die Registrierung, die wir aus Versicherungsgründen brauchen. Unter Leihhelmen ist eine Sturmhaube Pflicht, die gibt es für 2,50 € bei uns.</p></div></details>
<details><summary>Brauche ich eigene Ausrüstung?</summary><div><p>Nein. Helme und Rennoveralls leihst du bei uns kostenlos.</p></div></details>
<details><summary>Ab wann dürfen Kinder fahren?</summary><div><p>Ab 7 Jahren und 1,35 m Körpergröße. Die Karts für Kinder und Teens sind gedrosselt. Kinderfahrten enden täglich um 18:00 Uhr.</p></div></details>
<details><summary>Ich bin noch nie Kart gefahren. Geht das?</summary><div><p>Klar. Vor dem Start gibt es immer eine Einweisung. Für Kinder von 7 bis 12 Jahren haben wir den <a href="kinder.html#kurse">Basiskurs</a>.</p></div></details>
<details><summary>Können wir die Bahn für uns allein haben?</summary><div><p>Ja, für 30, 45 oder 60 Minuten ab 384 €. 8 Karts sind im Preis drin, höchstens 10 fahren gleichzeitig.</p></div></details></div></div></section>'''
seite('index.html','Formula Kartbahn Nürnberg | Indoor-Kart fahren und online buchen','Indoor-Kartbahn in Nürnberg mit 6,5-PS-Karts, Zeitnahme und echtem Ampelstart. Ab 35 Euro für 20 Minuten. Jetzt Startplatz buchen.',HOME)

# ---------- Unterseiten
seite('kartfahren.html','Kartfahren für Erwachsene in Nürnberg | Formula Kartbahn','Kartfahren ab 16 Jahren: 20 Minuten 35 Euro, 30 Minuten 50 Euro. Oder die ganze Bahn mieten ab 384 Euro.',
kopf('kurve','Fahrer mit schwarzem Helm im Kart, dahinter rot-weiße Banden','Kartfahren ab 16','Freies Fahren auf Zeit oder ein eigenes Rennen auf der ganzen Bahn.')
+tafel('Freies Fahren','Jede Fahrt mit Zeitnahme, Einführungs- und Auslaufrunde. Die Karten gelten nur für dich persönlich.',[('20 Minuten','Freies Fahren auf Zeit','35 €','e20',1),('30 Minuten','Mehr Runden, mehr Rhythmus','50 €','e30',1),('3er-Karte','3 × 20 Minuten, 10 € gespart','95 €','e20',1),('5er-Karte','5 × 20 Minuten, 15 € gespart','160 €','e20',1)]).replace('aria-label="3er-Karte buchen">Buchen','aria-label="Erste Fahrt für die 3er-Karte buchen">Fahrt buchen').replace('aria-label="5er-Karte buchen">Buchen','aria-label="Erste Fahrt für die 5er-Karte buchen">Fahrt buchen')
+halb('duell','Mehrere Karts dicht hintereinander in der Kurve','Die Bahn gehört euch','<div class="text"><p class="ein">Nach der Einweisung kämpft ihr im Qualifying um die Startplätze. Dann kommt der Ampelstart, und die Strecke gehört für 30, 45 oder 60 Minuten nur euch.</p><p class="ein">Den Stand seht ihr live auf der Ergebnistafel. Pokale und Medaillen bekommt ihr im Fanshop, mit ein paar Tagen Vorlauf auch graviert.</p></div>')
+tafel('Ganze Bahn mieten','8 Karts sind immer drin. Höchstens 10 Karts fahren gleichzeitig.',[('30 Minuten','Jedes weitere Kart 48 €','384 €','b30',8),('45 Minuten','Jedes weitere Kart 64 €','512 €','b45',8),('60 Minuten','Jedes weitere Kart 74 €','592 €','b60',8)],'beton')
+halb('helme','Regal voller Leihhelme','Das brauchst du','<p class="vor ein">Eigentlich nur dich und geschlossene Schuhe.</p>'.replace(' und geschlossene Schuhe','')+haken('Helm und Rennoverall leihen wir dir kostenlos.','Eine Sturmhaube ist unter Leihhelmen Pflicht. Sie kostet 2,50 €.','Beim ersten Besuch kommt die Registrierung für 2,50 € dazu.','<a href="https://kiosk.sms-timing.com/formula-nuernberg/register">Registriere dich vorab online</a> und spar dir das Warten.'),True)
+modul()+schluss())

seite('kinder.html','Kartfahren für Kinder und Jugendliche, Kindergeburtstag | Formula Nürnberg','Kartfahren ab 7 Jahren und 1,35 m. Kindergeburtstag mit Qualifying und Rennen, Basiskurs und Kinderkartschule in Nürnberg.',
kopf('nachwuchs','Kind mit Helm im Kart an der Startlinie','Kinder &amp; Teens','Für Nachwuchsfahrer von 7 bis 15 Jahren, ab 1,35 m Körpergröße.','50% 30%')
+tafel('Freies Fahren','Mit gedrosselten Karts und Zeitnahme. Die Fahrten enden täglich um 18:00 Uhr.',[('20 Minuten','Mit Einführungs- und Auslaufrunde','27 €','k20',1),('30 Minuten','Mit Einführungs- und Auslaufrunde','37 €','k30',1),('3er-Karte','3 × 20 Minuten, personenbezogen','70 €','k20',1),('5er-Karte','5 × 20 Minuten, personenbezogen','120 €','k20',1)]).replace('aria-label="3er-Karte buchen">Buchen','aria-label="Erste Fahrt für die 3er-Karte buchen">Fahrt buchen').replace('aria-label="5er-Karte buchen">Buchen','aria-label="Erste Fahrt für die 5er-Karte buchen">Fahrt buchen')
+halb('lachen','Lachendes Kind mit Sturmhaube, den gelben Helm vor sich','Geburtstag im Kart','<p class="vor ein">Ein richtiges Rennen mit Qualifying, Startaufstellung und Zeitausdruck.</p>'+haken('Das Geburtstagskind fährt gratis, bis vier Wochen nach dem Geburtstag.','Erstanmeldung und Sturmhaube sind schon im Preis.','Auf Wunsch gibt es Siegerehrung mit Medaillen und Pokalen.','Danach Pizza, Chicken Nuggets oder Pommes im Bistro.'),True,'rot','geburtstag')
+tafel('Rennen zum Geburtstag','Preis pro Fahrer. Mindestens 6 zahlende Fahrer, höchstens 10 pro Rennen. Fahrer ab 18 zahlen 40 €.',[('Kids','10 bis 13 Jahre, fliegender Start','30 €','gk',8),('Teens','Ab 14 bis zum 16. Geburtstag, mit Ampelstart','38 €','gt',8)],'hell')
+f'<section class="w" style="padding-block:28px var(--luft)"><p class="vor">Von jedem Kind brauchen wir die unterschriebene <a href="assets/docs/Haftungserklaerung-2025.pdf">Haftungserklärung der Eltern (PDF)</a>. Alles zum Mitnehmen steht im <a href="assets/docs/Geburtstagsrennen-2026.pdf">Geburtstagsflyer (PDF)</a>.</p></section>'
+halb('strecke','Einzelnes Kart auf der Strecke','Basiskurs','<p class="vor ein">Der sichere Einstieg für Kinder von 7 bis 12 Jahren. Jeden ersten Sonntag im Monat, 11 bis 12 Uhr. Im Januar 2027 fällt der Kurs aus.</p>'+haken('Einweisung in Kart und Rennregeln','Fahren unter Gelblicht und Bremsübungen','Freies Fahren mit persönlichen Tipps','50 € mit Sturmhaube und Medaille')+'<div class="reihe"><a class="k" href="buchen.html?ticket=basis&amp;n=1">Basiskurs buchen</a></div>',False,'beton','kurse')
+halb('fahrer11','Jugendlicher sitzt in Kart Nummer 11','Kinderkartschule','<p class="vor ein">Für Kinder von 12 bis 15 Jahren mit Erfahrung im Kart. Zwei Tage, je etwa 90 Minuten Theorie und Praxis.</p>'+haken('Fahrphysik, Flaggen und Rennregeln','Ideallinie, Bremsen und Kurventechnik','Ampelstart und Shortrace','150 € mit Nackenstütze, Sturmhaube und Kartführerschein')+'<p class="vor ein">Mit dem Kartführerschein fährst du ungedrosselt und darfst bei Jugendrennen starten. Termine auf Anfrage.</p>',True,'dunkel')
+anfrage('Kinderkartschule oder Gruppe','Gruppen und Kartschule','Für Kartschule, Schulausflüge, Jugendgruppen und Ferienprogramme beraten wir dich persönlich.'))

seite('events.html','Events auf der Kartbahn Nürnberg | Formula','Firmenevent, Junggesellenabschied, Weihnachtsfeier, Kindergeburtstag oder Rennveranstaltung auf der Formula Kartbahn in Nürnberg.',
kopf('gruppe','Große Gruppe jubelt auf der Kartbahn','Events mit Startnummer','Such dir den Anlass aus. Rennen, Essen und Siegerehrung bekommt ihr aus einer Hand.','50% 60%')
+'<div class="lam" style="margin-block:var(--luft)">'+LAM+'</div>'
+anfrage('Event','Erzähl uns von eurem Plan','Wir melden uns mit einem Vorschlag, der zu eurer Gruppe passt.'))

seite('firmenevents.html','Firmenevent und Tagungsraum in Nürnberg | Formula Kartbahn','Tagen auf 200 Quadratmetern und danach Kart fahren. Firmenevents mit Moderator, Siegerehrung und Buffet in Nürnberg.',
kopf('duell','Karts dicht hintereinander auf der Strecke','Meeting mit Boxengasse','Vormittags tagen, nachmittags Teamrennen. Beides unter einem Dach.','50% 60%')
+halb('tagung','Heller Tagungsraum mit Bestuhlung','200 m² Tagungsraum','<p class="vor ein">Für Tagungen, Produktpräsentationen und Schulungen.</p>'+haken('Bestuhlung nach Ihren Wünschen','Moderne Technik für Präsentationen','Eigene Servicetheke für Ihre Gäste','Catering auf Wunsch'),False,'beton')
+halb('sieger','Jubelnde Gruppe bei der Siegerehrung','Danach wird es laut','<div class="text"><p class="ein">Wir empfangen Sie mit alkoholfreien Cocktails im Bistro. Dann geht es über Warm-up und Qualifying ins Teamrennen. Ein Moderator führt durch den ganzen Ablauf.</p><p class="ein">Bei der Siegerehrung gibt es Sekt, auf Wunsch auch Pokale, Medaillen, Urkunden oder Siegerkränze.</p></div>',True,'dunkel')
+halb('buffet','Buffet mit Fingerfood','Buffet nach dem Rennen','<p class="vor ein">Eine große Auswahl an Buffets oder ein Catering nach Ihren Vorstellungen.</p><div class="reihe"><a class="k" href="bistro.html">Bistro und Buffets</a></div>')
+anfrage('Firmenevent','Angebot anfordern','Sagen Sie uns Termin, Personenzahl und was Sie vorhaben. Wir melden uns mit einem Angebot.'),'events.html')

seite('junggesellenabschied.html','Junggesellenabschied auf der Kartbahn Nürnberg | Formula','45 Minuten Rennpaket mit Warm-up, Qualifying, Ampelstart und Siegerehrung. Bis zu 8 Personen für 592 Euro.',
kopf('jga','Gruppe feiert mit Medaillen auf dem Podium','Letzte freie Runde','Junggesellenabschied mit Qualifying, Ampelstart und Sekt für den Sieger.','50% 40%')
+halb('orange','Kart in der Kurve an der Bande','45 Minuten Rennen',haken('8 Minuten Warm-up','5 Minuten Qualifying um die Startplätze','Startaufstellung mit Ampelstart','25 Minuten Rennen','Zeitausdruck mit Namen für jeden','Siegerehrung mit einer Flasche Sekt'),False,'dunkel')
+tafel('Das Paket','Für bis zu 8 Personen, höchstens 10 fahren mit. Pokale gibt es ab 15 € pro Stück.',[('Rennpaket','Jeder weitere Fahrer 74 €','592 €','jga',8)],'hell')
+halb('bistro','Bar im Formula Bistro','Weißwurst oder Pizza','<p class="vor ein">Startet mit einem Weißwurstfrühstück in den Tag oder holt euch nach dem Rennen Pizza aus dem Steinofen.</p><div class="reihe"><a class="k" href="buchen.html?ticket=jga&amp;n=8">Termin buchen</a><a class="k stumm" href="assets/docs/JGA-2026.pdf">Flyer als PDF</a></div>',True,'beton'),'events.html')

seite('weihnachtsfeier.html','Weihnachtsfeier auf der Kartbahn Nürnberg | Formula','Weihnachtsfeier mit Kartrennen, Siegerehrung und Buffet. Wetterunabhängig in der Halle in Nürnberg.',
kopf('sieger','Gruppe jubelt bei der Siegerehrung','Weihnachten mit Vollgas','Rennen, Siegerehrung und Buffet, drinnen und bei jedem Wetter.','50% 40%')
+halb('gelb','Kart fährt schräg an der Bande entlang','Weihnachtsrennen','<p class="vor ein">Ein Moderator begleitet euch durch den Abend. Den Ablauf passen wir an eure Gästezahl an.</p>'+haken('Warm-up auf der Strecke','Qualifying um die Startplätze','Rennen mit Ampelstart','Siegerehrung mit Pokalen und Siegersekt'),False,'dunkel')
+halb('buffet','Buffet mit angerichteten Platten','Danach wird gegessen','<p class="vor ein">Im weihnachtlich geschmückten Bistro erwartet euch ein Weihnachtsbuffet oder ein Catering nach Wunsch.</p>'+haken('Cocktail zum Empfang','Pokale, Medaillen oder Urkunden','Fotoecke für die Erinnerung'),True,'beton')
+anfrage('Weihnachtsfeier','Termin sichern','Die Termine im Advent sind begrenzt. Frag am besten früh an.'),'events.html')

seite('rennen.html','Rennveranstaltungen und 111-Runden-Rennen | Formula Nürnberg','111-Runden-Rennen, Vater-Sohn-Kartevent, Fast-and-Furious-Turniere und Inklusionstag auf der Formula Kartbahn Nürnberg.',
kopf('rennen111','Zwei Karts im Zweikampf','Rennen für alle','Profi, Freizeitfahrer oder Neuling: Hier findest du dein Rennen.')
+halb('weiss','Fahrer mit weißem Helm beim 111-Runden-Rennen','111 Runden','<p class="vor ein">Unser Ausdauertest. Du fährst im Team oder allein, und am Ende zählt, wer 111 Runden am besten übersteht.</p>',False,'rot')
+halb('nachwuchs','Junger Fahrer mit Helm im Kart','Vater und Sohn','<p class="vor ein">Zum Vatertag fahrt ihr zu zweit wie in Le Mans: abwechseln, durchhalten und die Rundenzahl schneller schaffen als die anderen.</p>',True,'beton')
+halb('speed','Kart in starker Schräglage mit Bewegungsunschärfe','Fast &amp; Furious','<p class="vor ein">Kommt ein neuer Teil ins Kino, gibt es bei uns das Turnier dazu. Zu gewinnen gibt es Kinotickets.</p>',False,'dunkel')
+halb('kart43','Fahrer in Kart Nummer 43 am Inklusionstag','Inklusionstag','<p class="vor ein">Einmal im Jahr, rund um den Buß- und Bettag: Kartfahren für alle, ohne feste Rennzeiten. Mit Schnupperrunden, gedrosselten Karts und Doppelsitzern.</p>',True)
+anfrage('Rennveranstaltung','Nächstes Rennen?','Schreib uns, welches Rennen dich interessiert. Aktuelle Termine posten wir auch auf Instagram.'),'events.html')

seite('mobile-kartbahn.html','Mobile Kartbahn mieten | Formula Nürnberg','Die Kartbahn kommt zu dir: Firmenparkplatz, Halle, Stadion oder Messe. Mit Karts, Strecke, Ausrüstung und Team.',
kopf('truck','Lkw und Karts der mobilen Kartbahn','Wir kommen zu dir','Die mobile Kartbahn macht aus Parkplatz, Halle oder Stadion eine Rennstrecke.','50% 60%')
+halb('bande','Karts zwischen rot-weißen Banden','Alles dabei','<p class="vor ein">Wir übernehmen Aufbau, Betreuung und Abbau.</p>'+haken('Karts und Strecke mit festen Sicherheitsbanden','Helme, Overalls und Handschuhe','Einweisung für jeden Gast','Unser Team ist die ganze Zeit vor Ort'),False,'dunkel')
+halb('blau','Kart in voller Fahrt','Geht fast überall','<p class="vor ein">Firmenparkplatz, Fabrikhalle, Stadion, Messegelände und sogar ein U-Bahn-Schacht. Tempo und Strecke passen wir an den Ort an.</p><div class="reihe"><a class="k" href="https://www.mobile-kartbahn.de/">mobile-kartbahn.de</a></div>',True,'beton')
+anfrage('Mobile Kartbahn','Wo soll die Strecke hin?','Schreib uns Ort, Datum und wie viel Platz du hast.').replace('beton luft','luft'),'events.html')

seite('bistro.html','Formula Bistro | Kartbahn Nürnberg','Steinofenpizza, Snacks und Getränke im Bistro der Formula Kartbahn. Buffets und Catering für Gruppen.',
kopf('bistro','Runde Bar im Formula Bistro','Boxenstopp','Unser Bistro direkt an der Kartbahn. Auch für Zuschauer.','50% 50%')
+halb('pokaltisch','Tisch mit Pokalen und Zielflagge','Nach dem Rennen','<p class="vor ein">Pizza aus dem Steinofen, Chicken Nuggets, Pommes und mehr. Hier wird jede Runde noch einmal gefahren.</p><div class="reihe"><a class="k" href="assets/docs/Speisekarte-Druck-2026.pdf">Speisekarte (PDF)</a></div>',False,'beton')
+halb('buffet','Buffet mit angerichteten Platten','Buffets für Gruppen','<p class="vor ein">Für Geburtstage, Firmenfeiern und Weihnachtsfeiern. Du wählst ein Buffet, oder wir stellen eins nach deinen Wünschen zusammen.</p>',True,'dunkel')
+anfrage('Buffet','Buffet anfragen','Für wie viele Leute dürfen wir decken?').replace('beton luft','luft'))

seite('gutscheine.html','Kart-Gutschein verschenken | Formula Kartbahn Nürnberg','Gutscheine für die Kartbahn Nürnberg ab 10 Euro. Online oder vor Ort.',
kopf('jubel','Fahrer jubelt mit erhobenem Arm im Kart','Verschenk Vollgas','Gutscheine ab 10 €. Sofort da, für jeden Anlass.','50% 40%')
+halb('pokale','Pokale im Regal','Gilt für alles, was fährt','<p class="vor ein">Für Fahrten, Events und Specials auf der Kartbahn. Wertgutscheine gelten auch im Bistro.</p><div class="reihe"><a class="k" href="https://www.formula.de/gutscheine/">Gutschein online kaufen</a></div>',False,'beton')
+halb('aussen','Gebäude der Formula Kartbahn von außen','Oder vor Ort abholen','<p class="vor ein">Komm während der Öffnungszeiten vorbei, Kilianstraße 102 in Nürnberg.</p><div class="reihe"><a class="k" href="kontakt.html">Zeiten und Anfahrt</a></div>',True,'dunkel'))

seite('sicherheit.html','Sicherheit auf der Kartbahn | Formula Nürnberg','Feste Sicherheitsbanden, geschultes Personal und Karts mit Stoßabsorbern: So sicher fährst du bei Formula Nürnberg.',
kopf('strecke','Kart auf der Strecke zwischen den Banden','Schnell, aber sicher','Wir regeln das Tempo passend zu Strecke und Fahrern.')
+halb('bande','Rot-weiße Banden aus der Nähe','Banden, die halten','<p class="vor ein">Unsere Streckenbegrenzung ist fest verankert und nimmt Aufprallenergie auf.</p>'+haken('Leitsystem der mobilen Kartbahn nach DIN-Spezifikation','Moderne Karts mit Stoßabsorbern','Durchdachter Streckenaufbau'),False,'dunkel')
+halb('grid','Fahrer mit Helmen in der Startreihe','Leute, die aufpassen','<p class="vor ein">Geschultes Personal ist vor, während und nach jeder Fahrt da.</p>'+haken('Einweisung mit klaren Regeln vor jedem Start','Bis zu 60 km/h, die Höchstgeschwindigkeit passen wir an die Fahrer an','Gedrosselte Karts für Kinder und Teens','Benzolfreier Sonderkraftstoff für bessere Luft in der Halle'),True,'beton')
+schluss('Sicher am Start?'))

seite('kontakt.html','Kontakt, Öffnungszeiten und Anfahrt | Formula Kartbahn Nürnberg','Formula Kartbahn, Kilianstraße 102, 90425 Nürnberg. Telefon 0911 3663030. Öffnungszeiten und Anfahrt.',
kopf('aussen','Gebäude der Formula Kartbahn in der Kilianstraße','Komm vorbei','Kilianstraße 102, 90425 Nürnberg','50% 50%')
+f'''<section class="luft"><div class="w karte"><div><h2 class="ein">Ruf an oder schreib</h2><p class="gross ein" style="margin-top:36px;line-height:1.35">{TEL}<br><a href="{WA}">0151 24129325</a><br><a href="mailto:buero@formula.de">buero@formula.de</a></p><p class="vor">Die Mobilnummer ist für WhatsApp. Unser Büro ist Montag bis Freitag von 9:00 bis 15:30 Uhr besetzt.</p><div class="reihe"><a class="k" href="https://www.google.com/maps/dir/?api=1&amp;destination=Kilianstra%C3%9Fe+102+90425+N%C3%BCrnberg">Route planen</a></div></div>
<div><h2 class="ein">Geöffnet</h2><ul class="preisl"><li><span>Montag bis Donnerstag</span><b>ab 17:00</b></li><li><span>Freitag</span><b>ab 15:00</b></li><li><span>Samstag</span><b>ab 11:00</b></li><li><span>Sonntag</span><b>ab 12:00</b></li></ul><h3 style="margin-top:36px">Weihnachtsferien 2026/27</h3><ul class="preisl" style="margin-top:12px"><li><span>27. bis 30. Dezember</span><b>ab 11:00</b></li><li><span>31. Dezember und 1. Januar</span><b>zu</b></li><li><span>2. bis 8. Januar</span><b>ab 11:00</b></li></ul></div></div></section>'''
+anfrage('Allgemeine Anfrage','Schreib uns','Fragen, Wünsche, Gruppen: Wir antworten zu den Bürozeiten.'))

# ---------- Buchung
G=[('erwachsene','kurve','Ab 16 Jahren'),('kinder','kid','Kinder &amp; Teens'),('bahn','duell','Ganze Bahn'),('feiern','jubel','Feiern')]
PF='<svg viewBox="0 0 20 20" aria-hidden="true"><path d="{}" fill="none" stroke="currentColor" stroke-width="4"/></svg>'
BUCH=f'''<div class="beton"><div class="w buch"><div><h1>Startplatz buchen</h1><p class="vor">Fahrt wählen, Karts besetzen, Termin aussuchen. <span id="wie">Dein Platz ist sofort gebucht.</span></p>
<section><h2>Was willst du fahren?</h2><div class="gruppen" role="group" aria-label="Art der Fahrt">{''.join(f'<button type="button" data-g="{g}" aria-pressed="false">{img(b,"","25vw","")}<span>{n}</span></button>' for g,b,n in G)}</div><div class="tickets" role="radiogroup" aria-label="Ticket"></div><p class="hin">Firmenevent, Weihnachtsfeier oder mehr als 10 Fahrer? <a href="events.html#anfrage">Hier anfragen</a>.</p></section>
<section><h2>Wer steht am Start?</h2><div class="gridfeld" role="group" aria-label="Anzahl der Fahrer"></div><p class="hin" id="ghin"></p><div class="zaehl" id="erstfeld"><button type="button" id="ew" aria-label="Einer weniger">−</button><output id="erst">0</output><button type="button" id="em" aria-label="Einer mehr">+</button><span>davon zum ersten Mal hier. Je 5 € für Registrierung und Sturmhaube.</span></div><p class="hin" id="kindhin">Bitte bringt für jedes Kind die unterschriebene <a href="assets/docs/Haftungserklaerung-2025.pdf">Haftungserklärung (PDF)</a> mit. Mindestgröße 1,35 m.</p></section>
<section id="tagwahl"><h2>An welchem Tag?</h2><div class="kal"><header><button type="button" id="zurueck" aria-label="Voriger Monat">{PF.format('M13 3 6 10l7 7')}</button><strong aria-live="polite"></strong><button type="button" id="vor" aria-label="Nächster Monat">{PF.format('M7 3l7 7-7 7')}</button></header><div class="tage"></div></div></section>
<section id="zeit"><h2>Um wie viel Uhr?</h2><p class="hin" id="zhin" aria-live="polite"></p><p class="fehler" id="zfehler" role="alert"></p><div class="zeiten"></div></section>
<section id="kontaktteil"><h2>Wer bucht?</h2><form id="kontakt" novalidate><div class="felder"><label class="feld">Name<input name="name" autocomplete="name"></label><label class="feld">Telefon<input name="telefon" type="tel" autocomplete="tel"></label><label class="feld ganz">E-Mail<input name="mail" type="email" autocomplete="email"></label><label class="feld ganz">Nachricht (freiwillig)<textarea name="text" rows="3"></textarea></label><label hidden>Firma<input name="firma" tabindex="-1" autocomplete="off"></label><label class="ok ganz"><input type="checkbox" name="ds"><span>Meine Angaben dürfen zur Bearbeitung der Reservierung gespeichert und genutzt werden. Mehr dazu im <a href="datenschutz.html">Datenschutz</a>.</span></label></div><p class="fehler" role="alert"></p></form></section></div>
<aside class="zettel" aria-label="Deine Buchung"><h2>Deine Fahrt</h2><dl><dt>Fahrt</dt><dd id="zt"></dd><dt>Fahrer</dt><dd id="zn"></dd><dt id="zel">Erstbesuch</dt><dd id="ze"></dd><dt>Tag</dt><dd id="zd"></dd><dt>Uhrzeit</dt><dd id="zz"></dd></dl><p class="total num" aria-live="polite"></p><p>Du zahlst vor Ort.</p><button class="k" form="kontakt" id="senden">Zahlungspflichtig buchen</button></aside></div>
<div class="balken"><strong class="num"></strong><button type="button" class="k">Weiter</button></div></div>
<div class="beton"><div class="w luft fertig" hidden><div><h2 id="ftitel" tabindex="-1" style="outline:0;font-size:clamp(1.7rem,4.6vw,4.4rem)">Jetzt nur noch abschicken</h2><p class="vor" id="fsatz" style="font-weight:700"></p><p class="vor" id="fhin"></p><p class="vor" id="fstorno" hidden>Doch keine Zeit? <a id="fstornolink">Buchung stornieren</a></p><p class="vor" id="eilig">Heute ist das Büro nicht besetzt oder dein Termin ist schon heute. Ruf am besten gleich an: {TEL}</p><div class="reihe" id="fweg"><a class="k" id="wa" target="_blank" rel="noopener">Per WhatsApp senden</a><a class="k stumm" id="ma">Per E-Mail senden</a></div><p class="vor"><a id="cal" download="kartfahren.ics">Termin im Kalender speichern</a></p><p class="vor"><button type="button" id="aendern" style="text-decoration:underline;padding:8px 0">Angaben ändern</button></p></div>{img('blau','Kart in voller Fahrt','(max-width:820px) 100vw, 45vw')}</div></div>'''
seite('buchen.html','Online buchen | Formula Kartbahn Nürnberg','Startplatz auf der Formula Kartbahn Nürnberg online anfragen: Fahrt, Fahrer, Tag und Uhrzeit wählen.',BUCH,klasse='buchung',js=f'<script src="assets/js/buchen.js?v={V}"></script>')

# ---------- Recht
seite('impressum.html','Impressum | Formula Kartbahn Nürnberg','Impressum der Kart Mohnlein GmbH & Co. KG.',f'''<section class="w luft schmal"><h1>Impressum</h1><h2>Anbieter</h2><p>Kart Mohnlein GmbH &amp; Co. KG<br>Kilianstraße 102<br>90425 Nürnberg</p><h2>Geschäftsführer</h2><p>Karlheinz Mohnlein</p><h2>Kontakt</h2><p>Telefon: +49 911 3663030<br>Telefax: +49 911 3663040<br>E-Mail: <a href="mailto:info@formula.de">info@formula.de</a></p><h2>Registereintrag</h2><p>Registergericht: Nürnberg<br>Registernummer: HRB 17864</p><h2>Umsatzsteuer-ID</h2><p>DE 186 147 504</p><h2>Streitbeilegung</h2><p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p><h2>Fotos</h2><p>Thomas Langer und Formula Nürnberg</p></section>''')
seite('datenschutz.html','Datenschutz | Formula Kartbahn Nürnberg','Datenschutzhinweise der Formula Kartbahn Nürnberg.',f'''<section class="w luft schmal"><h1>Datenschutz</h1><h2>Verantwortlich</h2><p>Kart Mohnlein GmbH &amp; Co. KG, Kilianstraße 102, 90425 Nürnberg, info@formula.de</p><h2>Diese Website</h2><p>Die Seite setzt keine Cookies und nutzt keine Analysedienste. Schriften, Bilder und Videos liegen auf dem eigenen Server.</p><h2>Online-Buchung</h2><p>Bei einer Buchung speichern wir Name, Telefonnummer, E-Mail-Adresse, deine Nachricht und die Daten der Fahrt auf unserem Webserver. Wir brauchen sie, um die Fahrt durchzuführen (Art. 6 Abs. 1 lit. b DSGVO). Du bekommst eine Bestätigung per E-Mail. 90 Tage nach dem Termin werden Name, Kontaktdaten und Nachricht automatisch gelöscht.</p><p>Zum Schutz vor Missbrauch speichern wir bei jeder Buchung einen verschlüsselten Wert deiner IP-Adresse für höchstens 24 Stunden.</p><h2>Anfragen per E-Mail und WhatsApp</h2><p>Die Anfrageformulare stellen in deinem Browser eine Nachricht zusammen. Wir erhalten sie erst, wenn du sie abschickst. Für WhatsApp gelten zusätzlich die Bedingungen von WhatsApp.</p><h2>Live-Timing und Bestzeiten</h2><p>Die Zeiten kommen von SMS-Timing. Sie werden erst geladen, wenn du auf den Knopf klickst. Dabei wird deine IP-Adresse an den Anbieter übertragen.</p><h2>Deine Rechte</h2><p>Du kannst Auskunft, Berichtigung, Löschung oder Einschränkung der Verarbeitung verlangen und dich beim Bayerischen Landesamt für Datenschutzaufsicht beschweren.</p></section>''')
open(f'{ZIEL}/assets/img/icon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#111214" d="M0 0h32v32H0z"/><path fill="#d81e26" d="M6 26 11 6h16l-1.300 5H15l-1 4h9l-1.300 5h-9L11.200 26z"/></svg>')
print('fertig')
