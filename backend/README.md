# HullCalc — Backend (FastAPI)

Naval-architecture parameter calculator REST API.

## Endpoints (all return the same `CalculationResult` envelope)
| Method | Path | What it computes |
|---|---|---|
| GET | `/` | Service info |
| GET | `/health` | Liveness probe |
| GET | `/docs` | Interactive Swagger UI |
| POST | `/api/v1/block-coefficient` | Cb = ∇ / (L·B·T) |
| POST | `/api/v1/displacement` | Δ = ρ·∇ (tonnes) |
| POST | `/api/v1/froude-number` | Fn = V / √(g·L) |
| POST | `/api/v1/reynolds-number` | Re = V·L / ν |
| POST | `/api/v1/wetted-surface-area` | S ≈ 1.7·L·T + ∇/T |
| POST | `/api/v1/midship-coefficient` | Cm = Am / (B·T) |

## Local dev (Windows PowerShell)

```powershell
# 1. Create + activate venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install
pip install -r requirements-dev.txt

# 3. Run tests
pytest

# 4. Run the server
uvicorn app.main:app --reload
# → http://localhost:8000/docs
```

## Project layout

```
backend/
├── app/
│   ├── __init__.py
│   ├── constants.py       # sea-water density, viscosity, gravity
│   ├── calculations.py    # pure formula functions
│   ├── models.py          # Pydantic schemas
│   └── main.py            # FastAPI app + endpoints
├── tests/
│   ├── test_calculations.py    # unit tests
│   └── test_api.py             # integration tests
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
└── .gitignore
```

## Design choices
- **Pure functions in `calculations.py`** — no FastAPI dependency; easy to reuse and test.
- **Pydantic `PositiveFloat`** validates inputs at the API boundary before controllers run.
- **Uniform `CalculationResult`** envelope so the frontend has a consistent shape to render.
- **CORS** configured for local Vite (`:5173`), CRA (`:3000`), and any `*.vercel.app` deploy.
- **Tests split** into unit (`test_calculations.py`) and integration (`test_api.py`) tiers.

## Coverage

Run `pytest` and read the `Missing` column of the coverage table. Target ≥ 90 %.
