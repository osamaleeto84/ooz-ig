# Ooz IG

Question-bank app for Cambridge International and Pearson Edexcel learners (Stages / Years 1–9 first).
Designed by Eng. Osama Abu Elhassan.

- `server/` — the Vercel project: `api/` (one function, `POST /api {op}`), `data/` (question banks), `public/` (student web app; `public/admin/` the admin app).
- `content/` — question banks written in Python (`content/s5/maths.py` …). Run `content/build-all.sh` to rebuild `server/data/`.
- `tools/` — Android build from the WebView template (`build-android.py`), no Android SDK needed.

## Environment variables (Vercel → Settings → Environment Variables)
- `DATABASE_URL` — Neon connection string.
- `ADMIN_KEY` — a long secret (at least 12 characters) typed into the admin app.

## Tests
`cd server && npm install && npm test` (PGlite in memory). UI tests need Playwright.
