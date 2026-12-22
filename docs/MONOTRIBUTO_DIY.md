---
id: monotributo-diy
title: "Monotributo without paying for routine accounting: what must be done, when (general)"
audience: person
country: AR
region: ""
language: en
topics: [monotributo, tax, arca]
sources:
  - {name: "BCRA public API, exchange statistics: USD quotes by date", url: "https://api.bcra.gob.ar/estadisticascambiarias/v1.0/Cotizaciones/USD", kind: official, read_on: 2026-12-02}
as_of: 2026-12-21
expires: 2027-04-18
status: draft
licence: CC-BY-4.0
verified_by: ""
not_verified: ["see the Not verified section of the page"]
---

# Monotributo without paying for routine accounting: what must be done, when (general)

Written 2026-10-20 from press and blogs found by search; **the official tax-agency pages and the regulations were not read**, and amounts, caps and dates change every semester. Not tax advice: use it to know what to ask and what to check on the official site.
Applies to the simplified tax regime for small independent workers in Argentina (monotributo), with the province of Buenos Aires unified scheme as the example.

## 1. What the regime asks of you (as reported)

| duty | how often | how | consequence if skipped |
|---|---|---|---|
| **Pay the unified monthly quota** (national tax, pension contribution, health-insurance contribution; in the province of Buenos Aires the provincial gross-income tax is reported as folded into the same payment) | **monthly, due around the 20th** | electronic payment voucher (VEP) or **direct debit** from the tax-agency site | interest on the debt; **after 10 consecutive unpaid periods the agency removes you from the regime** without notice, and you cannot return for two years (you pay under the general regime: VAT and income tax) |
| **Issue an electronic invoice of type C** for every sale or service | each sale | the agency's "Comprobantes en linea" service or its free invoicing app; first create a **point of sale** (4 or 5 digits) in the agency's registry | fines; you cannot prove income |
| **Recategorise** (check that your last 12 months of income fit your category) | **twice a year**, in January (deadline reported early February) and July or August; those registered less than six months before are exempt | the "Recategorizarme" service with tax id and fiscal key; if you have electronic invoicing and 12 full months the platform suggests a category | reported **fine of 50%** of the integrated tax and pension contribution for the real category, retroactive adjustments, loss of benefits. Sources disagree on whether it is mandatory for everyone or only for those who exceed their category: **verify** |
| **Keep within your category's income cap** (and the other parameters your category has) | always | track the sum of invoices of the last 12 months | exclusion from the regime if you exceed the highest cap |
| Periodic sworn declarations | the unified scheme is reported to **remove** the periodic provincial declaration; the national regime has none for the monotributista. **Exception: if you are registered in provincial gross-income tax under the Convenio Multilateral (typical when clients are in other provinces), a monthly return (form CM03, SIFERE Web) and an annual one (CM05) are due, and the provincial tax is not folded into the quota** | | read your registration certificate: it lists the provincial taxes and jurisdictions; check with the agency if you have other registered taxes or a municipal fee |

That is **one payment a month, an invoice per sale, and two checks a year**, all doable online with a fiscal key of level 3. An accountant is **not obligatory** in the regime; one source says it is recommended when you might have to move to the general regime.

## 1b. Issuing one type C invoice yourself in "Comprobantes en linea" (screen by screen)

Written 2026-12-02 from a real invoice issued by a person guided step by step, screens read as they appeared (service version 5.2.0). The person clicked; nobody else held the fiscal key. The rules behind each field (receiver's IVA condition, final-consumer identification, the date window) are in `docs/ARCA_RULES_MAP.md` section on invoicing.

1. **Enter**: the agency's site, "Ingresar con Clave Fiscal", then "Comprobantes en linea" under the services list (type it in the search box if it is not listed), then choose yourself as the person represented.
2. **"Generar Comprobantes"**: choose the point of sale and **Factura C**.
3. **Step 1 of 4, issue data**: invoice date (today; do not backdate), concept **Servicios** (for services the screen then asks for the **period invoiced**, from and to, and the **payment due date**), and the registered activity if a list appears. **Check the due date before going on**: on 2026-12-21 it read the invoice date itself (whether the screen prefills it is not verified); set the date agreed with the client. Leave **"Moneda Extranjera" unticked** for a peso invoice. "Referencia comercial" is optional.
4. **Step 2 of 4, receiver**: IVA condition first (for a private person, usually **Consumidor Final**), then document type and number; with a tax id the name fills in from the agency's registry. Then the address and the **sale condition** (cash, transfer, and so on).
   - **Repeat client: copy these fields from the client's previous invoice PDF**, then compare name and address field by field before going on.
   - **Email**: leave it empty if you will send the invoice yourself. A filled address is reported to receive the invoice from the agency on confirmation (not verified), which can arrive before your own e-mail with the explanation.
   - Less data: for a final consumer below the identification threshold the buyer's ID may be omitted (see the rules map); ask for it only if the amount or the buyer's need requires it.
5. **Step 3 of 4, lines**: description, quantity, unit (**unidades** for a service), unit price **without thousands separators**, discount 0. Leave "Otros tributos" empty on a type C. Check that subtotal and total show the amount you expect. A long description may be cut or wrapped on the PDF; the period invoiced already appears in the header, so the line can be short.
6. **Step 4 of 4, summary**: read every line (issuer point of sale, period, due date, receiver, sale condition, total). The issue data sits at the top of the screen, above the receiver: a selection copied from "Datos del Receptor" down leaves it out, so read it too. **Confirming is final**: a mistake is undone only with a credit note. Have someone check the summary if you are unsure.
7. **After confirming**: print to PDF. The PDF carries the number and the **CAE** (authorisation code) with a "CAE expiry" date, which is **not** the payment due date. Keep the PDF, log number, date, amount and CAE in your own records the same day (they feed the category check and, under the Convenio Multilateral, the monthly CM03 of the month of the invoice).

**Work priced in dollars, invoiced in pesos to a local client**: agree the rate with the client in writing ("official rate of the invoice day" is a common choice), take it from a public source, and write the dollar amount and the rate in the description or in the cover e-mail, so the peso figure can be checked. The central bank publishes its daily quotes through a public API with no key or personal data (`/estadisticascambiarias/v1.0/Cotizaciones/USD?fechadesde=...&fechahasta=...`). **Which official rate to use is not settled** (see section 3b and the rules map).

**A client asks to split one job into two invoices** (often to pay in two moments): fine, as long as each invoice is issued **on the day it is issued**, never backdated, and the two add up to the work done. Both can show the same period invoiced. A later invoice converts at the rate of its own day if the agreement is in dollars; say so in the e-mail. The **period invoiced** should cover only the work that invoice charges: do not stretch it to today while charging only the earlier part. Note which invoice is still pending and set a reminder (for example on the due date of the first one) to ask the client. The split does not change the category total; the month each invoice is issued decides which recategorisation window and which monthly provincial return it falls in.

**The cover e-mail**: when the client tracks work in a ticket board, list the tickets each invoice covers (with links) and the work done without a ticket, and state what is still open, so the invoice can be matched to the work without a call.

## 2. Amounts (examples only; verify the current table on the agency's site)

- Totals for the services column, reported for May-June 2026: category A about 42,387, B about 48,251, C about 56,502, D about 72,414 per month. The caps were raised by about 14% in February 2026 and amounts change again each semester; the sources disagree on the exact dates and figures.
- In the province of Buenos Aires the unified scheme adds the provincial part to the same payment (reported: from August 2026 the new provincial amounts are included in the voucher or the direct debit).
- Check which amount you really owe in the "Cuenta Corriente de Monotributistas y Autonomos" service.

## 3. The calendar to keep (copy into any calendar app)

- **Every month, by the 18th:** check that the payment is set (direct debit active, or generate and pay the voucher); keep the receipt.
- **Every sale:** issue the type C invoice the same day.
- **Early January and early July (check the exact dates each year):** add up the invoices of the last 12 months, compare with your category, and recategorise if needed. Do it before the deadline (reported early February and in August).
- **Every semester:** re-read the new table; the amounts change.
- **Every year, on your registration anniversary:** check you still qualify for your category and activity.

## 3b. Three things that are easy to get wrong

1. **Do not hand over your fiscal key: delegate.** The key is personal and not transferable. The official way for an accountant to act for you is the **"Administrador de Relaciones"** service: you enter with your own key, choose the services, enter the accountant's tax id and confirm; the accountant then **accepts the designation** from their own account. You can cancel it the same way. Someone who has your key can see and change everything, including the contact data tied to the account. If a key was shared, delegate first, then **change the key** and check the contact email and phone.
2. **Work paid in dollars: which invoice and which exchange rate.** Invoices to a **local** client are type C, in pesos. Services sold to a client **abroad** are reported as an export of services, invoiced with **type E** (on a separate export point of sale), in foreign currency or pesos, converted at the central-bank-of-the-nation buyer rate of the previous day (one source says the seller rate: verify). Sources disagree on whether export income counts against the category cap, and a currency-exchange rule on how much foreign income may be kept without selling it (a figure of 36,000 dollars a year was reported for monotributistas) must be checked in the central bank's current rule. **If your clients are abroad, ask an accountant once.** Clients in **other provinces of the same country** are still local clients (type C); the open question is the **provincial gross-income tax**: whether the province of the client can claim anything or apply withholdings when you work from another province (not verified; ask an accountant once, and check your invoices for withholding certificates).
3. **Your category depends on your real invoiced pesos of the last 12 months, not on your dollars.** Add up the pesos on every invoice issued (the agency's "Mis Comprobantes" service lists them and exports a spreadsheet) and compare with the current cap table. If your category is lower than that total, recategorise upward before the deadline; above the highest cap you are excluded. When income drops, you can recategorise **downward** at the next window, but the saving between neighbouring categories is small (a few thousand pesos a month in the figures above).

## 3c. Months without income

The quota is due even with no work, and removal after 10 unpaid periods is the main risk. **Leaving the regime voluntarily to save the quota is not clear-cut**: no source found explained the voluntary procedure, whether you must be up to date, or what happens to the health-insurance and pension contributions; one source says a person removed for debt may need to wait before re-registering (three calendar years, conflicting with other sources that say it is allowed after paying). You need the regime active to invoice any new job. Ask the agency or an accountant before leaving, and do not leave while any debt is open.

## 4. If you are leaving a paid accountant

1. **Before stopping, ask for a handover**: your current category and the income used in the last recategorisation; the list of taxes and activities registered in your name (the agency's registration certificate); the dates of the next windows; how to issue invoices and where the point of sale is; a one-hour walkthrough.
2. **Own your access**: you must hold your own fiscal key (level 3), and know which services you delegated to the accountant (the "administrator of relations" service shows them); you can revoke them.
3. **Pay for what you need, not for a monthly retainer**: ask whether they will do just the two yearly checks, or answer questions by the hour.
4. Do not leave an unpaid fee dispute that could make an accountant keep your access; agree the handover first.
5. Set **reminders** for the monthly payment and the two windows, and automate the payment (direct debit) so that forgetting costs nothing.

## 5. If you fall behind

Interest accrues daily on the debt; the system blocks procedures such as recategorisation while there are unpaid periods; a payment plan exists for monotributo debt (reported: available from the month the second unpaid quota falls due, once, via the current-account service or the plans service: **terms not verified**). Pay the oldest periods first and keep the monthly payment current.

## 6. Proof that you are up to date (a client, a datacenter or a building asks for it)

Written 2026-11-19 from a real request; **not read on the official pages**.

- A paid **payment slip is not proof**: the slip (credencial de pago) is the bill. Proof is the receipt of the payment itself (the wallet, bank or voucher receipt, saved as PDF the moment you pay) or the agency's current-account page showing the payment as credited.
- The registration certificate shows that you are registered, not that you are up to date.
- A payment can take up to two business days to show in the current account; the receipt is immediate. Download the receipt when you pay.
- Ask the requester **which month** (last paid or current) and whether a wallet receipt is enough. Some places also ask for an accident or work-risk insurance, which is a different document.
- Never edit or recreate a receipt: it is a fraud risk and a document you cannot defend.

## 6b. A payment made twice: reassign it to a later month (screen by screen)

Observed on 2026-12-17 by one person guided step by step, in the current-account service for monotributistas (CCMA); screen labels as seen, not a manual. A double payment of one month stays as a credit in the account, it is not lost. To use it against a later quota:
1. Open the current-account service and the **Cuenta Corriente** tab, with the period range that includes both months. Each paid line has a **Reafectar** link; a month paid twice shows two identical payment lines per concept (the quota has three concepts, each with its own tax code).
2. Reassign **one of the two payments per concept**, never both (the other still covers the original month). For each: open Reafectar on the second line, set the destination to the **later period**, and choose the **same tax, concept and subconcept** as the origin, with the full amount; add the row, check it in "Detalle de cambios" (remnant 0.00), then confirm. Confirming is the action; leaving the screen loses the entered rows.
3. **Pick the tax code from the list every time.** If the tax field is left on "..." the system compares against another tax's debt and cancels with an error (`ORA-20100: the amount to reassign cannot exceed the destination's debt`); nothing moves. The period field also resets to the origin month after each added row, so set it again.
4. The account updates at once (a debit and a credit line appear, both labelled "Reimput"), and the new balance of the later month is its quota minus the credit.
5. **The monotributo service (the one that offers the payment slip) did not follow at once**: it kept showing the full quota with an old "last update" date, while the current-account service already showed the reduced one. Do not pay the full slip; wait a day or two and check the amount again before generating the electronic payment slip.
6. A payment made a few days late leaves a small **interest debt** in the same account (visible as "Accesorios"), and it keeps growing by capitalised interest each time the debt is recalculated: settle it with the next payment.
Sources: first-hand observation only; the agency's own help for this screen was not read.

## 6c. After a reassignment, the payment screen still shows the full quota: validate before paying

Observed 2026-12-20 (three days after the reassignment of 6b): the monotributo payment service still offered the full quota while the current-account service showed the reduced one. Method written the same day from that case; **not read on the agency's pages**.
1. **The current account is the reference, the payment screen is a copy.** Open the current-account service, tab Cuenta Corriente, period of the quota. Add the balances of the three concepts: that sum is what is owed for the month (a credit balance of 0 means the whole credit was used). Interest from an earlier late payment sits apart, under "Accesorios".
2. **Read the "last update" date** on the payment screen. If it is older than the date of the reassignment, the amount is a stale copy.
3. **Do not pay a slip, QR or electronic payment slip whose amount differs from step 1**, including a paper or PDF slip that arrived before the reassignment. Paying the full quota does not lose money (the excess stays as credit for a later month) but ties up cash until then.
4. **Waiting is cheap.** A day or two late costs interest of a fraction of a percent: in the one case seen, about 0.18% of the quota for a payment two days late (calc, rate not verified). Compare that with the cash tied up by paying the full quota.
5. On the next business day recheck the amount. If it is still stale, keep a screenshot of both screens (account with the reduced balance, payment screen with the full one; hide the tax id) and write to the agency through the service's own query channel. Ask for the electronic payment slip to be issued for the account balance.
6. **Check the whole interest debt, not only the recent months.** The summary total of accessories can be larger than the sum of the rows shown, because the account lists only 12 periods by default. Set the period filter to the earliest period and read every row with a non-zero balance. In the case seen, a late payment a year earlier had left half of its interest unpaid, and it had been growing by capitalised interest since.
7. Interest rate seen in that case: about 0.18% for a payment two days late (calc from two cases, not an official rate): a day or two of delay on a reduced quota costs a few pesos.
8. Whether a payment slip can be generated for a specific debt from the current-account service, and whether the payment screen ever applies the credit by itself: **not verified**.

## 6d. Pay the exact balance from the current account (screen by screen)

Seen 2026-12-21 by a person guided step by step, from pasted screens; **not read on the agency's pages**. Use it when the payment service shows a stale amount (6c): five days after the reassignment it still did. Button names may change.

1. **Current-account service (CCMA)**, the debt recalculation block (screen label "Recalculo de deuda"): period from, period to (MM/YYYY) and calculation date (today). Start the period from at the oldest period with unpaid interest, not only the current month.
2. The result shows **"Ultima deuda calculada"**: "Total Saldo Deudor", "Total Saldo Acreedor", and separate totals for "Obligacion Mensual" and "Accesorios" (interest). The movement list under it shows 12 periods by default ("Mostrar ... periodos"), so an old interest can be in the total and not in the rows.
3. Two buttons: **"Imprimir"** (prints the query, pays nothing) and **"Volante de pago"** (continue with this one).
4. Two blocks, each with its own **"Seleccionar todos"**: "Monotributo - Obligaciones" (one line per tax code of the month: 020 tax, 021 pension, 024 health) and "Monotributo - Intereses" (one line per period, tax code and sub-concept: 051 late interest, 052 capitalised). Tick both and add the lines up against the total of step 2.
5. Two buttons: **"Generar VEP o QR"** (pays the ticked lines: use this) and "Pago de obligacion actual" (not tried; presumably the current quota, which may carry the stale amount).
6. **"Elegí la entidad de pago"**: shows "Importe Total a pagar" and the number of rows selected. Check the total, choose the payment method.
7. **"Enviaste el VEP a la entidad de pago"**: shows the VEP number, the amount and a **QR** to scan with a virtual wallet (the page links the list of enabled wallets). **Sending the VEP is not paying it**: scan and pay, then keep the receipt.
8. The same screens have tabs "Pagos", "Gestión de VEP", "Consulta de VEP" and "Cálculo de intereses" (not explored).
9. A few business days later, check in the current account that the balance reads 0.

## 7. Not verified

Current amounts and caps; whether recategorisation is mandatory for all or only for those who exceed; whether the provincial scheme is mandatory for every monotributista in the province; the other parameters of a category; the payment-plan terms; what the current-account page prints and under which menu; whether a municipal fee applies to a person who works from home. Section 1b (invoice screens, seen 2026-12-02): whether a filled receiver e-mail makes the agency send the invoice; which official rate (the bank seller rate, the central bank reference rate) the BCRA quotes endpoint returns and which one a peso invoice for dollar-priced work should use; whether the long description is stored whole when the PDF cuts it.
