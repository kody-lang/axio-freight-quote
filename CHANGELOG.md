# AXIO Freight Calculator — Changelog

Live: https://axio-freight-quote.netlify.app
Quote Log Sheet: https://docs.google.com/spreadsheets/d/1TSOmdPxJaK6-GZ4uqLJcht0fiJIN0xZqo3lJMfVu4Ts/edit

---

## NOT LIVE YET — Policy panel matches Kody's rules of 2026-12-30

Service worker cache **v27 → v28**. No rate changes. J&J fuel stays 20% (the 25% on the December 2 rate sheet isn't rolled out yet, per Kody).

- **J&J:** payment due when the delivery is finished (was: before unloading). Storage $40 after 60 days (was: no charge). 1-2 hour window (was: 3-4). Added: 35% cancellation fee, half-price redelivery, full charge when a delivery is refused or won't fit.
- **Both:** check, cash, money order, Zelle, Venmo, Cash App and credit card (approved ahead of time). Townsend's panel also shows the refused or won't-fit rule.

## 2026-12-30 (later) — Furniture counts, Clear keeps the location, darker small text

Service worker cache **v26 → v27**. No rate changes.

- **Counts:** tapping a furniture item again adds another (2 × 75lb); the minus takes one off. Before, a second tap removed the item, so two chairs quoted too low.
- **Clear** beside Total Weight (and by the furniture list) clears only the weight. It used to erase the delivery location too, while the ZIP box still said "Applied". **Clear All** still clears everything.
- **Darker small text:** furniture weights, the lines under the step headings, the furniture Clear link and "Live Rates".
- On hold, not in this version: branch `feat/combine-orders` (lower total for separate orders to one address). It also says v27, so give it a new number if it is ever used.

## 2026-12-30 — Old price no longer stays on screen, furniture weights add up, SC counties named

Service worker cache **v25 → v26**. No rate changes.

- **Old price cleared:** typing or looking up a new address or ZIP removes the previous location and price right away, so Copy Quote can't copy a price for the wrong place. The weight stays. A good ZIP still applies on its own; an address still needs "Apply to Calculator".
- **Furniture weights:** picked items now add to the typed weight (600 + Chair = 675) and come off again when unpicked. Unpicking the only item empties the box. Typing a new weight unpicks the furniture.
- **Townsend SC Zone** lists Cherokee, Lancaster and York by name instead of "All SC counties" (J&J covers the rest). The NC one now reads "Cherokee, NC".
- Copy Quote leaves out the ZIP when a different zone was picked by hand afterwards.

## 2026-12-29 (later) — Navy background for good, "Built by" strip removed

Service worker cache **v24 → v25**.

- **Navy is now the everyday background** (Kody: matches the logos). New Year's only adds stars, fireworks, banner and confetti on top; when it ends Friday Jan 1 at midnight the plain navy stays.
- **No snow or icicles** after New Year's (replaces "return through Jan 6" below). They are set to come back on their own **Dec 1 2027 – Jan 6**, every year.
- Removed the "Built by Kody Townsend · J&J Delivery, for you" strip under the header.

---

## 2026-12-29 — New Year's look (Dec 29 – Jan 1)

Service worker cache **v23 → v24**.

- Midnight-sky background with fireworks behind the cards, gold **"Happy New Year! 2027"** banner, light confetti over the page (taps pass through).
- Snow and icicles are hidden while it runs (Kody: no icicles on the cards).
- **One time only:** Dec 29 2026 00:00 → end of Fri Jan 1 2027 (device time). Dates are in `window._NY` right after `<body>`. Ends by itself, even on a page left open; snow + icicles then return through Jan 6.
- Reduce Motion: still fireworks, no confetti.
- Fixed: on phones the cards ran into the right edge of the screen; margins are now even (permanent).

---

## 2026-12-19 — Quote by ZIP, website ZIP check, holiday snow & icicles

Service worker cache **v20 → v23**.

**Quote by ZIP (v21–v22)**
- New **"or quote by ZIP"** box under the address box. Runs as soon as 5 digits are typed (or Go / Enter).
- Data: `zip-county.json` (US Census 2020 ZIP→county; county slivers under 5% of a ZIP dropped; all counties in NC/SC/GA/TN/FL/VA, so zone edits need no rebuild). Rebuild scripts in `tools/zip/`.
- ZIP in one zone → applies carrier/zone/county automatically. ZIP spanning zones (118 of 4,160) → "Which county is the delivery in?" with **county names only** (Kody: no carrier/price on the buttons).
- Outside the area → clear message; partly-outside ZIPs get a note. Copy Quote shows "ZIP: 27526 (Wake County)" when no address was used; Clear All clears it.
- `?zip=12345` in the link pre-fills and runs the ZIP box (used by the website).
- Fixed: address-box pin icon had drifted out of the box.

**Website (jjvanlines.com/service-area)**
- "Check your ZIP" box (no prices) → yes/no + "Get a delivery quote →" link to the calculator with the ZIP filled in.
- ⚠️ Its ZIP list is a copy (`wp-content/uploads/jj/jj-zips.js`) — rebuild with `~/jjvanlines-golive/zip-check-2026-12-19/build-site-zips.js` if zones change.

**Holiday decor (v23)**
- Light falling snow (snowflake shapes + small flakes) and realistic translucent icicles with drips hanging off every card.
- Automatic: on **Dec 1 – Jan 6** only, every year. Taps pass through. Snow/drips skipped for Reduce Motion.

---

## 2026-06-27 — Counties added: Surry, Stokes, Scotland → J&J NC Zone 1

Service worker cache **v13 → v15** (v14 = counties; v15 = zone relabel below).

Added three previously-unserviced NC counties to **J&J Van Lines, North Carolina Zone 1** (min $170; $0.70/lb 251–1000, $0.68 1001–1999, $0.66 2000+; 20% fuel):
- **Scotland** — on J&J's rate sheet; neighbors Hoke/Robeson/Cumberland are all J&J NC Zone 1.
- **Surry** and **Stokes** — geographically Townsend's area but absent from Townsend's rate sheet; per Kody, quoted at **J&J NC Zone 1** rates (J&J covers them).

Before, any of these addresses returned "Not serviced in this area." Now the address lookup routes them to J&J NC Zone 1. Verified end-to-end via Mapbox (Mount Airy→Surry, King→Stokes, Laurinburg→Scotland all resolve to J&J NC Zone 1). Commit `dfda459`.

**Zone relabel (v15):** since Zone 1 now spans NW (Surry/Stokes) and Sandhills (Scotland) — not just the east — renamed it **"NC Zone 1 — Inland"** (subtitle "Inland NC", was "NC Zone 1 — Eastern" / "Inner Eastern NC"). Also fixed both NC zone names to use a real em-dash (they had a stray control character). J&J NC Zone 2 stays "NC Zone 2 — Coastal." Display-only — no rate or routing change. (Other states' zone labels still use the old control-char dash — left as-is; offer a global cleanup if wanted.)

---

## 2026-06-27

Service worker cache **v12 → v13** (forces installed home-screen apps to update — close & reopen the app once on Wi-Fi).

### Overweight threshold 300 → 375 lbs (per piece, both carriers)
The overweight-surcharge note now reads **"$1.00/lb over 375 lbs per piece"** (was 300), for **both Townsend and J&J** — matching the carriers' updated rate sheets.
- Updated the yellow on-result warning banner ("Pieces over **375** lbs may incur $1.00/lb overweight surcharge per piece") and **both** carriers' Policies panels. The banner's appearance threshold also moved to 375 (it shows when order weight passes 375).
- **No calculation change:** the surcharge stays informational only, exactly as before — the calculator does **not** add it to the quote and does **not** try to decipher single-piece vs. total-order weight (per request, since a piece over 375 lbs can't be represented in the app today — the picker tops out at 325 lbs and the weight box is an order total). Quote totals are unchanged.

---

## 2026-06-13

Service worker cache **v8 → v12** (forces installed home-screen apps to update — close & reopen the app once on Wi-Fi).

### Greenville NC vs SC — fixed (sw v9)
Address suggestions used to show two **identical** "Greenville" lines (state only in tiny grey subtext), so the same place could resolve to NC for one user and SC for another → wrong carrier/rate. Now every suggestion shows its state in the main line ("…Greenville, **NC**" vs "…, **SC**" vs "…, **OH**").
Root cause: the app matches a carrier by **county**, so any city name shared across states (NC/SC/GA/…) is inherently ambiguous; showing the state is the guardrail.

### Quote logging → Google Sheet (sw v10)
Each settled quote is logged to the Google Sheet **"AXIO Freight — Quote Log"**: **timestamp, carrier, quote total** (no PII).
- `calc()` → `logQuote(c, q.total)` → debounced 2.5s + de-duped → `navigator.sendBeacon` → Google **Apps Script** web app (container-bound to the Sheet, "Anyone" access, `doPost` appends a row).
- To-do: delete the 4 test rows; optionally set Apps Script timezone to America/New_York (currently Pacific, ~3h behind ET).

### "2× weight" warning (sw v11; top banner removed v12)
Red inline callout above the weight input: *"Patio / Outdoor / Metal / Resin furniture = 2× actual weight"* (per Townsend rate sheet). A top red banner was added then removed per preference; only the inline note remains.

### Still open
- **Surry / Stokes / Scotland** — the only 3 NC counties missing from the app (and from Townsend's rate sheet). Surfaced via 194 Caprice Trail, State Road NC 28676 (Surry County) → "not serviced." Awaiting Townsend's confirmation of carrier + zone for each, then add to the `CO` object.
- **Cloudflare Web Analytics** — offered (free), deferred.
