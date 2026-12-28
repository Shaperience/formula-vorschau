(() => {
const F = window.FORMULA, d = document, $ = (s, r = d) => r.querySelector(s), $$ = (s, r = d) => [...r.querySelectorAll(s)];
const ruhig = matchMedia('(prefers-reduced-motion:reduce)').matches;
const iso = t => `${t.getFullYear()}-${String(t.getMonth() + 1).padStart(2, '0')}-${String(t.getDate()).padStart(2, '0')}`;
const euro = n => n.toLocaleString('de-DE', { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 }) + ' €';
const min = s => { const [h, m] = s.split(':'); return h * 60 + +m; };
const uhr = m => `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`;
/* Öffnung eines Tages oder null */
const tag = t => { const k = iso(t); return k in F.sonder ? F.sonder[k] : { ab: F.oeffnung[t.getDay()] }; };
const preis = (t, n, erst = 0) => (t.art === 'person' ? t.preis * n : t.art === 'geburtstag' ? t.preis * (n - 1) : t.preis + Math.max(0, n - 8) * t.extra) + (t.erst ? erst * F.erstbesuch : 0);
Object.assign(F, { fn: { $, $$, iso, euro, min, uhr, tag, preis, ruhig } });

/* Menü */
const m = $('.menue');
const menue = an => { d.documentElement.classList.toggle('offen', an); m.setAttribute('aria-expanded', an); m.setAttribute('aria-label', an ? 'Menü schließen' : 'Menü öffnen'); d.body.style.overflow = an ? 'hidden' : ''; };
m.onclick = () => menue(!d.documentElement.classList.contains('offen'));
addEventListener('keydown', e => e.key === 'Escape' && menue(false));
matchMedia('(min-width:1081px)').addEventListener('change', () => menue(false));
$$('.kopf nav a').forEach(a => a.addEventListener('click', () => menue(false)));

/* Heute geöffnet? */
const h = $('[data-heute]');
if (h) {
  const j = new Date(), o = tag(j), nu = j.getHours() * 60 + j.getMinutes();
  if (o && !(o.bis && nu >= min(o.bis))) h.textContent = nu < min(o.ab) ? `Heute ab ${o.ab} Uhr geöffnet` : `Heute geöffnet seit ${o.ab} Uhr`;
  else { const t = new Date(j); let r; do { t.setDate(t.getDate() + 1); r = tag(t); } while (!r);
    h.textContent = `Heute geschlossen. ${t.toLocaleDateString('de-DE', { weekday: 'long', day: 'numeric', month: 'long' })} ab ${r.ab} Uhr`; }
}

/* Einfahren */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('da'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
$$('.ein').forEach(e => { const g = [...e.parentElement.children].filter(x => x.classList.contains('ein')); e.style.setProperty('--v', Math.min(g.indexOf(e), 6) * .07 + 's'); io.observe(e); });

/* Scroll: Bande rollt, Bilder ziehen nach, Rennablauf fährt quer */
const banden = $$('.bande i'), zug = $$('[data-zug]'), lauf = $('.lauf'), ol = $('.lauf ol');
let weg = 0;
const quer = () => lauf && innerWidth > 900 && !ruhig;
const mass = () => { if (!lauf) return; if (quer()) { weg = ol.scrollWidth - innerWidth; lauf.style.height = weg + $('.fest', lauf).offsetHeight + 'px'; } else { weg = 0; lauf.style.height = ''; ol.style.transform = ''; } };
let wartet = false;
const zeichne = () => { wartet = false; const y = scrollY;
  if (!ruhig) {
    banden.forEach(b => b.style.transform = `translateX(${(y * .9) % 245.4}px)`);
    zug.forEach(z => { const r = z.parentElement.getBoundingClientRect(); if (r.bottom > 0 && r.top < innerHeight) z.style.transform = `translateY(${-Math.max(0, Math.min(1, -r.top / r.height)) * 0 - Math.max(0, Math.min(1, (innerHeight - r.top) / (innerHeight + r.height))) * 10}%)`; });
  }
  if (weg) { const p = Math.max(0, Math.min(1, (y - lauf.offsetTop + parseFloat(getComputedStyle($('.fest', lauf)).top)) / weg)); ol.style.transform = `translateX(${-p * weg}px)`; }
};
const an = () => { if (!wartet) { wartet = true; requestAnimationFrame(zeichne); } };
addEventListener('scroll', an, { passive: true });
addEventListener('resize', () => { mass(); an(); });
addEventListener('load', () => { mass(); an(); }); mass(); zeichne();
/* Tastatur im Querlauf */
if (lauf) $$('li', ol).forEach((li, i, a) => li.addEventListener('focusin', () => { if (weg) scrollTo({ top: lauf.offsetTop + weg * i / (a.length - 1) }); }));

/* Event-Lamellen */
$$('.lam').forEach(l => { const as = $$('a', l); const auf = x => as.forEach(a => a.classList.toggle('auf', a === x)); auf(as[0]);
  as.forEach(a => { a.addEventListener('pointerenter', e => e.pointerType === 'mouse' && auf(a)); a.addEventListener('focus', () => auf(a)); }); });

/* Video nur abspielen, wenn sichtbar */
$$('video[data-auto]').forEach(v => { if (ruhig) { v.controls = true; return; } new IntersectionObserver(([e]) => e.isIntersecting ? v.play().catch(() => {}) : v.pause()).observe(v); });

/* Startaufstellung */
const farben = ['#f2b705', '#ffffff', '#2f7fd6', '#e4572e', '#3aa655', '#f2f2f2', '#8f5bd0', '#f2b705', '#28b5c8', '#ff7a1a'];
const kart = i => `<svg viewBox="0 0 120 70" aria-hidden="true"><g fill="#0a0b0c"><rect x="12" y="2" width="24" height="15" rx="4"/><rect x="12" y="53" width="24" height="15" rx="4"/><rect x="80" y="6" width="19" height="12" rx="3"/><rect x="80" y="52" width="19" height="12" rx="3"/></g><path d="M6 18h34l10-7h26l6 9h14l18 8v14l-18 8H82l-6 9H50l-10-7H6z" fill="#c9cdd2"/><path d="M50 11h26l6 9H46zM50 59h26l6-9H46z" fill="#d81e26"/><path d="M92 22l20 7v12l-20 7z" fill="#fff"/><path d="M14 24h26v22H14z" fill="#3a3e43"/><path d="M48 25h22v20H48z" fill="#17191b"/><path d="M52 24l22 5v3l-20-2zM52 46l22-5v-3l-20 2z" fill="#555b61"/><rect x="73" y="27" width="4" height="16" rx="2" fill="#0a0b0c"/><circle cx="52" cy="35" r="12" fill="${farben[i]}"/><path d="M57 25.5a12 12 0 0 1 0 19z" fill="#0a0b0c"/><text x="102" y="39" font-size="11" font-weight="900" font-family="Archivo" text-anchor="middle" fill="#111214">${i + 1}</text></svg>`;
F.fn.grid = (el, n, cb, mindest = () => 1) => {
  el.innerHTML = Array.from({ length: 10 }, (_, i) => `<button type="button" class="platz" aria-label="${i + 1} Fahrer">${kart(i)}<b aria-hidden="true">${i + 1}</b></button>`).join('');
  const ps = $$('.platz', el);
  const setze = (k, still) => { n = Math.max(mindest(), Math.min(10, k)); ps.forEach((p, i) => { p.classList.toggle('an', i < n); p.setAttribute('aria-pressed', i + 1 === n); $('svg', p).style.transitionDelay = still ? '0s' : (i % 5) * .03 + 's'; }); cb(n); };
  ps.forEach((p, i) => p.onclick = () => setze(i + 1 === n ? i : i + 1));
  setze(n, true); return setze;
};
const mini = $('[data-mini]');
if (mini) {
  let t = F.tickets[0], n = 4;
  const neu = () => { $('[data-summe]').textContent = euro(preis(t, n)); $('[data-satz]').textContent = t.art === 'bahn' ? `Die ganze Bahn für euch, ${n} Karts, ${t.dauer} Minuten.` : `${n} ${n === 1 ? 'Startplatz' : 'Startplätze'} zu je ${euro(t.preis)}, ${t.dauer} Minuten mit Zeitnahme.`; $('[data-weiter]').href = `buchen.html?ticket=${t.id}&n=${n}`; };
  const setze = F.fn.grid($('.gridfeld', mini), n, k => { n = k; neu(); }, () => t.min);
  $$('.wahl button', mini).forEach(b => b.onclick = () => { $$('.wahl button', mini).forEach(x => x.setAttribute('aria-pressed', x === b)); t = F.tickets.find(x => x.id === b.dataset.t); setze(n); });
}

/* Ampelstart */
const amp = $('.ampel');
if (amp) {
  const ls = $$('.lampen span', amp), b = $('.gas', amp), out = $('output', amp), txt = $('span', b);
  let z = 'bereit', los, uhren = [], best = Infinity;
  const zeig = (a, c) => { out.innerHTML = `<strong>${a}</strong><span>${c}</span>`; };
  const aus = () => { uhren.forEach(clearTimeout); uhren = []; ls.forEach(l => l.classList.remove('an')); };
  const druck = () => {
    if (z === 'bereit') {
      z = 'rot'; amp.classList.remove('los'); aus(); txt.textContent = 'Gas!'; zeig('Warten …', 'Wenn alle Lichter ausgehen, drückst du aufs Gas.');
      ls.forEach((l, i) => uhren.push(setTimeout(() => l.classList.add('an'), 700 * (i + 1))));
      uhren.push(setTimeout(() => { aus(); z = 'gruen'; requestAnimationFrame(() => los = performance.now()); los = performance.now(); amp.classList.add('los'); }, 3500 + 900 + Math.random() * 2400));
    } else if (z === 'rot') { aus(); z = 'bereit'; txt.textContent = 'Nochmal'; zeig('Frühstart', 'Die Lichter waren noch an. In echt heißt das: Strafe.'); }
    else if (z === 'gruen') {
      const s = (performance.now() - los) / 1000; best = Math.min(best, s); z = 'pause'; txt.textContent = 'Nochmal'; setTimeout(() => z = 'bereit', 500);
      const f = x => x.toFixed(3).replace('.', ',') + ' s';
      zeig(f(s), (s < .22 ? 'Wahnsinn. Du gehörst auf die Pole.' : s < .3 ? 'Starker Start. Damit bist du in der ersten Kurve vorn dabei.' : s < .42 ? 'Solide. Mit ein paar Runden Übung geht da noch was.' : 'Da sind schon ein paar vorbei. Komm trainieren.') + (best < s ? ` Deine Bestzeit: ${f(best)}` : ''));
    }
  };
  b.addEventListener('pointerdown', e => { if (e.button === 0) druck(); });
  b.addEventListener('keydown', e => { if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) { e.preventDefault(); druck(); } });
  b.addEventListener('click', e => { if (e.detail === 0 && e.pointerType !== 'mouse' && e.pointerType !== 'touch') druck(); });
  b.addEventListener('contextmenu', e => e.preventDefault());
}

/* Zeiten von SMS-Timing erst nach Klick laden */
$$('[data-modul]').forEach(b => b.onclick = () => { const f = d.createElement('iframe'); f.title = b.textContent.trim(); f.src = `https://modules.sms-timing.com/${b.dataset.modul}/?key=${F.zeitenKey}&locale=GER`; b.closest('.rahmen').replaceChildren(f); });

/* Anfrageformular */
$$('form[data-anfrage]').forEach(f => f.addEventListener('submit', e => {
  e.preventDefault(); const v = Object.fromEntries(new FormData(f)); const w = e.submitter && e.submitter.value === 'wa';
  const t = `Anfrage: ${v.anlass}\nName: ${v.name}\nWunschtermin: ${v.datum ? v.datum.split('-').reverse().join('.') : 'offen'}\nPersonen: ${v.personen || 'offen'}\nTelefon: ${v.telefon}\n\n${v.text || ''}`;
  if (w) open(`https://wa.me/${F.whatsapp}?text=${encodeURIComponent(t)}`, '_blank', 'noopener'); else location.href = `mailto:${F.mail}?subject=${encodeURIComponent('Anfrage ' + v.anlass)}&body=${encodeURIComponent(t)}`;
}));
})();

/* Vorschau auf GitHub Pages: nicht in Google aufnehmen */
if (/\.github\.io$/.test(location.hostname)) document.head.insertAdjacentHTML('beforeend', '<meta name="robots" content="noindex,nofollow">');
