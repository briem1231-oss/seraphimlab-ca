# seraphimlab.ca Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build, deploy, and verify a single-page static marketing website for Seraphim Labs at `seraphimlab.ca`, hosted on Cloudflare Pages, per the spec at `./SPEC.md`.

**Architecture:** Plain HTML5 + CSS3, no build step, no JavaScript framework. One `index.html`, one `styles.css`, static assets. Git → GitHub → Cloudflare Pages auto-deploy. All security headers via Cloudflare Pages `_headers` file.

**Tech Stack:** HTML5, CSS3, git, GitHub, Cloudflare Pages, Cloudflare Email Routing. No npm, no bundler, no framework.

**Working directory:** `C:\Users\hbrie\Prometheus\seraphimlab-ca\` (WSL path: `/mnt/c/Users/hbrie/Prometheus/seraphimlab-ca/`)

**Verification model:** Static sites don't TDD via unit tests — they verify via concrete checks. Each task ends with a verification step: HTML validator pass, visual inspection in a browser, `curl` header check, or Lighthouse score. Commits gate on these checks.

---

## File Structure

| File | Responsibility |
|---|---|
| `index.html` | Single page, all content sections. Semantic HTML. |
| `styles.css` | All styling. CSS custom properties for tokens. Mobile-first. |
| `assets/seraphim-mark.png` | Heraldic mark (gold on dark). Hero + header. |
| `assets/prometheus-mark.png` | Prometheus FTSO mark. Product card. |
| `assets/og-image.png` | 1200×630 social preview. |
| `assets/favicon.ico` | Multi-res favicon. |
| `assets/favicon-16.png`, `favicon-32.png` | Modern favicon variants. |
| `assets/apple-touch-icon.png` | 180×180 iOS home screen. |
| `_headers` | Cloudflare Pages security headers. |
| `_redirects` | (Stub now; populated when plural domain is purchased.) |
| `robots.txt` | Allow all, sitemap pointer. |
| `sitemap.xml` | One URL (apex). |
| `README.md` | Build, deploy, edit notes. |
| `.gitignore` | OS junk (Thumbs.db, .DS_Store), nothing else. |
| `SPEC.md` | Design spec (already exists). |
| `PLAN.md` | This file. |

---

## Task 1: Initialize repo and copy assets

**Files:**
- Create: `seraphimlab-ca/.gitignore`
- Create: `seraphimlab-ca/README.md`
- Create: `seraphimlab-ca/assets/` (directory)
- Copy from `C:\Users\hbrie\Prometheus\Team Inbox\seraphim-logo-assets\` into `seraphimlab-ca/assets/`

- [ ] **Step 1.1: Initialize git in project directory**

Run:
```bash
cd /mnt/c/Users/hbrie/Prometheus/seraphimlab-ca
git init -b main
```

Expected: `Initialized empty Git repository in .../seraphimlab-ca/.git/`

- [ ] **Step 1.2: Create `.gitignore`**

Create `.gitignore`:
```
# OS junk
.DS_Store
Thumbs.db
desktop.ini

# Editor
.vscode/
.idea/
*.swp
*.swo

# Local dev servers
.cache/
```

- [ ] **Step 1.3: Create `assets/` and copy logo files**

Run:
```bash
mkdir -p /mnt/c/Users/hbrie/Prometheus/seraphimlab-ca/assets
SRC="/mnt/c/Users/hbrie/Prometheus/Team Inbox/seraphim-logo-assets"
DEST="/mnt/c/Users/hbrie/Prometheus/seraphimlab-ca/assets"
cp "$SRC/logo-512.png"  "$DEST/seraphim-mark.png"
cp "$SRC/0xCD1eADB3Ea02B3500e9d3425f3fB08AAb8F33378-128.png" "$DEST/prometheus-mark.png"
cp "$SRC/favicon.ico"   "$DEST/favicon.ico"
cp "$SRC/logo-16.png"   "$DEST/favicon-16.png"
cp "$SRC/logo-32.png"   "$DEST/favicon-32.png"
```

- [ ] **Step 1.4: Generate 180×180 apple-touch-icon**

If `convert` (ImageMagick) is available:
```bash
convert "$SRC/logo-512.png" -resize 180x180 "$DEST/apple-touch-icon.png"
```

If not available, install or use Python PIL:
```bash
python3 -c "from PIL import Image; Image.open('$SRC/logo-512.png').resize((180,180), Image.LANCZOS).save('$DEST/apple-touch-icon.png')"
```

Verify:
```bash
file $DEST/apple-touch-icon.png
```
Expected: `PNG image data, 180 x 180, ...`

- [ ] **Step 1.5: Defer OG image (handled in Task 5)**

OG image is generated separately — Task 5. Skip here.

- [ ] **Step 1.6: Write `README.md`**

```markdown
# seraphimlab.ca

Static marketing site for Seraphim Labs. Single page, hand-coded HTML + CSS, no build step.

## Edit & preview locally

Just open `index.html` in a browser, or serve with any static server:

```bash
python3 -m http.server 8080
# then open http://localhost:8080
```

## Deploy

Pushed to `main` → Cloudflare Pages auto-deploys.

- Production: https://seraphimlab.ca
- Cloudflare Pages project: (dashboard link TBD after first deploy)

## Files

- `index.html` — page content
- `styles.css` — all styling
- `assets/` — images, favicons
- `_headers` — Cloudflare Pages security headers
- `SPEC.md` — design spec
- `PLAN.md` — implementation plan

## Editing copy

All copy lives in `index.html`. CSS tokens (colors, spacing) live at the top of `styles.css` as custom properties.

## License

Source code: All rights reserved (or pick a license).
Logos and brand marks: © 2026 17855095 Canada Ltd., all rights reserved.
```

- [ ] **Step 1.7: Verify directory state**

Run:
```bash
ls -la /mnt/c/Users/hbrie/Prometheus/seraphimlab-ca/
ls -la /mnt/c/Users/hbrie/Prometheus/seraphimlab-ca/assets/
```

Expected: `.gitignore`, `README.md`, `SPEC.md`, `PLAN.md`, `assets/` present. `assets/` contains 6 files (seraphim-mark, prometheus-mark, favicon.ico, favicon-16, favicon-32, apple-touch-icon).

- [ ] **Step 1.8: Commit**

```bash
cd /mnt/c/Users/hbrie/Prometheus/seraphimlab-ca
git add .gitignore README.md SPEC.md PLAN.md assets/
git commit -m "chore: initialize repo, copy logo assets

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

## Task 2: Build HTML structure (semantic skeleton, no styles)

**Files:**
- Create: `seraphimlab-ca/index.html`

Goal: get the full document structure with all content, no styling. Verify it loads and validates as HTML5.

- [ ] **Step 2.1: Create `index.html`**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Seraphim Labs — Research lab building on Flare</title>
  <meta name="description" content="Seraphim Labs is a research lab building on the Flare network. Operators of Prometheus FTSO. Investigating trusted execution and on-chain machine intelligence.">

  <!-- Favicons -->
  <link rel="icon" type="image/x-icon" href="/assets/favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png">

  <!-- Open Graph -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://seraphimlab.ca/">
  <meta property="og:title" content="Seraphim Labs — Research lab building on Flare">
  <meta property="og:description" content="Operators of Prometheus FTSO. Investigating trusted execution and on-chain machine intelligence.">
  <meta property="og:image" content="https://seraphimlab.ca/assets/og-image.png">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@Seraphim_Labs">
  <meta name="twitter:title" content="Seraphim Labs — Research lab building on Flare">
  <meta name="twitter:description" content="Operators of Prometheus FTSO. Investigating trusted execution and on-chain machine intelligence.">
  <meta name="twitter:image" content="https://seraphimlab.ca/assets/og-image.png">

  <link rel="stylesheet" href="/styles.css">
</head>
<body>

<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="#top" aria-label="Seraphim Labs home">
      <img src="/assets/seraphim-mark.png" alt="" width="32" height="32">
      <span class="brand-name">SERAPHIM LABS</span>
    </a>
    <nav class="primary-nav" aria-label="Primary">
      <a href="#about">About</a>
      <a href="#prometheus">Prometheus</a>
      <a href="#research">Research</a>
      <a href="#contact">Contact</a>
    </nav>
  </div>
</header>

<main id="top">

  <section class="hero">
    <div class="container hero-inner">
      <img class="hero-mark" src="/assets/seraphim-mark.png" alt="Seraphim Labs heraldic mark" width="256" height="256">
      <h1 class="hero-title">Research lab building on Flare.</h1>
      <p class="hero-sub">Operators of Prometheus FTSO. Investigating trusted execution and on-chain machine intelligence.</p>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="https://flaremetrics.io/ftso" target="_blank" rel="noopener noreferrer">Delegate to Prometheus</a>
        <a class="btn btn-secondary" href="#research">Read research</a>
      </div>
    </div>
  </section>

  <section class="section" id="about" aria-labelledby="about-title">
    <div class="container">
      <h2 class="section-title" id="about-title">What we do</h2>
      <div class="cards">
        <article class="card">
          <h3 class="card-title">FTSO operations</h3>
          <span class="card-tag tag-live">Live</span>
          <p>Prometheus is a top-tier FTSO data provider on Flare mainnet, serving block-latency price feeds with a multi-agent decision engine.</p>
        </article>
        <article class="card">
          <h3 class="card-title">Trusted execution</h3>
          <span class="card-tag tag-dev">In development</span>
          <p>Building TEE infrastructure to bring verifiable, confidential compute to Flare-native applications.</p>
        </article>
        <article class="card">
          <h3 class="card-title">AI &amp; machine intelligence</h3>
          <span class="card-tag tag-research">Research</span>
          <p>Exploring how Flare's enshrined data layer can power on-chain ML systems, agentic workflows, and learned oracles.</p>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="prometheus" aria-labelledby="prometheus-title">
    <div class="container">
      <div class="product">
        <img class="product-mark" src="/assets/prometheus-mark.png" alt="Prometheus logo" width="128" height="128">
        <div class="product-body">
          <h2 class="section-title" id="prometheus-title">Prometheus</h2>
          <p class="product-tagline">Multi-agent FTSO on Flare mainnet</p>
          <p>A research-grade data provider operated by Seraphim Labs. Five autonomous agents (Atlas, Gauss, Sage, Milo, Zippy) coordinate price feeds, accuracy monitoring, and live calibration.</p>
          <p class="product-address">On-chain address: <code>0xCD1eADB3Ea02B3500e9d3425f3fB08AAb8F33378</code></p>
          <p class="product-links">
            <a href="https://flaremetrics.io/ftso" target="_blank" rel="noopener noreferrer">Delegate</a>
            <span aria-hidden="true">·</span>
            <a href="https://flaremetrics.io/ftso" target="_blank" rel="noopener noreferrer">View on FlareMetrics</a>
            <span aria-hidden="true">·</span>
            <a href="https://x.com/Prometheus3" target="_blank" rel="noopener noreferrer">Status</a>
          </p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="lab-title">
    <div class="container narrow">
      <h2 class="section-title" id="lab-title">About the lab</h2>
      <p>Seraphim Labs is an independent research organization based in Canada (17855095 Canada Ltd.). Our mission is to advance the data and compute primitives of the Flare network through production-grade systems and original research.</p>
      <p>The name honors the six-winged seraphim &mdash; beings of perpetual vigilance &mdash; which we take as a posture toward the oracles we operate.</p>
    </div>
  </section>

  <section class="section section-alt" id="research" aria-labelledby="research-title">
    <div class="container narrow">
      <h2 class="section-title" id="research-title">Research</h2>
      <p>Research notes and engineering writeups will live here as work matures. For now, see our GitHub: <a href="https://github.com/seraphim-labs" target="_blank" rel="noopener noreferrer">@seraphim-labs</a>.</p>
    </div>
  </section>

</main>

<footer class="site-footer" id="contact">
  <div class="container footer-inner">
    <div class="footer-contact">
      <h2 class="footer-title">Contact</h2>
      <p><a href="mailto:info@seraphimlab.ca">info@seraphimlab.ca</a></p>
      <p>Seraphim Labs on X: <a href="https://x.com/Seraphim_Labs" target="_blank" rel="noopener noreferrer">@Seraphim_Labs</a></p>
      <p>Prometheus on X: <a href="https://x.com/Prometheus3" target="_blank" rel="noopener noreferrer">@Prometheus3</a></p>
      <p>GitHub: <a href="https://github.com/seraphim-labs" target="_blank" rel="noopener noreferrer">@seraphim-labs</a></p>
    </div>
    <div class="footer-legal">
      <img src="/assets/seraphim-mark.png" alt="" width="48" height="48">
      <p>&copy; 2026 17855095 Canada Ltd.</p>
    </div>
  </div>
</footer>

</body>
</html>
```

- [ ] **Step 2.2: Validate HTML structure with a quick local server load**

Run from `seraphimlab-ca/`:
```bash
python3 -m http.server 8080 &
SERVER_PID=$!
sleep 1
curl -sS http://localhost:8080/ | head -5
kill $SERVER_PID
```

Expected: First curl line is `<!DOCTYPE html>`; no 5xx errors. (Images will 404 until they're in place — but we already copied them in Task 1, so they should resolve too.)

- [ ] **Step 2.3: Run HTML validator (online, manual check)**

Open https://validator.w3.org/nu/#textarea and paste the contents of `index.html`. Expected: no errors. Warnings about missing `<h1>` rank etc. are OK if the page semantics are right.

(Or use a local validator: `npx html-validate index.html` if you have Node available.)

- [ ] **Step 2.4: Visual check in a real browser**

Open `file:///mnt/c/Users/hbrie/Prometheus/seraphimlab-ca/index.html` in Chrome (or just use the python server). Expect:
- Unstyled page (no CSS yet)
- All text content present in correct order
- All 3 images load (the styles.css 404 in DevTools is expected — we haven't written it yet)
- Anchor links jump to correct sections

- [ ] **Step 2.5: Commit**

```bash
git add index.html
git commit -m "feat: build HTML skeleton with all content sections

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

## Task 3: Write CSS — tokens, reset, layout

**Files:**
- Create: `seraphimlab-ca/styles.css`

Goal: full styling, mobile-first, dark/technical aesthetic per spec.

- [ ] **Step 3.1: Write `styles.css`**

```css
/* ============================================================
   Seraphim Labs — styles.css
   Dark / technical aesthetic. Mobile-first.
   ============================================================ */

/* --- Design tokens --- */
:root {
  --bg:            #0a0a0a;
  --surface:       #141414;
  --surface-alt:   #0f0f0f;
  --border:        #262626;
  --text:          #f5f5f5;
  --text-muted:    #a3a3a3;
  --accent:        #c9a14a;
  --accent-hover:  #e0b85d;

  --maxw:          1100px;
  --maxw-narrow:   720px;

  --space-1:  0.25rem;
  --space-2:  0.5rem;
  --space-3:  0.75rem;
  --space-4:  1rem;
  --space-5:  1.5rem;
  --space-6:  2rem;
  --space-8:  3rem;
  --space-10: 4rem;
  --space-12: 6rem;

  --radius:    4px;
  --radius-lg: 8px;

  --font-body: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}

/* --- Reset --- */
*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: var(--font-body);
  font-size: 17px;
  line-height: 1.6;
  color: var(--text);
  background: var(--bg);
  -webkit-font-smoothing: antialiased;
}
img { max-width: 100%; height: auto; display: block; }
h1, h2, h3, p { margin: 0 0 var(--space-4); }
a {
  color: var(--accent);
  text-decoration: none;
  transition: color 120ms ease;
}
a:hover, a:focus { color: var(--accent-hover); }
a:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}
code {
  font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  font-size: 0.9em;
  background: var(--surface);
  padding: 0.1em 0.4em;
  border-radius: var(--radius);
  color: var(--text);
  word-break: break-all;
}

/* --- Layout primitives --- */
.container {
  width: 100%;
  max-width: var(--maxw);
  margin: 0 auto;
  padding: 0 var(--space-5);
}
.container.narrow { max-width: var(--maxw-narrow); }

/* --- Header --- */
.site-header {
  position: sticky;
  top: 0;
  z-index: 10;
  background: rgba(10, 10, 10, 0.85);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border);
}
.header-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: var(--space-3);
  padding-bottom: var(--space-3);
  gap: var(--space-5);
}
.brand {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  color: var(--text);
}
.brand-name {
  font-weight: 600;
  letter-spacing: 0.08em;
  font-size: 0.95rem;
}
.primary-nav {
  display: flex;
  gap: var(--space-5);
}
.primary-nav a {
  color: var(--text-muted);
  font-size: 0.95rem;
}
.primary-nav a:hover { color: var(--text); }

/* --- Hero --- */
.hero {
  padding: var(--space-12) 0 var(--space-10);
  text-align: center;
  border-bottom: 1px solid var(--border);
}
.hero-inner { display: flex; flex-direction: column; align-items: center; }
.hero-mark {
  width: 160px;
  height: 160px;
  margin-bottom: var(--space-6);
}
.hero-title {
  font-size: 2rem;
  font-weight: 600;
  letter-spacing: -0.01em;
  max-width: 18ch;
  margin-bottom: var(--space-4);
  line-height: 1.2;
}
.hero-sub {
  color: var(--text-muted);
  max-width: 52ch;
  font-size: 1.05rem;
  margin-bottom: var(--space-8);
}
.hero-ctas {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-4);
  justify-content: center;
}

/* --- Buttons --- */
.btn {
  display: inline-block;
  padding: 0.75rem 1.5rem;
  border-radius: var(--radius);
  font-weight: 500;
  font-size: 0.95rem;
  border: 1px solid transparent;
  transition: background 120ms ease, border-color 120ms ease, color 120ms ease;
}
.btn-primary {
  background: var(--accent);
  color: #0a0a0a;
}
.btn-primary:hover, .btn-primary:focus {
  background: var(--accent-hover);
  color: #0a0a0a;
}
.btn-secondary {
  border-color: var(--border);
  color: var(--text);
}
.btn-secondary:hover, .btn-secondary:focus {
  border-color: var(--accent);
  color: var(--accent);
}

/* --- Sections --- */
.section { padding: var(--space-12) 0; }
.section-alt { background: var(--surface-alt); border-block: 1px solid var(--border); }
.section-title {
  font-size: 1.5rem;
  font-weight: 600;
  color: var(--accent);
  margin-bottom: var(--space-6);
  letter-spacing: -0.005em;
}

/* --- Cards (What we do) --- */
.cards {
  display: grid;
  grid-template-columns: 1fr;
  gap: var(--space-5);
}
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  position: relative;
}
.card-title {
  font-size: 1.15rem;
  font-weight: 600;
  margin-bottom: var(--space-3);
  color: var(--text);
}
.card p {
  color: var(--text-muted);
  margin-bottom: 0;
}
.card-tag {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 500;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  padding: 0.2rem 0.55rem;
  border-radius: 999px;
  margin-bottom: var(--space-4);
  border: 1px solid var(--border);
}
.tag-live { color: var(--accent); border-color: var(--accent); }
.tag-dev { color: var(--text-muted); }
.tag-research { color: var(--text-muted); }

/* --- Product spotlight --- */
.product {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-6);
  text-align: center;
}
.product-mark { width: 96px; height: 96px; }
.product-tagline {
  color: var(--text-muted);
  font-size: 1.05rem;
  margin-top: calc(-1 * var(--space-3));
}
.product-address {
  font-size: 0.9rem;
  color: var(--text-muted);
}
.product-links {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-3);
  justify-content: center;
  margin-top: var(--space-2);
}
.product-links span { color: var(--border); }

/* --- Footer --- */
.site-footer {
  border-top: 1px solid var(--border);
  background: var(--surface-alt);
  padding: var(--space-10) 0 var(--space-8);
}
.footer-inner {
  display: flex;
  flex-direction: column;
  gap: var(--space-8);
}
.footer-title {
  font-size: 1.2rem;
  color: var(--accent);
  margin-bottom: var(--space-4);
}
.footer-contact p { margin-bottom: var(--space-2); color: var(--text-muted); }
.footer-contact a { color: var(--text); }
.footer-contact a:hover { color: var(--accent); }
.footer-legal {
  display: flex;
  align-items: center;
  gap: var(--space-4);
  color: var(--text-muted);
  font-size: 0.9rem;
}
.footer-legal p { margin: 0; }

/* --- Responsive: tablet & up --- */
@media (min-width: 768px) {
  .hero { padding: var(--space-12) 0; }
  .hero-mark { width: 200px; height: 200px; }
  .hero-title { font-size: 2.75rem; }
  .hero-sub { font-size: 1.15rem; }

  .section-title { font-size: 1.85rem; }

  .cards { grid-template-columns: repeat(3, 1fr); }

  .product {
    flex-direction: row;
    text-align: left;
    align-items: flex-start;
    gap: var(--space-8);
  }
  .product-mark { width: 128px; height: 128px; flex-shrink: 0; }
  .product-links { justify-content: flex-start; }

  .footer-inner {
    flex-direction: row;
    justify-content: space-between;
    align-items: flex-start;
  }
}

/* --- Reduced motion --- */
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { transition-duration: 0.01ms !important; }
}
```

- [ ] **Step 3.2: Visual check in a browser**

Reload `http://localhost:8080/` (start `python3 -m http.server 8080` from the project dir if not running). Expect:
- Dark background, gold accent on headings and links
- Sticky header with blur on scroll
- Hero centered with large mark, headline, subhead, two CTAs
- Three cards in a row on desktop, stacked on mobile (resize the window to test)
- Prometheus product card with mark on left
- Anchor scrolling works smoothly between sections
- Mobile (<768px) — single column cards, smaller hero mark

- [ ] **Step 3.3: Mobile responsiveness check**

In Chrome DevTools, toggle device toolbar (Ctrl+Shift+M), test these widths: 375px (iPhone SE), 768px (iPad), 1280px (desktop). Expect:
- No horizontal scroll at any width
- Nav links remain readable; if too tight, that's a follow-up note (likely OK because 4 short words)
- Hero stacks gracefully

- [ ] **Step 3.4: Run axe accessibility check (browser DevTools or extension)**

Open DevTools → Lighthouse tab → run "Accessibility" audit only. Expect score ≥ 95. Common issues to fix immediately:
- Contrast failures (shouldn't happen — we chose AA-passing colors)
- Missing alt text (already covered)

If anything fails, fix inline before committing.

- [ ] **Step 3.5: Commit**

```bash
git add styles.css
git commit -m "feat: add styling — dark/technical aesthetic, responsive layout

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

## Task 4: Add Cloudflare Pages config files (_headers, _redirects, robots, sitemap)

**Files:**
- Create: `seraphimlab-ca/_headers`
- Create: `seraphimlab-ca/_redirects`
- Create: `seraphimlab-ca/robots.txt`
- Create: `seraphimlab-ca/sitemap.xml`

- [ ] **Step 4.1: Create `_headers`**

```
/*
  Content-Security-Policy: default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'self'; form-action 'self'
  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=(), payment=()

/assets/*
  Cache-Control: public, max-age=31536000, immutable
```

Note: `style-src 'unsafe-inline'` is included because some browser extensions inject styles; if we get strict, we can remove it later — but with no inline styles in our own HTML, this only relaxes for extensions, not for attackers (still no script execution allowed).

- [ ] **Step 4.2: Create `_redirects` (stub)**

```
# Redirects file for Cloudflare Pages.
# Format: source destination status
# When seraphimlabs.ca (plural) is purchased and added as custom domain,
# add the apex+www redirects here. For now, nothing to redirect.
```

- [ ] **Step 4.3: Create `robots.txt`**

```
User-agent: *
Allow: /

Sitemap: https://seraphimlab.ca/sitemap.xml
```

- [ ] **Step 4.4: Create `sitemap.xml`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://seraphimlab.ca/</loc>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>
```

- [ ] **Step 4.5: Commit**

```bash
git add _headers _redirects robots.txt sitemap.xml
git commit -m "chore: add Cloudflare Pages config, robots, sitemap

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

## Task 5: Generate OG (social-preview) image

**Files:**
- Create: `seraphimlab-ca/assets/og-image.png` (1200×630)

Approach: Composite the master mark onto a 1200×630 dark canvas with the brand wordmark and tagline. Use Python + Pillow (no external font fetching — system font fallback) for reproducibility.

- [ ] **Step 5.1: Write a small generator script**

Create `seraphimlab-ca/scripts/generate-og.py`:

```python
#!/usr/bin/env python3
"""Generate the 1200x630 OG social-preview image."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK_SRC = ROOT / "assets" / "seraphim-mark.png"
OUT = ROOT / "assets" / "og-image.png"

W, H = 1200, 630
BG = (10, 10, 10)
TEXT = (245, 245, 245)
MUTED = (163, 163, 163)
ACCENT = (201, 161, 74)

img = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img)

# Heraldic mark, centered horizontally, upper portion
mark = Image.open(MARK_SRC).convert("RGBA").resize((220, 220), Image.LANCZOS)
img.paste(mark, ((W - mark.width) // 2, 100), mark)

# Try a few common system fonts; fall back to default if none present
def load_font(size):
    for path in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/mnt/c/Windows/Fonts/segoeuib.ttf",
        "/mnt/c/Windows/Fonts/arialbd.ttf",
    ]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()

wordmark_font = load_font(48)
tagline_font  = load_font(32)

# SERAPHIM LABS wordmark
wm = "SERAPHIM LABS"
wm_bbox = draw.textbbox((0, 0), wm, font=wordmark_font)
wm_w = wm_bbox[2] - wm_bbox[0]
draw.text(((W - wm_w) // 2, 360), wm, font=wordmark_font, fill=TEXT)

# Tagline
tag = "Research lab building on Flare"
tag_bbox = draw.textbbox((0, 0), tag, font=tagline_font)
tag_w = tag_bbox[2] - tag_bbox[0]
draw.text(((W - tag_w) // 2, 440), tag, font=tagline_font, fill=MUTED)

# Accent rule
draw.rectangle([(W // 2 - 60, 510), (W // 2 + 60, 514)], fill=ACCENT)

img.save(OUT, "PNG", optimize=True)
print(f"Wrote {OUT}  ({OUT.stat().st_size} bytes)")
```

- [ ] **Step 5.2: Run the generator**

```bash
cd /mnt/c/Users/hbrie/Prometheus/seraphimlab-ca
python3 scripts/generate-og.py
```

Expected: `Wrote .../assets/og-image.png  (NNNNN bytes)`. File should be 50-200 KB.

If `PIL` is missing: `pip install --user Pillow` then re-run.

- [ ] **Step 5.3: Visual check**

Open `assets/og-image.png` in an image viewer. Expect: dark background, centered heraldic mark, "SERAPHIM LABS" wordmark below, tagline beneath that, gold accent bar at bottom. Looks balanced.

If not satisfactory, iterate on the script (font sizes, vertical positions) and rerun.

- [ ] **Step 5.4: Validate the OG meta tags pick it up**

The meta tag is already in `index.html` from Task 2:
```
<meta property="og:image" content="https://seraphimlab.ca/assets/og-image.png">
```

This won't work on localhost until deployed (Twitter/Meta crawlers can't reach localhost). We'll re-verify after deploy in Task 8.

- [ ] **Step 5.5: Commit**

```bash
git add scripts/generate-og.py assets/og-image.png
git commit -m "feat: generate OG social-preview image

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
```

---

## Task 6: Local end-to-end verification before push

- [ ] **Step 6.1: Start local server**

```bash
cd /mnt/c/Users/hbrie/Prometheus/seraphimlab-ca
python3 -m http.server 8080
```

Leave running.

- [ ] **Step 6.2: Run Lighthouse in Chrome**

Open `http://localhost:8080/` in Chrome → DevTools → Lighthouse → check all four categories (Performance, Accessibility, Best Practices, SEO) → "Analyze page load" (desktop mode).

Acceptance: all four ≥ 95. If any miss, capture the report findings and fix before proceeding. Common issues:
- **Performance**: image sizes too large → confirm PNGs are <100KB each; if not, run `pngquant` or `optipng`
- **Accessibility**: missing labels → review and fix
- **Best Practices**: usually clean for a static site
- **SEO**: missing description (already there), invalid robots (already valid)

- [ ] **Step 6.3: Cross-browser visual check**

Open `http://localhost:8080/` in Firefox and Edge. Verify no layout regressions. Pay attention to:
- Sticky header blur (Firefox needs `-webkit-backdrop-filter` fallback — we have it)
- Grid layout (all modern browsers support it)
- `scroll-behavior: smooth` (all modern browsers)

- [ ] **Step 6.4: Click every link**

Test every anchor (`#about`, `#prometheus`, `#research`, `#contact`, `#top` via the brand) and every external link. External links should open in a new tab.

- [ ] **Step 6.5: Stop the server**

`Ctrl+C` in the terminal.

- [ ] **Step 6.6: Final git status check**

```bash
git status
```

Expected: clean tree, no uncommitted changes.

```bash
git log --oneline
```

Expected: ~5 commits (init/assets, html, css, cloudflare config, og image).

---

## Task 7: GitHub repo creation and push (manual + scripted)

This task is partly manual (browser actions) and partly scripted. **Bert must do steps 7.1 and 7.2 in a browser.**

- [ ] **Step 7.1: (Bert) Create GitHub repo**

In browser: https://github.com/organizations/seraphim-labs/repositories/new
- Repository name: `seraphimlab-ca`
- Description: `Seraphim Labs marketing site — seraphimlab.ca`
- Public
- **Do NOT initialize** with README, .gitignore, or license (we have our own)
- Click Create repository

- [ ] **Step 7.2: (Bert) Confirm SSH or HTTPS auth**

If using SSH: ensure `ssh -T git@github.com` returns "Hi Bert, you've successfully authenticated".
If using HTTPS: ensure `gh auth status` shows logged in, or be ready to enter a PAT on push.

- [ ] **Step 7.3: Add remote and push**

```bash
cd /mnt/c/Users/hbrie/Prometheus/seraphimlab-ca
git remote add origin git@github.com:seraphim-labs/seraphimlab-ca.git
# (or HTTPS: git@github.com → https://github.com/...)
git push -u origin main
```

Expected: push succeeds, `main` is tracking `origin/main`.

- [ ] **Step 7.4: Verify on GitHub**

Browser: https://github.com/seraphim-labs/seraphimlab-ca — confirm all files visible, latest commit shown.

---

## Task 8: Cloudflare Pages deploy + custom domain

Manual configuration in the Cloudflare dashboard. **Bert performs these steps.**

- [ ] **Step 8.1: (Bert) Create Pages project**

Cloudflare dashboard → Workers & Pages → Create application → Pages → Connect to Git.
- Authorize Cloudflare to access the `seraphim-labs` GitHub org if not already authorized
- Select repo `seraphim-labs/seraphimlab-ca`
- Project name: `seraphimlab-ca` (must be unique within the account)
- Production branch: `main`
- Framework preset: **None**
- Build command: *(leave empty)*
- Build output directory: *(leave empty / `/`)*
- Click Save and Deploy

Expected: first deploy completes in <30s. Cloudflare gives you a `https://seraphimlab-ca.pages.dev` URL.

- [ ] **Step 8.2: (Bert) Smoke-test the Pages URL**

Open `https://seraphimlab-ca.pages.dev/`. Expect the full site to render, all images load, anchors work.

- [ ] **Step 8.3: (Bert) Add custom domain — apex**

Pages project → Custom domains → Set up a custom domain → `seraphimlab.ca`.
- Cloudflare will tell you to add DNS records OR (if `seraphimlab.ca` is already in the same Cloudflare account) auto-configure them.
- For apex: a `CNAME` flattening record pointing to `seraphimlab-ca.pages.dev`. Cloudflare handles this transparently.
- TLS cert provisions in 1-5 minutes.

- [ ] **Step 8.4: (Bert) Add custom domain — www**

Same flow: Custom domains → Add → `www.seraphimlab.ca`. Cloudflare auto-redirects www → apex.

- [ ] **Step 8.5: Verify HTTPS resolution**

After 5 minutes:
```bash
curl -sSI https://seraphimlab.ca/ | head -20
curl -sSI https://www.seraphimlab.ca/ | head -5
```

Expected: HTTP/2 200 on apex, HTTP/2 301 (or 308) redirect to apex on www.

- [ ] **Step 8.6: Verify security headers in production**

```bash
curl -sSI https://seraphimlab.ca/ | grep -iE 'strict-transport|content-security|x-frame|x-content-type|referrer-policy|permissions-policy'
```

Expected: all six headers present with the values from `_headers`.

- [ ] **Step 8.7: Production Lighthouse pass**

In Chrome on `https://seraphimlab.ca/` → DevTools → Lighthouse → run all four categories on desktop. Acceptance: all ≥ 95. Production typically scores higher than localhost due to Cloudflare's HTTP/2 + caching.

- [ ] **Step 8.8: Validate OG image with Twitter Card validator**

Open https://cards-dev.twitter.com/validator (or use the rich-content debugger via `@SaveToHallmark` on X). Paste `https://seraphimlab.ca/`. Expect: large image card with the OG image, title, description.

Also check https://www.opengraph.xyz/?url=https://seraphimlab.ca for general OG validation.

---

## Task 9: Cloudflare Email Routing for info@seraphimlab.ca

Manual configuration. **Bert performs.**

- [ ] **Step 9.1: (Bert) Enable Email Routing**

Cloudflare dashboard → seraphimlab.ca zone → Email → Email Routing → Get started.
Cloudflare auto-adds the required MX and TXT records.

- [ ] **Step 9.2: (Bert) Add destination address**

Destination addresses → Add → `hbriem@hotmail.com`. Check your inbox for the verification email and click the link.

- [ ] **Step 9.3: (Bert) Create custom address**

Routing rules → Create address → Custom address: `info@seraphimlab.ca` → Action: Send to → `hbriem@hotmail.com`. Save.

- [ ] **Step 9.4: Verify with a test email**

From a different email account, send a message to `info@seraphimlab.ca`. Expect arrival in `hbriem@hotmail.com` within 1-2 minutes.

---

## Task 10: Resolve Open Items + final commit

After deploy works, resolve the URL placeholders in `index.html`.

- [ ] **Step 10.1: Get real URLs from Bert**

Confirm with Bert:
1. Delegate URL (replace `https://flaremetrics.io/ftso` in hero CTA and product card)
2. FlareMetrics provider URL (replace the second occurrence)
3. Status URL (currently points to `https://x.com/Prometheus3` — confirm or replace)

If Bert says "those are fine for now", skip to commit.

- [ ] **Step 10.2: Update `index.html`**

Find-replace placeholder URLs with confirmed ones. Use Edit tool:
```bash
# Example pattern; actual command depends on URLs decided
grep -n "flaremetrics.io" index.html
```

- [ ] **Step 10.3: Visual re-test**

Refresh `https://seraphimlab.ca/`, click every link, confirm they go where intended.

- [ ] **Step 10.4: Commit + push**

```bash
git add index.html
git commit -m "chore: replace placeholder URLs with real targets

Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"
git push
```

- [ ] **Step 10.5: Update PR #444**

Memory says PR #444 commit `7ad11a6` set the FTSO registry URL to `seraphimlabs.ca` (plural). Since we've registered `seraphimlab.ca` (singular) as primary, update PR #444's URL field. Bert may need to push a new commit to the PR branch or coordinate with the maintainer.

Out of scope for this plan if PR #444 hasn't been merged yet (Bert can update before merge). If unsure, ping me to spin a side task.

---

## Out of scope (deliberately not done today)

- Live Prometheus stats (epoch reward, accuracy rank) — needs a small API + JS
- Multi-page expansion (`/prometheus/`, `/research/`, `/team/`)
- Markdown blog pipeline
- Cloudflare Web Analytics enrolment (1-line snippet, can add post-launch)
- Newsletter signup
- i18n / fr-CA locale

---

## Acceptance summary (from SPEC)

- ✅ All sections from spec implemented (Tasks 2-3)
- ✅ Lighthouse ≥ 95 in all four categories (Task 6, Task 8)
- ✅ All anchor links work (Task 6.4)
- ✅ External links use `rel="noopener noreferrer"` and `target="_blank"` (verified in Task 2 HTML)
- ✅ No console errors, no broken images (Task 6, Task 8)
- ✅ Page weight check (Task 6 Lighthouse Performance panel)
- ✅ Mobile 375px no horizontal scroll (Task 3.3)
- ✅ Cloudflare Pages deploy on push (Task 8)
- ✅ `seraphimlab.ca` resolves over HTTPS (Task 8.5)
- ✅ Security headers visible via `curl -I` (Task 8.6)
