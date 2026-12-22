---
id: cost-ladder
title: "The cost ladder: spend as little as possible on AI"
audience: helper
country: ""
region: ""
language: en
topics: [cost, architecture, ai-spend]
sources: []
as_of: 2026-12-14
expires: 2027-06-12
status: draft
licence: CC-BY-4.0
verified_by: ""
not_verified: ["see the Not verified section of the page"]
---

# The cost ladder: spend as little as possible on AI

Principle (2026-10-19): the system exists to spend as little as possible. Free and local first; paid only when a person decides.

See also: `CANCEL_GUIDE.md` (how to cancel a paid subscription and check it took effect), `CASH_CRUNCH_PLAYBOOK.md` (several bills due at once, bills, seasonality, CV to money map),
`FUNDING_LINKS.md` (how donations link to git, and what to weigh).

## The ladder

1. **Scripts and data** answer what can be computed or looked up.
2. **Home model** answers the turn.
3. **Cloud, free tiers first**, only after a consent message that says why, which model and what travels.
4. **Paid**, only when a person decides.

Also: idle machines sleep, a probe never spends a paid call, and the person knows what is left of each free quota.

## Where the code lives

The router, the providers and their order, the model menu, the key checks, the idle sleep and wake, and the telemetry are in
[`bridgeai`](https://github.com/Wintch/bridgeai). This repository keeps no copy (removed on 2026-12-14; the last one is in the git history).
