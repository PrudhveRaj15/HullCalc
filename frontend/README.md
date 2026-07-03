# HullCalc — Frontend (React + Vite + Tailwind)

Single-page app for the HullCalc REST API. Tabbed selector for 6 formulas, each with input validation, live result cards, and clear error states.

**Stack**: React 18 · TypeScript 5.7 · Vite 6 · Tailwind CSS 3.4 · Vitest 2 · Testing Library · lucide-react

## Local dev (backend must be running first)

```powershell
npm install
npm run dev            # → http://localhost:5173
npm test               # runs Vitest suite
npm run build          # production build in dist/
npm run test:coverage  # coverage report in coverage/
```

## Project layout

```
frontend/
├── src/
│   ├── main.tsx                    React entry point
│   ├── App.tsx                     Tabbed formula selector
│   ├── index.css                   Tailwind entrypoint
│   ├── vite-env.d.ts               Vite env types
│   ├── types.ts                    Shared TypeScript types
│   ├── config/
│   │   └── formulas.ts             Definitions for all 6 formulas
│   ├── lib/
│   │   └── api.ts                  Typed fetch wrapper
│   └── components/
│       ├── Header.tsx
│       ├── Footer.tsx
│       ├── CalculatorForm.tsx      One form for the active formula
│       ├── InputField.tsx          Labelled numeric input
│       ├── ResultDisplay.tsx       Green success card
│       └── ErrorMessage.tsx        Red error alert
├── tests/
│   ├── setup.ts                    Vitest global setup
│   ├── api.test.ts                 API client tests
│   └── CalculatorForm.test.tsx     Component tests
├── index.html
├── package.json
├── vite.config.ts
├── tsconfig.json
├── tailwind.config.js
├── postcss.config.js
├── .env.example
└── .gitignore
```

## Design choices
- **Config-driven** — adding a 7th formula is 1 entry in `src/config/formulas.ts`, no new components.
- **Typed API client** returns `CalculationResult` on 2xx or throws `ApiError` on non-2xx.
- **Accessible** — `role="tab"` on selector, `role="alert"` on errors, `<label>` for every input, visible focus rings.
- **UX detail** — the previous result clears the moment a user edits an input, so stale numbers never sit next to fresh inputs.
- **Vite proxy** — during `npm run dev`, `/api/*` is proxied to `http://localhost:8000` so browsers see everything as same-origin (no CORS in dev).
- **Env override** — set `VITE_API_BASE_URL` in `.env.local` to point the built app at a deployed backend.
