/* Erzeugt aus buchung/regeln.json, bitte dort ändern und neu bauen */
window.FORMULA = {
 "oeffnung": {
  "0": "12:00",
  "1": "17:00",
  "2": "17:00",
  "3": "17:00",
  "4": "17:00",
  "5": "15:00",
  "6": "11:00"
 },
 "letzterStart": "20:30",
 "taktMinuten": 30,
 "vorlaufMinuten": 30,
 "tageImVoraus": 120,
 "kinderEnde": "18:00",
 "karts": 10,
 "sonder": {
  "2026-12-24": null,
  "2026-12-25": null,
  "2026-12-26": {
   "ab": "14:00",
   "bis": "20:00"
  },
  "2026-12-27": {
   "ab": "11:00"
  },
  "2026-12-28": {
   "ab": "11:00"
  },
  "2026-12-29": {
   "ab": "11:00"
  },
  "2026-12-30": {
   "ab": "11:00"
  },
  "2026-12-31": null,
  "2027-01-01": null,
  "2027-01-02": {
   "ab": "11:00"
  },
  "2027-01-03": {
   "ab": "11:00"
  },
  "2027-01-04": {
   "ab": "11:00"
  },
  "2027-01-05": {
   "ab": "11:00"
  },
  "2027-01-06": {
   "ab": "11:00"
  },
  "2027-01-07": {
   "ab": "11:00"
  },
  "2027-01-08": {
   "ab": "11:00"
  }
 },
 "basiskursEntfaellt": [
  "2027-01"
 ],
 "erstbesuch": 5,
 "tickets": [
  {
   "id": "e20",
   "g": "erwachsene",
   "name": "20 Minuten",
   "info": "Freies Fahren mit Zeitnahme",
   "preis": 35,
   "art": "person",
   "min": 1,
   "dauer": 20,
   "block": 30,
   "klasse": "erwachsene",
   "erst": true
  },
  {
   "id": "e30",
   "g": "erwachsene",
   "name": "30 Minuten",
   "info": "Freies Fahren mit Zeitnahme",
   "preis": 50,
   "art": "person",
   "min": 1,
   "dauer": 30,
   "block": 30,
   "klasse": "erwachsene",
   "erst": true
  },
  {
   "id": "k20",
   "g": "kinder",
   "name": "20 Minuten",
   "info": "Bis 15 Jahre, ab 1,35 m",
   "preis": 27,
   "art": "person",
   "min": 1,
   "dauer": 20,
   "block": 30,
   "klasse": "kinder",
   "erst": true,
   "kind": true
  },
  {
   "id": "k30",
   "g": "kinder",
   "name": "30 Minuten",
   "info": "Bis 15 Jahre, ab 1,35 m",
   "preis": 37,
   "art": "person",
   "min": 1,
   "dauer": 30,
   "block": 30,
   "klasse": "kinder",
   "erst": true,
   "kind": true
  },
  {
   "id": "basis",
   "g": "kinder",
   "name": "Basiskurs",
   "info": "7 bis 12 Jahre, jeden ersten Sonntag im Monat",
   "preis": 50,
   "art": "person",
   "min": 1,
   "dauer": 60,
   "block": 60,
   "klasse": "basiskurs",
   "basis": true
  },
  {
   "id": "b30",
   "g": "bahn",
   "name": "30 Minuten",
   "info": "8 Karts inklusive, jedes weitere 48 €",
   "preis": 384,
   "art": "bahn",
   "min": 2,
   "dauer": 30,
   "block": 30,
   "klasse": "exklusiv",
   "extra": 48,
   "erst": true
  },
  {
   "id": "b45",
   "g": "bahn",
   "name": "45 Minuten",
   "info": "8 Karts inklusive, jedes weitere 64 €",
   "preis": 512,
   "art": "bahn",
   "min": 2,
   "dauer": 45,
   "block": 60,
   "klasse": "exklusiv",
   "extra": 64,
   "erst": true
  },
  {
   "id": "b60",
   "g": "bahn",
   "name": "60 Minuten",
   "info": "8 Karts inklusive, jedes weitere 74 €",
   "preis": 592,
   "art": "bahn",
   "min": 2,
   "dauer": 60,
   "block": 60,
   "klasse": "exklusiv",
   "extra": 74,
   "erst": true
  },
  {
   "id": "gk",
   "g": "feiern",
   "name": "Geburtstagsrennen Kids",
   "info": "10 bis 13 Jahre, Geburtstagskind fährt gratis",
   "preis": 30,
   "art": "geburtstag",
   "min": 7,
   "dauer": 60,
   "block": 60,
   "klasse": "exklusiv",
   "kindinfo": true
  },
  {
   "id": "gt",
   "g": "feiern",
   "name": "Geburtstagsrennen Teens",
   "info": "Ab 14 bis zum 16. Geburtstag, Geburtstagskind fährt gratis",
   "preis": 38,
   "art": "geburtstag",
   "min": 7,
   "dauer": 60,
   "block": 60,
   "klasse": "exklusiv",
   "kindinfo": true
  },
  {
   "id": "jga",
   "g": "feiern",
   "name": "Junggesellenabschied",
   "info": "45 Minuten Rennen, 8 Karts inklusive",
   "preis": 592,
   "art": "bahn",
   "min": 2,
   "dauer": 60,
   "block": 60,
   "klasse": "exklusiv",
   "extra": 74,
   "erst": true
  }
 ],
 "tel": "0911 3663030",
 "telLink": "+499113663030",
 "whatsapp": "4915124129325",
 "mail": "buero@formula.de",
 "api": "buchung/api.php",
 "zeitenKey": "Zm9ybXVsYS1udWVybmJlcmc6OTUyN2Q1ODAtZmNkMi00NTZjLWI0YmQtZDY5OGQ5OWVhNWZl"
};
