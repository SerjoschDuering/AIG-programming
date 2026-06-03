# SHIP-CHECKLIST

Laptop → live URL, the same way every time. Works for Render, Railway, Vercel, Cloudflare.

## 0 · Before you ship
- [ ] Runs locally: backend up, frontend up, save → refresh → still there.
- [ ] Tests pass: `cd backend && pytest`.
- [ ] No secrets in the code. `.env` is gitignored; `.env.example` lists names only.
- [ ] `CLAUDE.md` + `README.md` present and current.

## 1 · Repo
- [ ] Monorepo: `frontend/` + `backend/`, one entry point each.
- [ ] On GitHub. `main` = production, `staging` = preview.
- [ ] Protect `main`: PR required, CI must pass, no force-push.

## 2 · Database (prod)
- [ ] Create a Postgres (Neon = free, no card). Copy the connection string.
- [ ] It becomes the `DATABASE_URL` secret on your host.

## 3 · Backend
- [ ] Pick a host (Render or Railway). Root directory = the `backend` subfolder.
- [ ] Set env in the dashboard (not the code): `DATABASE_URL`, `ALLOWED_ORIGINS`, `INFRARED_API_KEY`.
- [ ] Deploy. Open `/health` → `{"status":"ok"}`.

## 4 · Frontend
- [ ] Deploy `frontend/` (Vercel). Root directory = `frontend`.
- [ ] Set `VITE_API_URL` = your backend URL (public, baked in at build).
- [ ] Add the frontend URL to the backend's `ALLOWED_ORIGINS` (CORS), redeploy backend.

## 5 · Prove it
- [ ] Open the live frontend. Save something. Refresh. Still there.
- [ ] Open a PR from a branch → CI goes green → merge to `main`.

## The secret rule
local `.env` → host dashboard (or GitHub Secrets → CI). The frontend gets only PUBLIC values. The key never leaves the backend.
