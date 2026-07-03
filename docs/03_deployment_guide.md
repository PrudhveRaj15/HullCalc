# HullCalc — Deployment Guide (Part 3 of 3)

**What you'll have at the end**:
- Backend running publicly at `https://hullcalc-api.onrender.com` (free)
- Frontend running publicly at `https://hullcalc.vercel.app` (free)
- Automated CI on every push that runs 46 tests + production build
- A clickable link on your CV that opens a working app

**Time**: 30–45 min.

**Prerequisites**:
- GitHub account (from `../../00_Setup_YourDevMachine.md`)
- Code pushed to a public GitHub repo (see Section A)
- Render account: <https://render.com> (sign in with GitHub — free)
- Vercel account: <https://vercel.com> (sign in with GitHub — free)

---

## Section A — Push the project to GitHub

From `C:\Users\pkura\Projects\HullCalc\`:

```powershell
cd C:\Users\pkura\Projects\HullCalc
git init
git add .
git commit -m "HullCalc: full-stack naval-arch calculator with tests + CI + Docker"
```

Create an **empty** GitHub repo at <https://github.com/new>:
- Name: `hullcalc`
- Visibility: **Public** (required for free Render + Vercel)
- Do NOT tick "Add a README" — we have our own

Then link and push:
```powershell
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/hullcalc.git
git push -u origin main
```

Refresh the GitHub page → all files should appear.

---

## Section B — Verify CI runs

1. On GitHub, click the **Actions** tab.
2. You'll see a workflow named "CI" running (yellow dot → green tick when done).
3. Wait ~2 min. Both jobs (Backend, Frontend) must go green.

If CI fails, open the failing job → read the last few log lines. The most common cause is a missing `package-lock.json` — run `npm install` locally in `frontend/`, then commit and push the generated `package-lock.json`.

---

## Section C — Deploy the backend to Render

**Option 1: One-click via Blueprint (recommended)**

1. Log in to <https://dashboard.render.com>.
2. Top-right: **New +** → **Blueprint**.
3. Connect your GitHub account if prompted.
4. Select the `hullcalc` repo.
5. Render reads `render.yaml` and shows a preview of the service. Click **Apply**.
6. Wait 3–5 min for the first build. Once it says **Live**, copy the URL (e.g. `https://hullcalc-api.onrender.com`).
7. Test:
   ```powershell
   curl https://hullcalc-api.onrender.com/health
   ```
   Should return `{"status":"ok"}`.

**Option 2: Manual (if Blueprint isn't visible)**

1. New + → **Web Service**.
2. Select the `hullcalc` repo.
3. Fill in:
   - **Name**: `hullcalc-api`
   - **Region**: Singapore (or nearest to India)
   - **Branch**: `main`
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Instance Type**: Free
4. Advanced → add environment variable `PYTHON_VERSION` = `3.11.9`.
5. Click **Create Web Service**.

**Free-tier caveat**: after 15 min of no traffic the service sleeps. First request after a nap takes ~30 s to wake it up. Fine for a demo; for a paid demo you'd upgrade or ping `/health` every 10 min from a cron.

---

## Section D — Deploy the frontend to Vercel

1. Log in to <https://vercel.com/new>.
2. Click **Import** next to the `hullcalc` repo.
3. Configure:
   - **Framework Preset**: Vite (auto-detected)
   - **Root Directory**: `frontend`  ← **crucial — click Edit to change it**
   - Leave build / output commands at defaults (Vercel uses `vercel.json` at repo root if present)
4. Expand **Environment Variables** and add:
   - **Key**: `VITE_API_BASE_URL`
   - **Value**: your Render URL from Section C (e.g. `https://hullcalc-api.onrender.com`)
5. Click **Deploy**. Wait ~90 s.
6. Copy the deployed URL (e.g. `https://hullcalc.vercel.app`).
7. Open it in your browser. Click Calculate. It should work end-to-end.

---

## Section E — Update backend CORS with your real Vercel URL

The backend already accepts any `*.vercel.app` subdomain via a regex, so this usually works out of the box. If you use a **custom domain** (e.g. from your Namecheap `.me` in the Student Pack), edit `backend/app/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        "https://hullcalc.vercel.app",
        "https://your-custom-domain.me",   # ← add this
    ],
    allow_origin_regex=r"https://.*\.vercel\.app",
    ...
)
```

Commit and push. Render auto-redeploys on push.

---

## Section F — Local Docker (optional but great CV keyword)

**Prerequisite**: Docker Desktop installed (`../../00_Setup_YourDevMachine.md` Step 7).

From `HullCalc/`:
```powershell
docker compose up --build
```

Wait ~2 min for images to build the first time. Then:
- Backend: <http://localhost:8000/docs>
- Frontend: <http://localhost:5173> (nginx proxies `/api/*` to the backend service)

To stop:
```powershell
docker compose down
```

Why Docker matters on your CV:
- Every serious backend job listing mentions Docker.
- Shows you understand "runs on my machine" is not enough.
- `docker compose up` = one command reproduces the whole stack for a reviewer.

---

## Section G — Polish for the CV bullet

Now that a public URL exists, update your CV entry:

> **HullCalc — Full-Stack Ship-Design Calculator** · [github.com/YOUR-USERNAME/hullcalc] · [**hullcalc.vercel.app**] (live)
> *Stack: React, TypeScript, Tailwind, FastAPI, Pydantic, pytest, Vitest, Docker, GitHub Actions, Vercel + Render*
> - Built a responsive web calculator computing 6 standard naval-architecture parameters (block coefficient, Froude number, displacement, Reynolds number, wetted-surface area, midship coefficient) with input validation and unit conversion.
> - Designed a REST API with 8 endpoints, wrote **46 automated tests** (37 pytest + 9 Vitest) achieving **94% backend / 83% frontend coverage**.
> - Containerised both services with multi-stage Dockerfiles; single-command dev via `docker compose up`; automated CI on GitHub Actions on every push.
> - Deployed frontend on Vercel and backend on Render (free tier); page loads under 1.2 s on 3G.

---

## Section H — Add a Loom demo (2 minutes of work, huge CV upgrade)

1. Install Loom (free): <https://www.loom.com/download>.
2. Record 30–60 s: open the deployed URL, click through 2–3 formulas showing the result cards, click one with invalid input to show error handling.
3. Copy the shareable link.
4. Paste it near the top of `HullCalc/README.md`:

```markdown
🎥 **[Watch the 60-second demo](https://www.loom.com/share/YOUR-LOOM-ID)**
```

Recruiters click. Recruiters remember.

---

## Section J — Alternative: deploy the frontend to GitHub Pages (do later, at your own pace)

GitHub Pages is another free frontend host — **no Student Pack needed, no card required**, just a public GitHub repo. Use this if you can't use Vercel, or if you want an all-on-GitHub setup.

**Trade-offs vs Vercel**:
- ✅ Everything lives on GitHub. Simpler mental model.
- ⚠️ App is served at a sub-path like `/hullcalc/` instead of `/`.
- ⚠️ No built-in SPA fallback — you must add a `404.html` redirect trick.
- ⚠️ Slower deploys (~90 s vs Vercel's 30 s).
- ⚠️ Cannot host the backend here — GitHub Pages is static only. Backend still goes to Render (Section C).

### Steps (do these once you have Vercel or Render working, or as your primary path)

1. **Add `base` to `frontend/vite.config.ts`** — between `plugins` and `server`:

    ```typescript
    export default defineConfig({
      plugins: [react()],
      base: '/hullcalc/',   // ← must match your repo name exactly, with trailing slash
      server: { ... },
      test: { ... },
    });
    ```

2. **Add a SPA-fallback file** `frontend/public/404.html`:

    ```html
    <!DOCTYPE html>
    <html>
      <head>
        <meta charset="utf-8" />
        <title>Redirecting…</title>
        <meta http-equiv="refresh" content="0;URL='/hullcalc/'" />
      </head>
      <body>Redirecting…</body>
    </html>
    ```

    (Anything Vite copies from `public/` ends up in `dist/` at build time.)

3. **Create `.github/workflows/deploy-pages.yml`**:

    ```yaml
    name: Deploy to GitHub Pages

    on:
      push:
        branches: [main]

    permissions:
      contents: read
      pages: write
      id-token: write

    concurrency:
      group: pages
      cancel-in-progress: true

    jobs:
      build:
        runs-on: ubuntu-latest
        defaults:
          run:
            working-directory: frontend
        steps:
          - uses: actions/checkout@v4
          - uses: actions/setup-node@v4
            with:
              node-version: '20'
              cache: npm
              cache-dependency-path: frontend/package-lock.json
          - run: npm ci
          - name: Build
            env:
              VITE_API_BASE_URL: https://hullcalc-api.onrender.com   # ← your Render backend
            run: npm run build
          - uses: actions/upload-pages-artifact@v3
            with:
              path: frontend/dist

      deploy:
        needs: build
        runs-on: ubuntu-latest
        environment:
          name: github-pages
          url: ${{ steps.deployment.outputs.page_url }}
        steps:
          - id: deployment
            uses: actions/deploy-pages@v4
    ```

4. **Enable GitHub Pages** in your repo:
    - Repo → **Settings** → **Pages**
    - Under **Build and deployment**, set **Source** = **GitHub Actions**
    - Save

5. **Push to `main`**. The workflow runs. When it finishes (Actions tab → green tick), your site is live at:
    ```
    https://YOUR-USERNAME.github.io/hullcalc/
    ```

6. **Update the backend CORS** — actually you don't need to. The backend regex already whitelists `*.github.io` out of the box:
    ```python
    allow_origin_regex=r"https://.*\.(vercel\.app|github\.io)"
    ```
    So a GitHub Pages deploy works with **zero** backend changes.

### GitHub Pages gotchas
| Symptom | Fix |
|---|---|
| Blank page, 404 on assets | `base` in `vite.config.ts` doesn't match repo name exactly (case-sensitive) |
| Direct visit to `/hullcalc/anything` 404s | Confirm `public/404.html` exists and appears in `dist/` after build |
| CORS error on Calculate | Backend not deployed yet, or `VITE_API_BASE_URL` in workflow points at the wrong URL |
| Old code after push | Workflow still running — check the Actions tab |
| "Failed to fetch" locally after adding `base` | Update the Vite proxy setup or run `npm run build && npm run preview` to test locally at the same base path |

### Prefer Vercel if you can
For a beginner in 2026 the effort/reward tilts to Vercel: no base-path fiddling, no SPA hack, auto-preview URLs on every PR. Use GitHub Pages only if Vercel is blocked or you specifically want everything under github.com.

---

## Section K — Common deployment failures

| Symptom | Fix |
|---|---|
| Render build fails: `pip install` error | Ensure `PYTHON_VERSION=3.11.9` env var is set |
| Render deploys but `/health` 404s | Check start command uses `$PORT` and binds `0.0.0.0` |
| Vercel deploy succeeds but page is blank | Root Directory not set to `frontend`; redeploy after fixing |
| Vercel deploy works but Calculate button fails with CORS error | `VITE_API_BASE_URL` env var missing or misspelled |
| Vercel deploy shows old code after push | Trigger a redeploy from the Vercel dashboard |
| Frontend calls localhost even in production | You forgot to set `VITE_API_BASE_URL`; env vars must exist at *build time* on Vercel |

---

## What comes next (your call)

- **Build MarineRoute (project 2 of 7)** — reuses this exact stack, only new work is the Open-Meteo integration and caching. About 3 hours to a live demo.
- **Build MaritimeGPT (the AI flagship, on all 3 CVs)** — biggest CV upgrade, ~5 focused days.
- **Move on to Data or Consulting projects** — same rigour, different stack.

You now have **1 project fully productionised** with tests, CI, Docker, and a live URL. Congratulations — that puts you ahead of most 2nd-year applicants already.
