# HullCalc — Frontend Build Guide (Part 2 of 3)

**What you'll have at the end**: A React web app running at `http://localhost:5173` that calls your backend, with 6 formula tabs, input validation, result cards, and a passing Vitest suite.

**Time**: 60–90 min including reading.

**Prerequisites**:
1. Finish `../../00_Setup_YourDevMachine.md` (need Node 20+).
2. Finish `01_backend_build_guide.md` — the backend must be up before we can call it.

---

## Section A — Why these choices (interview cheat sheet)

| Choice | Why it wins |
|---|---|
| **Vite** (not CRA / webpack) | Vite is the modern default in 2026. Dev server starts in < 1 s, HMR in < 100 ms. |
| **React 18** + **TypeScript** | Type-safe UI. Catches "props.name is undefined" at compile time, not in production. |
| **Tailwind CSS** | Utility classes = no CSS files to name. Consistent design system. Recognised by every recruiter. |
| **Vitest** + **Testing Library** | Vitest = Jest-compatible but faster (same Vite engine). Testing Library forces you to test *user behaviour*, not implementation. |
| **`lucide-react`** | Beautiful open-source icons. `<Anchor />` for the header — instant maritime theme. |
| **Config-driven forms** | Six formulas share ONE component (`CalculatorForm`) driven by an entry in `formulas.ts`. Add a 7th formula = 1 config entry, 0 new components. |

---

## Section B — Step-by-step build

### Step 1 — Create the frontend folder

```powershell
cd C:\Users\pkura\Projects\HullCalc
mkdir frontend -Force
cd frontend
```

### Step 2 — Copy the reference files

Copy every file from `.copilot\session-state\...\files\HullCalc\frontend\` into `C:\Users\pkura\Projects\HullCalc\frontend\` (keep the same folder structure).

The 17 files you should end up with:

```
frontend/
├── package.json
├── vite.config.ts
├── tsconfig.json
├── tailwind.config.js
├── postcss.config.js
├── index.html
├── .gitignore
├── .env.example
├── README.md
├── src/
│   ├── main.tsx
│   ├── App.tsx
│   ├── index.css
│   ├── vite-env.d.ts
│   ├── types.ts
│   ├── config/formulas.ts
│   ├── lib/api.ts
│   └── components/
│       ├── Header.tsx
│       ├── Footer.tsx
│       ├── CalculatorForm.tsx
│       ├── InputField.tsx
│       ├── ResultDisplay.tsx
│       └── ErrorMessage.tsx
└── tests/
    ├── setup.ts
    ├── api.test.ts
    └── CalculatorForm.test.tsx
```

### Step 3 — Install dependencies

```powershell
npm install
```

This takes 30–90 s. If it fails with a network error, try again — npm registry hiccups.

**Under the hood**:
- Reads `package.json`
- Downloads every listed package plus their transitive deps into `node_modules/`
- Creates `package-lock.json` (pins exact versions — commit this to git)

Verify:
```powershell
Get-Item node_modules -ErrorAction SilentlyContinue | Select-Object Name
```
Should print `node_modules`.

### Step 4 — Run the test suite

```powershell
npm test
```

Expected: 9 tests pass in a couple of seconds. If tests fail, read the error — most beginner failures come from an incomplete file copy.

### Step 5 — Start the dev server (backend must be running first)

**In a first terminal** — start the backend if it's not already:
```powershell
cd C:\Users\pkura\Projects\HullCalc\backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

**In a second terminal** — start the frontend:
```powershell
cd C:\Users\pkura\Projects\HullCalc\frontend
npm run dev
```

Expected output:
```
  VITE v6.x.x  ready in 500 ms

  ➜  Local:   http://localhost:5173/
```

Open <http://localhost:5173> in your browser. You should see:
- Dark blue header "HullCalc" with an anchor icon
- 6 clickable tabs (Cb, Δ, Fn, Re, S, Cm)
- A form pre-filled with sample values
- Click **Calculate** → green result card with the computed value

Try invalid input (change volume to `-1`) → red error card.

### Step 6 — Production build (optional now, useful for deploy)

```powershell
npm run build
```

Produces `dist/` — a folder of static files ready to serve on any CDN (Vercel, Netlify, GitHub Pages).

Preview the built version:
```powershell
npm run preview
```

---

## Section C — Common beginner errors & fixes

| Symptom | Cause | Fix |
|---|---|---|
| `npm is not recognised` | Node not on PATH | Re-install Node with defaults; open a new terminal |
| `Failed to fetch` in browser | Backend not running | Start `uvicorn` in the other terminal first |
| Blank page, "React refused to render" | Missing `<div id="root">` in `index.html` | Recopy `index.html` |
| Tailwind classes have no effect | Missing `@tailwind` directives in `index.css` | Recopy `src/index.css` |
| Vitest can't find `expect` | `setupFiles` path wrong in `vite.config.ts` | Ensure it's `./tests/setup.ts` |
| Type errors on save | VS Code Python extension conflict | Reload VS Code (Ctrl+Shift+P → "Reload Window") |

---

## Section D — What to commit to git

From the `HullCalc/` root:
```powershell
git add .
git commit -m "HullCalc: React frontend calling FastAPI backend"
git push
```

Files git should ignore (already listed in `.gitignore`):
- `node_modules/` (huge, reproducible from `package-lock.json`)
- `dist/`, `coverage/`, `.vite/` (build outputs)
- `.env.local` (local secrets, if any)

---

## Section E — What comes next

Turn 3 will:
- Add Docker + docker-compose for one-command local dev
- Add GitHub Actions CI running both backend + frontend tests on every push
- Deploy backend to Render (free) and frontend to Vercel (free)
- Add screenshots + a Loom demo link to the top-level README

At that point you'll have a live URL for your CV.
