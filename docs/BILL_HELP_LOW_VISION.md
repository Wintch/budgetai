---
id: bill-help-low-vision
title: "Helping a person with low vision read and pay a household bill (assistant script, Argentina)"
audience: helper
country: AR
region: ""
language: en
topics: [accessibility, low-vision, bills, payments, photos, scams]
sources:
  - {name: "ABBYY FineReader guide: photographing documents (flash, glare, light)", url: "https://help.abbyy.com/en-us/finereader/16/user_guide/fotogeneral", kind: secondary, read_on: 2026-11-26}
  - {name: "Google Lookout help (text and documents modes, Spanish, snapshot tip)", url: "https://support.google.com/accessibility/android/answer/9031274?hl=es-419", kind: official, read_on: 2026-11-26}
  - {name: "Apple iPhone Magnifier detection mode (text read aloud)", url: "https://support.apple.com/en-mn/guide/iphone/iph32deb9296/ios", kind: official, read_on: 2026-11-26}
  - {name: "Microsoft: Seeing AI on Android, languages", url: "https://blogs.microsoft.com/accessibility/seeing-ai-app-launches-on-android-including-new-and-updated-features-and-new-languages/", kind: official, read_on: 2026-11-26}
  - {name: "Be My Eyes app (free volunteers, Be My AI)", url: "https://www.bemyeyes.com/mobile-app", kind: official, read_on: 2026-11-26}
  - {name: "BCRA texto ordenado 'Proteccion de los usuarios de servicios financieros' s.2.2 (accessible ATMs, text-to-voice home banking, no extra charges)", url: "https://www.bcra.gob.ar/archivos/Pdfs/Texord/t-pusf.pdf", kind: official, read_on: 2026-11-26}
  - {name: "BCRA, direct debit: stop and reversal", url: "https://www.bcra.gob.ar/debito-directo/", kind: official, read_on: 2026-11-26}
  - {name: "BCRA, recommendations to avoid virtual scams", url: "https://www.bcra.gob.ar/noticias/recomendaciones-del-bcra-para-evitar-estafas-virtuales/", kind: official, read_on: 2026-11-26}
  - {name: "Chequeado: fake Edenor/Edesur messages (official WhatsApp numbers)", url: "https://chequeado.com/ultimas-noticias/advierten-por-falsos-mensajes-de-edesur-y-edenor-que-anuncian-cortes-de-luz-programados-como-evitar-caer-en-la-estafa/", kind: secondary, read_on: 2026-11-26}
  - {name: "Chequeado: a real Metrogas cut notice with a QR to its verified WhatsApp", url: "https://chequeado.com/nota/este-aviso-de-corte-de-servicio-de-metrogas-no-es-una-estafa-es-verdadero-y-el-qr-remite-a-su-linea-de-whatsapp-verificada", kind: secondary, read_on: 2026-11-26}
  - {name: "Cuenta DNI FAQ (pay with numeric code or QR; agenda)", url: "https://www.bancoprovincia.com.ar/cuentadni/contenidos/cdniComerciosFaq/", kind: official, read_on: 2026-11-26}
  - {name: "C5N: paying an overdue Edenor bill (pay points, client number)", url: "https://www.c5n.com/sociedad/como-pago-una-factura-vencida-edenor-n118157", kind: secondary, read_on: 2026-11-26}
  - {name: "Ambito: paying bills with Mercado Pago", url: "https://www.ambito.com/informacion-general/mercado-pago-como-pagar-cuentas-y-servicios-la-aplicacion-n5761823", kind: secondary, read_on: 2026-11-26}
  - {name: "Social tariffs overview (gas, water caso social, electricity by province)", url: "https://www.argentina.gob.ar/node/1540", kind: official, read_on: 2026-11-26}
  - {name: "CABA Ley 2.982, priority attention", url: "https://digesto.buenosaires.gob.ar/documento/download/Ley%20Ciudad-2982__d70cd742ddf37d021349d68420300e384b2944e4.pdf", kind: official, read_on: 2026-11-26}
as_of: 2026-11-26
expires: 2027-05-26
status: draft
licence: CC-BY-4.0
verified_by: ""
not_verified: ["sources were read by a research assistant on 2026-11-26, not re-read by a person", "fees for the payer at pay points, banks and wallets", "crediting times per channel (press only)", "whether each company's bills can be paid by client number without the paper bill", "screen-reader support of specific bank and wallet apps", "a national priority-attention law for people with disabilities (only the City of Buenos Aires law was found)"]
---

# Helping a person with low vision read and pay a household bill

Written 2026-11-26. For an assistant (a chat bot with image input, or a person on the phone) helping someone who sees little and asks "how much is it?" or "where do I pay?". Talk in the person's language, in short sentences, one step at a time; wait for an answer before the next step.
Rules from this repo apply: never invent a number (if a digit is not readable, say so), and a photo of a bill is personal data (a home model reads it first; a cloud model only with consent; do not keep the image longer than needed).

## 1. Ask for the photo

Say what to do, one instruction at a time:
1. "Put the bill flat on a table, near a window or under the room light." Daylight from the side is best.
2. **Flash: off.** Glossy or thermal paper gives a white glare spot that hides numbers. Turn the flash on only if the room is dark and there is no other light, and then hold the phone farther away (about 50 cm) and zoom.
3. "Hold the phone upright over the bill, with both hands, elbows on the table. Fill the screen with the whole page." Tap the screen once on the bill to focus, then take the photo and stay still a second.
4. If the bill is on a phone or computer screen: a **screenshot**, not a photo of the screen.
5. A second photo of the payment part (the stub with the barcode, amount and due dates) helps when the first is small.

People who use them already: Lookout (Android), Magnifier or VoiceOver text recognition (iPhone), Seeing AI read text aloud in Spanish; Be My Eyes connects to a free volunteer by video. Offer them, do not require them.

## 2. Check you can read it, before saying anything

Read these four things, and only say a number when every digit is sure:
- **Company and service** (electricity, gas, water, phone, municipal fee).
- **Amount** to pay.
- **Due date**, and the second due date with its surcharge if there is one.
- **Payment code** (barcode, "codigo de pago electronico" or client number).

If something is not readable, say exactly what to fix, not "try again":
- "There is a white glare on the right side: turn off the flash or tilt the bill a little."
- "It is dark: move closer to the window."
- "It is blurred: hold still a second after tapping."
- "The bottom is cut off: move the phone back a bit."
Do not read out the full account number, the person's name or address unless they ask; they are not needed to answer "how much and when".

## 3. Say it plainly, with a sanity check

"It is the electricity bill. It is 48,730 pesos (invented example). It is due on the 18th. After that, on the 23rd, it costs a bit more."
Then two checks the person cannot easily do alone:
- **Compared with the last one:** if the amount jumped (say more than 30%), say so, and offer to look at why (consumption, an estimate, a carried debt: see `UTILITIES_AR.md`; the estimator in `tools/energy/` compares a list of appliances with the bill).
- **Days left:** if it is overdue, say what that means for that service (electricity can be cut 14 days after the first due date; water only after 60 days: `UTILITIES_AR.md` s.6) and that an old barcode may not work after the due date.

## 4. Where to pay: the options and what each is good for

Ask first: "Do you want to pay from home, or go to a place?" Then offer what fits.

| way | good for | watch out |
|---|---|---|
| **Direct debit** (bank account or card) | nothing to do each month; never late. Best for someone who struggles with every payment | check the account has money on the date; the assistant still reads each bill when it comes. A debit can be stopped up to 24 h before the first due date and reversed within 30 days (BCRA) |
| **Home banking or bank app**, "Pago de servicios" (Red Link or Banelco/PagoMisCuentas) | from home; after the first payment the service stays listed and the next bills appear by themselves | needs the payment code once; screen-reader support varies by app (BCRA rules require text-to-voice in home banking) |
| **Wallet app that scans the barcode** (Mercado Pago, Cuenta DNI and others) | the camera reads the barcode: no typing; receipt at once; sometimes cashback promotions | needs balance; if one barcode fails, try the other code on the bill |
| **The company's own site or app** | pays with a card; often gives a fresh bill or duplicate when the barcode expired | only from the official site the person opens themselves |
| **In person**: Pago Facil, Rapipago, Cobro Express, Provincia NET, a bank branch | someone at the counter scans the bill; cash is fine; paper receipt in the hand. Usually accepts overdue bills, often with the client number if the bill is lost | travel, queues, opening hours, carrying cash. Ask for priority attention (required by law in the City of Buenos Aires; elsewhere by province or by the bank's rules) |

Guide only the chosen one, step by step, and end with: "Keep the receipt" (a photo of the paper receipt, or the screenshot of the confirmation).

## 5. Safety: scams around bills

- Pay only through a channel the person opens themselves: their bank app, a pay point, the company's official site. **Never pay from a link or QR that arrives in a message**, even with the company's logo.
- Banks and companies never ask for passwords or codes. Do not use an ATM or bank app while on a call with someone who says they are from the bank: hang up (BCRA).
- Before confirming, the payment screen must show **the same company and amount** as the bill. Read both aloud.
- Not every QR on paper is fake (a real cut notice may link to the company's verified WhatsApp), but paying is still done through the person's own channel.

## 6. Help that may lower the bill

A disability certificate (CUD) counts for the energy subsidy and lifts its car exclusion, and for the gas and water social tariffs (conditions on each official page: `UTILITIES_AR.md` s.4-5). Offer to check, never promise.

## Not verified

See the front-matter list.
