# HullCalc — Full-Stack Naval Architecture Calculator

[![CI](https://github.com/YOUR-USERNAME/hullcalc/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR-USERNAME/hullcalc/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/)
[![Node](https://img.shields.io/badge/node-20-brightgreen.svg)](https://nodejs.org/)

A web app that computes 6 standard naval-architecture parameters (block coefficient, displacement, Froude number, Reynolds number, wetted-surface area, midship section coefficient) from user-supplied ship dimensions.


## Stack
| Layer | Tech |
|---|---|
| Frontend | React 18 · TypeScript 5.7 · Vite 6 · Tailwind CSS 3.4 · lucide-react |
| Backend | Python 3.11 · FastAPI · Pydantic v2 · uvicorn |
| Testing | pytest · pytest-cov · Vitest · Testing Library · jsdom |
| Quality | ruff · TypeScript strict mode |
| Ops | Docker (multi-stage) · docker-compose · GitHub Actions CI |
| Hosting | Vercel (frontend) · Render (backend) · both free tier |

## Quick start

### Option 1: local dev (fastest)
```powershell
# Backend (terminal 1)
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
# → http://localhost:8000/docs

# Frontend (terminal 2)
cd frontend
npm install
npm run dev
# → http://localhost:5173
```

### Option 2: Docker (one command)
```powershell
docker compose up --build
# → http://localhost:5173  (nginx proxies /api to backend)
```

## Running the tests
```powershell
# Backend:
cd backend
pytest

# Frontend: 
cd frontend
npm test
```

## Repo layout

```
HullCalc/
├── .github/workflows/ci.yml        Automated tests on every push
├── docs/
│   ├── 01_backend_build_guide.md   Learn-by-building tutorial (backend)
│   ├── 02_frontend_build_guide.md  Learn-by-building tutorial (frontend)
│   ├── 03_deployment_guide.md      Push to GitHub → deploy live
│   └── formulas_reference.md       Naval-arch formula cheat sheet
├── backend/
│   ├── app/                        Source: constants, calculations, models, main
│   ├── tests/                      Unit + integration (37 tests, 94 % coverage)
│   ├── requirements.txt / -dev.txt
│   ├── pyproject.toml              pytest + ruff config
│   ├── Dockerfile                  Multi-stage, non-root user
│   └── .dockerignore  .gitignore
├── frontend/
│   ├── src/                        components, config, lib, App.tsx, main.tsx
│   ├── tests/                      Vitest suite (9 tests)
│   ├── package.json  vite.config.ts  tsconfig.json  tailwind.config.js
│   ├── Dockerfile                  Multi-stage, nginx runtime
│   ├── nginx.conf                  SPA fallback + /api proxy + cache headers
│   └── .dockerignore  .gitignore
├── docker-compose.yml              One-command full-stack local dev
├── render.yaml                     Render Blueprint (one-click backend deploy)
├── vercel.json                     Vercel config (frontend deploy)
├── LICENSE                         MIT
├── .gitignore
└── README.md                       This file
```

## License
MIT — see `LICENSE`.


