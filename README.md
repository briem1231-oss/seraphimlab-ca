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
- Cloudflare Pages project: (dashboard link will be added after first deploy)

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
