---
id: mi-argentina
title: "Mi Argentina: what it gives, what personal data it asks, and how to get the same with less"
audience: person
country: AR
region: ""
language: en
topics: [mi-argentina, identity, personal-data, subsidies, anses, documents, privacy]
sources:
  - {name: "Mi Argentina, frequently asked questions", url: "https://www.argentina.gob.ar/miargentina/preguntasfrecuentes", kind: official, read_on: 2026-11-27}
  - {name: "Mi Argentina, help desk", url: "https://www.argentina.gob.ar/miargentina/mesadeayuda", kind: official, read_on: 2026-11-27}
  - {name: "Mi Argentina, terms and conditions (levels, data shared, biometrics)", url: "https://www.argentina.gob.ar/miargentina/terminos-y-condiciones", kind: official, read_on: 2026-11-27}
  - {name: "Mi Argentina, services available", url: "https://www.argentina.gob.ar/miargentina/servicios-disponibles", kind: official, read_on: 2026-11-27}
  - {name: "Mi Argentina, support form (lost e-mail, delete and recreate the account)", url: "https://www.argentina.gob.ar/formularios/consultas-miargentina", kind: official, read_on: 2026-11-27}
  - {name: "Mi Argentina, validate identity (app selfie or Punto Digital)", url: "https://www.argentina.gob.ar/miargentina/validar-identidad", kind: official, read_on: 2026-11-27}
  - {name: "Energy subsidies (SEF / ReSEF): apply and recover the request with DNI and e-mail", url: "https://www.argentina.gob.ar/subsidios", kind: official, read_on: 2026-11-27}
  - {name: "Boletin Oficial, Disp. DNRPA 343/2024 ('Habilitar a conducir' replaces the blue card)", url: "https://www.boletinoficial.gob.ar", kind: official, read_on: 2026-11-27}
  - {name: "AAIP, personal-data rights and complaints (Ley 25.326)", url: "https://www.argentina.gob.ar/aaip/datospersonales/derechos", kind: official, read_on: 2026-11-27}
  - {name: "AAIP, report a breach of the personal-data law", url: "https://www.argentina.gob.ar/denunciar-incumplimientos-de-la-ley-de-proteccion-de-datos-personales", kind: official, read_on: 2026-11-27}
  - {name: "Official warning: Mi Argentina and Tina never call or message asking for data or codes", url: "https://www.argentina.gob.ar/node/368460", kind: official, read_on: 2026-11-27}
as_of: 2026-11-27
expires: 2027-05-27
status: draft
licence: CC-BY-4.0
verified_by: ""
not_verified: ["read by a research assistant on 2026-11-27, not re-read by a person", "any two-factor option", "response time of the support form", "whether a validated phone alone recovers the account", "data retention after deleting the account", "whether every electricity and gas bill prints the subsidy line", "a keyless public lookup of health coverage", "the ANSES phone line number", "whether Mi ANSES and the contributions lookup need a separate login", "DNI digital for voting (press only: not accepted)", "2024-2026 leak claims (press only)"]
---

# Mi Argentina: what it gives, what it asks, and how to get the same with less

Written 2026-11-27. Mi Argentina is the national citizen app and site. It is useful for a few things, and for many others it only repeats what a bill, a phone line or another office already gives. **Rule of this repo:** before sending someone there, say what data it asks, what they get, and whether there is a way with less data (`AGENTS.md`).

## 1. Levels and the data each one costs

| level | what it asks | what it unlocks |
|---|---|---|
| **Level 1** (registration) | CUIL, e-mail, a password (8+ characters); phone optional | only public information linked to the CUIL |
| **Level 3** (validated identity) | a **selfie liveness check against the national ID registry (biometrics)** in the app; or in person at a Punto Digital; or the procedure number of a DNI renewal (valid 10 days) | every credential (DNI, licence, vehicle papers), appointments, health records, children, scholarships |

There is no level 2. Biometrics are used only to validate identity (terms). Other agencies receive name, DNI, CUIL/CUIT, occupation, birth date and address. The retention period is not stated.

## 2. Lost access

- **Forgot the password:** "¿Olvidaste tu contraseña?" with the registered e-mail; a validated phone is a second route.
- **No access to the e-mail anymore:** the support form has "no me llega el correo" and "I do not remember the e-mail, delete my account and create a new one". It asks name, CUIL (twice) and e-mail (twice). No answer deadline is published ("a la brevedad").
- **Lost the phone:** block the line with the carrier, then close open sessions in Mi cuenta > Seguridad from another device.
- **Scams:** Mi Argentina and its assistant Tina never call or write on WhatsApp asking for data or codes. Open the app or the site yourself; never from a link in a message.

## 3. What it gives, the data, and the alternative

| service | data asked | what you get | with less data or without Mi Argentina |
|---|---|---|---|
| **DNI digital** | level 3 | same legal validity as the card (2019 rule); complements it, does not replace it; **not accepted for voting** (electoral court, press) | the physical DNI does everything |
| driving licence (digital) | level 3 | national licence in the phone | the physical licence |
| **vehicle papers, authorise another driver** | level 3, plate, the driver's name and CUIL | the owner authorises or revokes a driver ("Habilitar a conducir", since late 2024; the blue card is no longer issued; old blue cards stay valid until the car is sold) | no paper alternative for new authorisations. Details: the vehicles guide of the sister repo bridgeai (`aibridge/vehiculos/`) |
| **energy subsidy (SEF / ReSEF)** status | DNI, procedure number, meter and client numbers, CUIL of adults, income, e-mail | status: in process / approved / denied | apply and recover the request number at argentina.gob.ar/subsidios with DNI and e-mail. **Whether you already have it can be read from the bill**: a subsidised price per kWh or m3 far below the unsubsidised tariff, or a subsidy line (`UTILITIES_AR.md` s.4) |
| ANSES payment date, plans | level 3 | payment date and notices | ANSES by phone or its own site |
| work history ("Mis empleos", payslip) | level 3 | employers, last contribution, payslip | ARCA's contributions lookup |
| consumer complaint (Ventanilla Unica Federal) | login | pre-filled form | the same form accepts other logins (RENAPER DNI or the fiscal key) |
| appointments (DNI, passport) | level 3 + a payment receipt | book, change, cancel | the civil registry in person |
| CUD (disability certificate) digital | level 3 | the certificate in the phone; toll exemption | the paper CUD |
| criminal-record certificate | level 3, an e-mail in your own name | the certificate by e-mail | the registry's own channels |
| health: coverage, vaccines, prescriptions (last 60 days) | level 3 | records in one place | the clinic, the health insurer |

**What it does not do:** no ARCA tax services (monotributo, payments) inside the app.

## 4. Your rights over the data (Ley 25.326)

- **Access** to your data, free every 6 months: the controller answers in 10 calendar days. **Rectify or delete:** 5 business days.
- If they do not answer: complaint to the **AAIP** (the data-protection authority) with a copy of your request and proof it was received; or a habeas data action in court.
- **Deleting the account:** Configurar mi cuenta > Eliminar mi cuenta. What happens to the data afterwards is not stated: ask the AAIP route above if it matters.
- Incidents: in October 2021 national-registry data of public figures were published; the registry called it misuse of a credential given to a public body and filed a criminal complaint (press). Later leak claims are press only.

## 5. In short

- Worth it: authorising a driver, a quick DNI or CUD in the phone if you use it, checking a subsidy application you already made.
- Not needed: knowing whether you have the energy subsidy (the bill says it), ANSES dates (phone), consumer complaints (other logins).
- Level 3 costs your biometrics. Do it when a service you need requires it, not by default.

## Not verified

See the front-matter list.
