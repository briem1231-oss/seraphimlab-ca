# seraphimlab.ca — design spec

**Date:** 2026-05-24
**Author:** Bert (with Claude)
**Status:** Draft for review

## Goal

A single-page, hand-coded static website for **Seraphim Labs** — the parent organization (17855095 Canada Ltd.) — that:

1. Establishes Seraphim Labs as a Flare-focused research lab.
2. Positions **Prometheus** as the flagship FTSO product.
3. Signals forward direction: trusted execution (TEE) on Flare, and AI / machine intelligence work.
4. Provides a contact / delegate CTA path.
5. Ships fast (target: same day) and is trivially editable by hand.

Approach **B** from brainstorming: real-feeling one-pager, ~6 sections, single HTML file. Modelled tonally on flare-base.io (dark / technical) and structurally on trueftso.com (hero + service cards + product spotlight + contact).

## Identity (locked 2026-05-24 PM)

| Field | Value |
|---|---|
| Brand displayed | Seraphim Labs (plural) |
| Domain (current) | `seraphimlab.ca` (singular — registered) |
| Domain (future) | `seraphimlabs.ca` (plural — to be purchased) |
| Email | `info@seraphimlab.ca` |
| X (Labs) | `@Seraphim_Labs` |
| X (Prometheus) | `@Prometheus3` |
| GitHub org | `@seraphim-labs` |
| Legal entity | 17855095 Canada Ltd. |

## Visual direction

**Dark / technical.** Reads as research lab, not corporate marketing.

| Token | Value |
|---|---|
| Background | `#0a0a0a` |
| Surface (cards) | `#141414` |
| Border | `#262626` |
| Text primary | `#f5f5f5` |
| Text secondary | `#a3a3a3` |
| Accent (gold) | `#c9a14a` (matches heraldic mark's gold) |
| Accent (hover) | `#e0b85d` |
| Link | Same as accent |
| Font (body) | System UI stack: `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif` |
| Font (display) | Same stack, just larger / heavier — no web font dependency (faster, no FOUT) |
| Max content width | 1100px |
| Section padding | 6rem vertical, 1.5rem horizontal on mobile |

## Content structure (single page, top → bottom)

### 1. Header (sticky)
- Left: small Seraphim mark (32px) + wordmark `SERAPHIM LABS`
- Right: anchor nav — `About · Prometheus · Research · Contact`
- Behavior: sticky, becomes slightly opaque on scroll

### 2. Hero
- Large heraldic mark (256px, gold on near-black)
- Headline: **Research lab building on Flare.**
- Subhead: Operators of Prometheus FTSO. Investigating trusted execution and on-chain machine intelligence.
- Two CTA buttons:
  - Primary (filled gold): `Delegate to Prometheus` → URL TBD (placeholder: `https://flaremetrics.io/ftso`)
  - Secondary (outlined): `Read research` → `#research` anchor (stub section for now)

### 3. What we do — three cards
Cards are equal-width on desktop, stacked on mobile. Gold heading + status tag + body.

| Card | Status tag | Body |
|---|---|---|
| **FTSO operations** | Live | Prometheus is a top-tier FTSO data provider on Flare mainnet, serving block-latency price feeds with a multi-agent decision engine. |
| **Trusted execution** | In development | Building TEE infrastructure to bring verifiable, confidential compute to Flare-native applications. |
| **AI & machine intelligence** | Research | Exploring how Flare's enshrined data layer can power on-chain ML systems, agentic workflows, and learned oracles. |

### 4. Prometheus (product spotlight)
- Prometheus mark (128px) on the left
- Title: **Prometheus** — multi-agent FTSO on Flare mainnet
- Body: A research-grade data provider operated by Seraphim Labs. Five autonomous agents (Atlas, Gauss, Sage, Milo, Zippy) coordinate price feeds, accuracy monitoring, and live calibration.
- Three small inline links: `Delegate` · `View on FlareMetrics` · `Status`
- (URLs are placeholders — see Open Items.)

### 5. About the lab
Two short paragraphs:

> Seraphim Labs is an independent research organization based in Canada (17855095 Canada Ltd.). Our mission is to advance the data and compute primitives of the Flare network through production-grade systems and original research.
>
> The name honors the six-winged seraphim — beings of perpetual vigilance — which we take as a posture toward the oracles we operate.

### 6. Research (stub anchor)
Brief placeholder block so the `Research` nav link lands somewhere meaningful. Single sentence: *Research notes and engineering writeups will live here as work matures. For now, see our GitHub.*

### 7. Contact / footer
- Left column:
  - `info@seraphimlab.ca` (mailto)
  - X: `@Seraphim_Labs` (link to x.com/Seraphim_Labs)
  - Prometheus on X: `@Prometheus3`
  - GitHub: `@seraphim-labs`
- Right column: small heraldic mark + © 2026 17855095 Canada Ltd.

## Asset plan

Source assets are already at `C:\Users\hbrie\Prometheus\Team Inbox\seraphim-logo-assets\`. Copy into project `assets/`:

| Dest file | Source | Use |
|---|---|---|
| `assets/seraphim-mark.png` | `logo-512.png` | Hero + header |
| `assets/prometheus-mark.png` | `0xCD1eADB3Ea02B3500e9d3425f3fB08AAb8F33378-128.png` | Prometheus card |
| `assets/favicon.ico` | `favicon.ico` | Browser tab |
| `assets/favicon-16.png` | `logo-16.png` | Browser tab (modern) |
| `assets/favicon-32.png` | `logo-32.png` | Browser tab (modern) |
| `assets/apple-touch-icon.png` | `logo-512.png`, resized to 180×180 | iOS home screen |
| `assets/og-image.png` | Generated — 1200×630, heraldic mark on dark with tagline | Social previews (Twitter, LinkedIn, etc.) |

## File layout

```
seraphimlab-ca/
├── index.html
├── styles.css
├── assets/
│   ├── seraphim-mark.png
│   ├── prometheus-mark.png
│   ├── og-image.png
│   ├── favicon.ico
│   ├── favicon-16.png
│   ├── favicon-32.png
│   └── apple-touch-icon.png
├── _headers
├── _redirects
├── robots.txt
├── sitemap.xml
├── SPEC.md
└── README.md
```

## Tech approach

- **Zero build step.** Plain HTML5 + CSS3. No bundler, no framework, no JS unless trivially needed for a smooth-scroll polyfill (and even that is native in modern browsers via CSS).
- **No external dependencies.** No web fonts, no analytics scripts at launch (can add Cloudflare Web Analytics later — privacy-respecting, no cookies).
- **Mobile-first CSS.** Responsive via simple flexbox / grid + 1 media query (`min-width: 768px`).
- **Accessibility:**
  - Semantic HTML (`<header>`, `<main>`, `<section>`, `<nav>`, `<footer>`)
  - `alt` text on all images
  - Color contrast: text on background passes WCAG AA (#f5f5f5 on #0a0a0a is ~19:1)
  - Focus styles preserved
  - `prefers-reduced-motion` respected (no decorative animations to disable, but headers won't animate if set)

## Security headers (`_headers`)

Applied to all routes. Cloudflare Pages reads this file at deploy time.

```
/*
  Content-Security-Policy: default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'self'; form-action 'self'
  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=(), payment=()
```

## Deploy plan

1. `git init` in `seraphimlab-ca/`, first commit.
2. Create public GitHub repo `seraphim-labs/seraphimlab-ca` (manual — Bert).
3. `git remote add` + `git push -u origin main`.
4. Cloudflare dashboard → Pages → Create project → connect to GitHub → select repo → **no build command**, output dir `/`.
5. Custom domain: `seraphimlab.ca` (apex) + `www.seraphimlab.ca`. Cloudflare auto-redirects www → apex.
6. TLS is automatic via Cloudflare.
7. Cloudflare Email Routing: set up `info@seraphimlab.ca` → `hbriem@hotmail.com` (separate from Pages, in dash → Email → Email Routing).
8. Smoke test: load apex, scroll, check anchors, run Lighthouse for perf/accessibility/SEO.

When `seraphimlabs.ca` (plural) is purchased later: add as custom domain on same Pages project, set as redirect to apex.

## Future work (out of scope today)

- Live Prometheus stats card (epoch rewards, accuracy rank) — would need a small JSON endpoint + JS to fetch
- Research / blog index — markdown pipeline, possibly migrate to Astro
- Multi-page expansion (`/prometheus/`, `/research/`, `/team/`) — when content justifies it
- Cloudflare Web Analytics enrolment

## Open items (resolve before / during implementation)

| # | Item | Decision needed from |
|---|---|---|
| 1 | "Delegate to Prometheus" URL — direct to FlareMetrics provider page? Flare Portal? A page Bert controls? | Bert |
| 2 | "View on FlareMetrics" URL — exact link | Bert |
| 3 | "Status" URL for Prometheus — does a public status page exist yet? If not, link to `@Prometheus3` X feed | Bert |
| 4 | OG image — auto-generate from mark + tagline, or hand-design? Auto for v1. | Bert (default: auto) |
| 5 | Should the page include any text mention of the Prometheus on-chain address `0xCD1eADB3Ea02B3500e9d3425f3fB08AAb8F33378`? Required for TowoLabs "Trustworthy 2" extended requirement per memory. | Bert (recommendation: yes, in Prometheus card) |

## Acceptance criteria

- Page renders correctly in Chrome, Firefox, Safari (current versions)
- Lighthouse scores: Performance ≥ 95, Accessibility ≥ 95, Best Practices ≥ 95, SEO ≥ 95
- All anchor links work, all external links open in new tab with `rel="noopener noreferrer"`
- No console errors, no broken images
- Page weight < 200 KB total (excluding favicon variants)
- Time-to-interactive < 1s on a fresh connection (Cloudflare edge)
- Mobile layout works at 375px width (iPhone SE) without horizontal scroll
- Cloudflare Pages deploy succeeds on `git push main`
- Custom domain `seraphimlab.ca` resolves and serves the page over HTTPS
- All security headers visible in response (`curl -I`)
