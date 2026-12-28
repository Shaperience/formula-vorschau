(() => {
const F = window.FORMULA, { $, $$, iso, euro, min, uhr, tag, preis, grid } = F.fn, d = document;
const q = new URLSearchParams(location.search);
const lang = t => t.toLocaleDateString('de-DE', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
const heute = new Date(); heute.setHours(0, 0, 0, 0);
const ende = new Date(heute); ende.setDate(ende.getDate() + F.tageImVoraus);
const st = { t: F.tickets.find(t => t.id === q.get('ticket')) || F.tickets[0], n: Math.min(10, Math.max(1, +q.get('n') || 2)), erst: 0, tag: null, zeit: null };
let monat = new Date(heute.getFullYear(), heute.getMonth(), 1);

/* Belegung vom Server. Ohne Server (belegt = null) geht die Anfrage per WhatsApp oder E-Mail raus. */
let belegt = null;
const lade = async () => { try { const r = await fetch(F.api, { cache: 'no-store' }); if (!r.ok) throw 0; belegt = (await r.json()).belegung; } catch { belegt = null; } };
const frei = (t, z, ti = st.t) => {
  if (!belegt) return F.karts;
  const b = belegt[iso(t)] || {}; let f = F.karts;
  for (let x = Math.floor(min(z) / F.taktMinuten) * F.taktMinuten; x < min(z) + ti.block; x += F.taktMinuten) { const s = b[uhr(x)]; if (s) f = Math.min(f, ti.klasse === 'exklusiv' || s.klasse !== ti.klasse ? 0 : s.frei); }
  return f;
};
const offen = t => zeiten(t).filter(z => frei(t, z) >= st.n);

/* freie Startzeiten eines Tages für ein Ticket */
const zeiten = (t, ti = st.t) => {
  const o = tag(t); if (!o || t < heute || t > ende) return [];
  if (ti.basis) { if (t.getDay() !== 0 || t.getDate() > 7 || F.basiskursEntfaellt.includes(iso(t).slice(0, 7))) return []; return +t === +heute && new Date().getHours() >= 10 ? [] : ['11:00']; }
  let bis = min(F.letzterStart); if (o.bis) bis = Math.min(bis, min(o.bis) - ti.dauer); if (ti.kind) bis = Math.min(bis, min(F.kinderEnde) - ti.dauer);
  const j = new Date(), ab = +t === +heute ? j.getHours() * 60 + j.getMinutes() + 30 : 0, r = [];
  for (let x = min(o.ab); x <= bis; x += F.taktMinuten) if (x >= ab) r.push(uhr(x));
  return r;
};

const gruppen = $$('.gruppen button');
const malTickets = () => {
  gruppen.forEach(b => b.setAttribute('aria-pressed', b.dataset.g === st.t.g));
  $('.tickets').innerHTML = F.tickets.filter(t => t.g === st.t.g).map(t => `<label><input type="radio" name="ticket" value="${t.id}" ${t === st.t ? 'checked' : ''}><span><b>${t.name}</b><small>${t.info}</small></span><em>${euro(t.preis)}</em></label>`).join('');
  $$('.tickets input').forEach(i => i.onchange = () => nimm(F.tickets.find(t => t.id === i.value)));
};
const nimm = t => { st.t = t; setze(st.n); abgleich(); malInfo(); };
const abgleich = () => { if (st.tag && !offen(st.tag).length) st.tag = st.zeit = null; if (st.tag && !offen(st.tag).includes(st.zeit)) st.zeit = null; malKal(); malZeit(); zettel(); };
gruppen.forEach(b => b.onclick = () => { const t = F.tickets.find(t => t.g === b.dataset.g); st.t = t; malTickets(); nimm(t); });
const malInfo = () => {
  const t = st.t; $('#erstfeld').hidden = !t.erst;
  $('#ghin').textContent = t.art === 'geburtstag' ? 'Mindestens 6 zahlende Fahrer plus Geburtstagskind, höchstens 10 Karts. Erstanmeldung und Sturmhaube sind schon drin.' : t.art === 'bahn' ? '8 Karts sind im Preis drin. Höchstens 10 Karts auf der Bahn.' : t.basis ? 'Ab 7 Jahren und 1,35 m. Sturmhaube und Medaille sind im Preis drin.' : 'Tippe auf den letzten besetzten Startplatz. Bis zu 10 Karts fahren gleichzeitig.';
  $('#kindhin').hidden = !(t.kind || t.kindinfo || t.basis);
};

/* Kalender */
const malKal = () => {
  const y = monat.getFullYear(), m = monat.getMonth(), erster = (new Date(y, m, 1).getDay() + 6) % 7, letzte = new Date(y, m + 1, 0).getDate();
  $('.kal strong').textContent = monat.toLocaleDateString('de-DE', { month: 'long', year: 'numeric' });
  $('#zurueck').disabled = monat <= heute; $('#vor').disabled = new Date(y, m + 1, 1) > ende;
  let s = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'].map(x => `<div class="wt">${x}</div>`).join('') + '<span></span>'.repeat(erster);
  for (let i = 1; i <= letzte; i++) { const t = new Date(y, m, i), z = offen(t), voll = !z.length && zeiten(t).length; s += `<button type="button" class="tag" data-d="${i}" ${z.length ? '' : 'disabled'} aria-pressed="${!!st.tag && +st.tag === +t}" aria-label="${lang(t)}${z.length ? '' : voll ? ', ausgebucht' : ', nicht buchbar'}">${i}${z.length ? `<small>ab ${+z[0].slice(0, 2)}${z[0].endsWith('00') ? '' : z[0].slice(2)} Uhr</small>` : voll ? '<small>voll</small>' : ''}</button>`; }
  $('.tage').innerHTML = s;
  $$('.tag').forEach(b => b.onclick = () => { st.tag = new Date(y, m, +b.dataset.d); if (!offen(st.tag).includes(st.zeit)) st.zeit = null; if (st.t.basis) st.zeit = '11:00'; malKal(); malZeit(); zettel(); $(`.tag[data-d="${b.dataset.d}"]`).focus({ preventScroll: true }); });
};
const blaettern = k => { monat = new Date(monat.getFullYear(), monat.getMonth() + k, 1); malKal(); };
$('#zurueck').onclick = () => blaettern(-1); $('#vor').onclick = () => blaettern(1);
const malZeit = () => {
  const z = st.tag ? zeiten(st.tag) : [];
  $('#zfehler').textContent = '';
  $('#zhin').textContent = st.tag ? lang(st.tag) + (st.t.kind ? '. Kinderfahrten enden um 18:00 Uhr.' : '') : 'Wähle zuerst einen Tag.';
  $('.zeiten').innerHTML = z.map(x => { const f = frei(st.tag, x), zu = f < st.n; return `<button type="button" data-z="${x}" aria-pressed="${x === st.zeit}" ${zu ? 'disabled' : ''}>${x}${belegt ? `<small>${!f ? 'belegt' : st.t.klasse === 'exklusiv' ? 'frei' : f === 1 ? '1 Platz' : f + ' Plätze'}</small>` : ''}</button>`; }).join('');
  $$('.zeiten button').forEach(b => b.onclick = () => { st.zeit = b.dataset.z; $$('.zeiten button').forEach(x => x.setAttribute('aria-pressed', x === b)); zettel(); });
};

/* Zettel */
const gname = { erwachsene: 'Erwachsene', kinder: 'Kinder & Teens', bahn: 'Ganze Bahn', feiern: '' };
const tname = () => [gname[st.t.g], st.t.name].filter(Boolean).join(', ');
const zettel = () => {
  const g = euro(preis(st.t, st.n, st.erst));
  $('#zt').textContent = tname(); $('#zn').textContent = st.n; $('#zd').textContent = st.tag ? st.tag.toLocaleDateString('de-DE', { weekday: 'short', day: '2-digit', month: '2-digit', year: 'numeric' }) : 'offen'; $('#zz').textContent = st.zeit ? st.zeit + ' Uhr' : 'offen';
  $('#ze').hidden = $('#zel').hidden = !(st.t.erst && st.erst); $('#ze').textContent = `${st.erst} × ${euro(F.erstbesuch)}`;
  $$('.total,.balken strong').forEach(e => e.textContent = g); $('#erst').textContent = st.erst;
};
let bereit = false;
const setze = grid($('.gridfeld'), Math.max(st.n, st.t.min), n => { st.n = n; st.erst = Math.min(st.erst, n); if (bereit) abgleich(); }, () => st.t.min);
$('#ew').onclick = () => { st.erst = Math.max(0, st.erst - 1); zettel(); }; $('#em').onclick = () => { st.erst = Math.min(st.n, st.erst + 1); zettel(); };

/* Absenden */
const fo = $('#kontakt'), fehl = $('#kontakt .fehler');
const pruef = () => {
  $$('[aria-invalid]', fo).forEach(e => e.removeAttribute('aria-invalid'));
  const halt = (el, s) => { fehl.textContent = s; el.scrollIntoView({ block: 'center' }); return false; };
  if (!st.tag) return halt($('.kal'), 'Bitte wähle einen Tag.');
  if (!st.zeit) return halt($('#zeit'), 'Bitte wähle eine Uhrzeit.');
  for (const [n, s, ok] of [['name', 'Bitte gib deinen Namen ein.', v => v.trim().length > 1], ['telefon', 'Bitte gib eine Telefonnummer an, damit wir bestätigen können.', v => v.replace(/\D/g, '').length > 5], ['mail', 'Bitte prüfe deine E-Mail-Adresse.', v => /^\S+@\S+\.\S+$/.test(v)]]) { const i = fo.elements[n]; if (!ok(i.value)) { i.setAttribute('aria-invalid', 'true'); i.focus(); fehl.textContent = s; return false; } }
  if (!fo.elements.ds.checked) { fo.elements.ds.focus(); fehl.textContent = 'Bitte bestätige den Datenschutzhinweis.'; return false; }
  fehl.textContent = ''; return true;
};
const text = () => [`Reservierungsanfrage Formula Kartbahn`, ``, `Fahrt: ${tname()}`, `Fahrer: ${st.n}`, st.t.erst && st.erst ? `Davon zum ersten Mal: ${st.erst}` : null, `Tag: ${lang(st.tag)}`, `Uhrzeit: ${st.zeit} Uhr`, `Preis: ${euro(preis(st.t, st.n, st.erst))}`, ``, `Name: ${fo.elements.name.value}`, `Telefon: ${fo.elements.telefon.value}`, `E-Mail: ${fo.elements.mail.value}`, fo.elements.text.value ? `Nachricht: ${fo.elements.text.value}` : null].filter(x => x !== null).join('\n');
const ics = () => { const s = iso(st.tag).replace(/-/g, ''), a = min(st.zeit), f = x => `${s}T${uhr(x).replace(':', '')}00`; return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Formula Kartbahn//DE', 'BEGIN:VEVENT', `UID:${Date.now()}@formula.de`, `DTSTAMP:${new Date().toISOString().replace(/[-:]|\.\d+/g, '')}`, `DTSTART:${f(a)}`, `DTEND:${f(a + st.t.dauer)}`, `SUMMARY:Kartfahren bei Formula ${belegt ? '' : ' (angefragt)'}`, 'LOCATION:Kilianstraße 102\\, 90425 Nürnberg', `STATUS:${belegt ? 'CONFIRMED' : 'TENTATIVE'}`, 'END:VEVENT', 'END:VCALENDAR'].join('\r\n'); };
fo.addEventListener('submit', async e => {
  e.preventDefault(); if (!pruef()) return;
  let antwort = null;
  if (belegt) {
    const b = $('#senden'); b.disabled = true; fehl.textContent = '';
    try {
      const r = await fetch(F.api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ticket: st.t.id, fahrer: st.n, erstbesuch: st.erst, tag: iso(st.tag), zeit: st.zeit, name: fo.elements.name.value, telefon: fo.elements.telefon.value, mail: fo.elements.mail.value, text: fo.elements.text.value, firma: fo.elements.firma.value, einwilligung: fo.elements.ds.checked }) });
      const a = await r.json();
      if (r.ok) antwort = a;
      else { if (r.status === 409) { await lade(); abgleich(); $('#zeit').scrollIntoView(); } fehl.textContent = $('#zfehler').textContent = a.fehler; }
    } catch { fehl.textContent = `Keine Verbindung. Falls keine Bestätigung kommt, ruf bitte an: ${F.tel}.`; }
    b.disabled = false;
    if (!antwort) return;
  }
  const gesendet = !!antwort;
  const t = encodeURIComponent(text()), w = [0, 6].includes(new Date().getDay()) || iso(new Date()) in F.sonder && F.sonder[iso(new Date())] === null, bald = +st.tag === +heute;
  $('#wa').href = `https://wa.me/${F.whatsapp}?text=${t}`; $('#ma').href = `mailto:${F.mail}?subject=${encodeURIComponent('Reservierung ' + iso(st.tag).split('-').reverse().join('.') + ', ' + st.zeit + ' Uhr')}&body=${t}`;
  $('#cal').href = URL.createObjectURL(new Blob([ics()], { type: 'text/calendar' }));
  $('#fsatz').textContent = `${lang(st.tag)}, ${st.zeit} Uhr. ${tname()}, ${st.n} ${'Fahrer'}, ${euro(preis(st.t, st.n, st.erst))}.`;
  $('#ftitel').textContent = gesendet ? 'Du stehst am Start' : 'Jetzt nur noch abschicken'; $('#fweg').hidden = gesendet;
  $('#fhin').textContent = gesendet ? `Deine Buchungsnummer ist ${antwort.nr}. ` + (antwort.mail ? 'Die Bestätigung ist per E-Mail unterwegs.' : 'Bitte notiere sie dir, die E-Mail ließ sich nicht verschicken.') : 'Schick uns die fertige Nachricht per WhatsApp oder E-Mail. Dein Startplatz ist fest, sobald wir bestätigt haben.';
  $('#fstorno').hidden = !gesendet; if (gesendet) { $('#fstornolink').href = antwort.storno; $('#aendern').parentElement.hidden = true; }
  $('#eilig').hidden = gesendet || !(w || bald);
  $('.buch').hidden = true; $('.balken').hidden = true; $('.fertig').hidden = false; scrollTo({ top: 0, behavior: 'instant' }); $('#ftitel').focus({ preventScroll: true });
});
$('#aendern').onclick = () => { $('.fertig').hidden = true; $('.buch').hidden = false; $('.balken').hidden = false; scrollTo({ top: 0, behavior: 'instant' }); };
(async () => {
  await lade(); bereit = true;
  if (!belegt) { $('#wie').textContent = 'Wir bestätigen dir deinen Platz persönlich.'; $('#senden').textContent = 'Weiter'; }
  if (!offen(heute).length) { const t = new Date(heute); for (let i = 0; i < F.tageImVoraus && !offen(t).length; i++) t.setDate(t.getDate() + 1); if (offen(t).length) monat = new Date(t.getFullYear(), t.getMonth(), 1); }
  malTickets(); malKal(); malZeit(); malInfo(); zettel();
})();
/* Mobiler Balken führt zum nächsten offenen Schritt */
$('.balken button').onclick = () => (!st.tag ? $('#tagwahl') : !st.zeit ? $('#zeit') : $('#kontaktteil')).scrollIntoView();
})();
