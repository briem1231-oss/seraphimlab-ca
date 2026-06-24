# seraphimlab.ca — design spec

**Original:** 2026-05-24 (Bert + Claude) · **Updated:** 2026-06-24
**Status:** ✅ Implemented & live — re-architected since the original draft (see [History](#history))

> **What this is now.** `seraphimlab.ca` is no longer the hand-coded single-page
> static site this repo originally shipped. The apex domain is now served by the
> **`prometheus-pulse` Cloudflare Worker** (Hono + hono/jsx SSR + D1), which hosts
> the marketing landing, a multi-tier **Learn** hub, the live **Pulse** FTSO
> analytics, and interactive charts — all under one origin. The static files in
> this repo (`index.html`, `styles.css`) are the archived **v1**; the live site is
> the Worker. This spec describes the current system.

---

## Goal

A single, cohesive web presence for **Seraphim Lab** (the research lab; 17855095 Canada Ltd.) and its flagship FTSO product **Prometheus FTSO**, that:

1. Establishes Seraphim Lab as a Flare-focused research lab and the operator of Prometheus FTSO.
2. Teaches visitors how Flare and the FTSO actually work — layered from "what is an oracle?" to the exact weighted-quartile reward math — via a **Learn** hub.
3. Shows our work in the open: live, network-wide FTSO analytics (Pulse) with interactive per-feed consensus charts.
4. Positions us as forward-looking on **TEEs / Flare Confidential Computing (FCC)** — both explainer content and a readiness track.
5. Feels like one smooth site (shared design system + page transitions) and is responsive on mobile.

## Identity

| Field | Value |
|---|---|
| Lab (operator / parent) | **Seraphim Lab** (displayed singular) |
| Product (FTSO entity) | **Prometheus FTSO** |
| Domain | `seraphimlab.ca` (apex) + `pulse.seraphimlab.ca` (analytics subdomain) |
| Email | `info@seraphimlab.ca` |
| X (Lab) | `@seraphim_Lab` |
| X (Prometheus) | `@PrometheusFTSO` |
| Prometheus on-chain identity | `0x0e6A50e6Fe42ba2299409Fa77F5279E0ABc07489` |
| Prometheus delegation address | `0xCD1eADB3Ea02B3500e9d3425f3fB08AAb8F33378` |
| Legal entity | 17855095 Canada Ltd. |

Brand name standard: the FTSO product is **"Prometheus FTSO"** (not bare "Prometheus"); the operator/parent is **Seraphim Lab**.

## Architecture (current)

One origin, one Worker, progressive enhancement:

- **Runtime:** Cloudflare Workers (`prometheus-pulse`), Hono 4.12 + `hono/jsx` server-side rendering, D1 (`pulse_history`) for per-epoch snapshots, `*/15` cron. No bundler/build step (TypeScript served via wrangler; third-party libs vendored as static assets).
- **Custom domains on the one Worker:** `seraphimlab.ca` (apex → marketing landing at `/`) and `pulse.seraphimlab.ca` (→ dashboard at `/`, for backward-compatible bookmarks). Host-aware root routing branches on the `Host` header.
- **Progressive enhancement everywhere:** server-rendered HTML is the baseline (SEO + no-JS); client JS only enhances (charts, transitions, wallet). Nothing core breaks with JS off.

## Visual & motion

Dark / technical; reads as a research lab. Shared design tokens (one stylesheet, native `@layer`):

| Token | Value |
|---|---|
| Background | `#0a0a0a` |
| Surface (raised) | `#111` / `#161616` |
| Border | `#262626` (strong `#333`) |
| Text | `#f5f5f5` / `#c7c7c7` / `#a3a3a3` |
| Accent (gold) | `#c9a14a`; hover `#e0b85d` |
| Status | ok `#4CC38A` · warn `#E0A93D` · bad `#E5685C` |
| Font | System UI stack (no web font) |
| Motion | `--motion-fast .15s`, `--motion-base .32s`, ease `cubic-bezier(.22,.61,.36,1)` |

**Motion:** site-wide **MPA View Transitions** (`@view-transition: navigation`), a persistent header group, and on-load reveals — all gated by `prefers-reduced-motion`. The brand flame persists across navigations.

**Brand mark:** the gold **flame in a layered square frame** (`prometheus-flame.svg`) is the primary mark (nav, favicon, hero) and is rasterized to a 256×256 PNG for raster needs (provider logo, TowoLabs listing).

## Site map (routes)

```
/                     Marketing landing (hero, live KPI strip, tier cards)
/learn                Education hub — 4 tiers, 15 lessons
  Tier 1 Basics:      what-is-flare · what-is-an-oracle · how-a-feed-forms · delegation-101
  Tier 2 Rewards:     reward-methodology (IQR/PCT visualizer) · eligibility-fip10 · burn-fip16 · reward-simulator
  Tier 3 Building:    consume-feeds · data-connector-fdc · fassets · smart-accounts
  Tier 4 Confidential: tee-explained (attestation animation) · flare-confidential-computing · our-fcc-readiness
/pulse                Live FTSO analytics dashboard (was "/")
/providers            Network leaderboard (accuracy, reward rates, eligibility)
/providers/:identity  Provider profile
/feeds                All FTSOv2 feeds
/feeds/:slug          Feed detail — interactive uPlot chart (see below)
/delegate             Wallet connect + delegate-to-Prometheus widget (EIP-1193)
/calculator           Delegation-vs-staking APR simulator
/api/feed-series      JSON for the interactive chart (range-windowed, downsampled)
/api/snapshot         Cron/epoch snapshot
/sitemap.xml /robots.txt /healthz
```

Education content is sourced from audit-grade Flare domain knowledge and is layered for progressive disclosure (crypto-curious → delegators/investors → builders → forward-looking). Lesson bodies are JSX components (no MDX/CMS); content is version-controlled and embeds live charts inline.

## Interactive feed charts (CMC/CoinGecko-style)

The `/feeds/:slug` chart is a **uPlot** (vendored, ~50 KB canvas) progressive enhancement over the SSR SVG fallback:

- Native band fills for the **IQR** (q1/q3) and **secondary** bands; median line; our-submission points.
- **Crosshair + follow tooltip** (time, median, IQR width ppm, our deviation ppm).
- **Time-range selector** (1h / 6h / 24h / 7d / 14d), **drag-to-zoom**, double-click reset, shift-drag/wheel pan.
- **% deviation ↔ price** toggle.
- Data via `GET /api/feed-series?feed=&range=` — windowed from ~14 days of available rounds and **downsampled to ≤1,500 points**; our-submission overlay where available (~200 rounds).
- If the lib/data fails, the SSR SVG stays — never a blank chart.

## Mobile

- Wide data tables scroll within their own box (not the page) on ≤760px.
- Header nav wraps instead of overflowing.
- Charts and the canvas size to the viewport; no horizontal page overflow.

## Tech approach

- **No bundler / build step.** TypeScript + `hono/jsx` SSR via wrangler; client libs (uPlot) vendored into `/public`.
- **Minimal client JS,** progressive-enhancement only: chart (`feedchart.js` + uPlot), band-view toggles (`band.js`), wallet (`delegate.js`), sortable tables (`table.js`).
- **Tests:** vitest (mappers, compute, series/downsample, page render) + a `smoke.sh` that boots `wrangler dev` and asserts every route renders.
- **Accessibility:** semantic HTML, `alt` text, WCAG-AA contrast, focus styles, `prefers-reduced-motion` honored.

## Security headers

Equivalent headers to the original (CSP, HSTS, X-Frame-Options DENY, X-Content-Type-Options, Referrer-Policy, Permissions-Policy) are applied at the Worker. The static repo's `_headers` covers the archived Pages deploy.

## Deploy

- **Live:** `wrangler deploy` ships the `prometheus-pulse` Worker; both `seraphimlab.ca` and `pulse.seraphimlab.ca` are custom-domain routes on it. TLS automatic. Rollback via `wrangler rollback`.
- **Apex cutover (done):** the apex was migrated from the original Cloudflare **Pages** project to the Worker custom domain; the Pages project is retained only as rollback.
- **Verification:** `npm test` (vitest), `npm run smoke`, Lighthouse, and headless-Chromium checks for the interactive chart + mobile layout.

## Ecosystem listing

Provider **name + logo** shown on the Flare Systems Explorer, Pulse, and the Flare portal/Bifrost wallet are sourced from the **TowoLabs `ftso-signal-providers`** curated list — PR **#444** (name "Prometheus FTSO", current flame logo), open and mergeable. Pulse renders the correct name/logo now via its bundled copy; the rest updates on merge.

## History

The original 2026-05-24 spec (Approach B) called for a **hand-coded single-page static site** on Cloudflare Pages — ~6 anchored sections (hero, "what we do" cards, Prometheus spotlight, about, research stub, contact). That shipped as `index.html` + `styles.css` in this repo. It was then **superseded** by the unified Worker app above, which absorbed the landing as `/` and added the Learn hub, live analytics, interactive charts, and confidential-computing content. The original static files remain here as the archived v1.

## Open items (from the original spec) — resolved

| # | Item | Resolution |
|---|---|---|
| 1 | "Delegate" URL | `/delegate` on the Worker (in-app wallet flow) |
| 2 | "View on FlareMetrics" | linked from provider pages / footer |
| 3 | Prometheus "Status" | covered by live Pulse analytics |
| 4 | OG image | retained from v1 (`assets/og-image.png`) |
| 5 | Show on-chain address | Yes — delegation address shown in footer |

## Acceptance / verification

- Renders in current Chrome/Firefox/Safari; SSR HTML crawlable; no console errors.
- All routes render (smoke suite green); `npm test` green.
- Mobile (≤390px): no horizontal page overflow; tables scroll in-box; nav wraps.
- Interactive chart: crosshair, range selector, zoom/pan, %/price toggle all functional; SSR SVG fallback intact with JS off.
- `seraphimlab.ca` + `pulse.seraphimlab.ca` resolve over HTTPS; security headers present.
