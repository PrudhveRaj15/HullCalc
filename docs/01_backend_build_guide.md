# HullCalc — Backend Build Guide (Part 1 of 3)

**What you'll have at the end**: A working REST API running on your laptop at `http://localhost:8000`, with 6 endpoints, interactive Swagger docs at `/docs`, and a green test suite with coverage report.

**Time**: 45–90 min including reading.

**Prerequisites**: Finish `../../00_Setup_YourDevMachine.md` first.

---

## Section A — Why we made these choices

Before we type anything, understand the *why* — this is what you'll explain in interviews.

| Choice | Why it wins |
|---|---|
| **FastAPI** (not Flask or Django) | Async, super-fast, auto-generates Swagger docs, Pydantic validation built in. Interview keyword. |
| **Pydantic v2** | Enforces types at API boundary. If a user sends a string for `length`, Pydantic rejects it *before* your code runs. |
| **Pure functions in `calculations.py`** | Formulas have no dependency on FastAPI. Easy to unit-test, easy to reuse (e.g., from a CLI or Jupyter). |
| **`pytest` + `pytest-cov`** | Standard Python testing. Coverage report tells you which lines have tests. |
| **`httpx` + FastAPI `TestClient`** | Lets tests hit real endpoints without spinning up a server. |
| **`ruff`** | Linter & formatter in one, 100× faster than flake8/black. |

---

## Section B — Step-by-step build

### Step 1 — Create a project folder in your real workspace

Open PowerShell (Windows key → PowerShell → Enter). Copy-paste:

```powershell
mkdir C:\Users\pkura\Projects\HullCalc\backend -Force
cd C:\Users\pkura\Projects\HullCalc\backend
```

**Why here?**: `Projects\` is the natural spot recruiters expect you to keep code, and it's the folder you'll push to GitHub. The `.copilot\session-state\...\files\HullCalc\` copy is your **reference** — copy the file contents *from* there *into* the real project folder.

### Step 2 — Create a Python virtual environment

```powershell
python -m venv .venv
```

**What this does**: creates a folder `.venv\` containing a private Python interpreter. It's isolated from your system Python — packages you install here won't leak into other projects.

Activate it (this step is per-terminal-session — you re-run it every time you open a new terminal):

```powershell
.\.venv\Scripts\Activate.ps1
```

If you see the error `execution of scripts is disabled on this system`, run this **once** to allow local scripts, then retry:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Type `y` when prompted. Then re-run the activate line above.

Your prompt should now start with `(.venv)`. That's how you know you're inside the virtual environment.

### Step 3 — Add requirements files and install

Create `requirements.txt` (runtime dependencies) and `requirements-dev.txt` (extra dev tools). Copy the content from the reference files in `.copilot\session-state\...\files\HullCalc\backend\`:

- `backend\requirements.txt`
- `backend\requirements-dev.txt`

Install everything:

```powershell
pip install -r requirements-dev.txt
```

This installs runtime + dev deps in one go (dev file references the runtime file with `-r requirements.txt`).

Verify:

```powershell
pip list
```

You should see `fastapi`, `uvicorn`, `pydantic`, `pytest`, `httpx`, `ruff`.

### Step 4 — Create the app source files

Create these four files under `backend\app\` (copy contents from the reference folder):

| File | What lives here |
|---|---|
| `app\__init__.py` | Empty file — marks `app` as a Python package |
| `app\constants.py` | Sea-water density, viscosity, gravity |
| `app\calculations.py` | Pure functions for each formula |
| `app\models.py` | Pydantic input/output schemas |
| `app\main.py` | FastAPI app + endpoints |

### Step 5 — Create the tests

Create these under `backend\tests\`:

| File | What lives here |
|---|---|
| `tests\__init__.py` | Empty — marks `tests` as a package |
| `tests\test_calculations.py` | Unit tests for pure functions (fast, no network) |
| `tests\test_api.py` | Integration tests hitting real endpoints via `TestClient` |

### Step 6 — Add configuration

- `pyproject.toml` — pytest and ruff settings
- `.gitignore` — files git should never track (the `.venv`, cache, etc.)

### Step 7 — Run the tests

```powershell
pytest
```

Expected: about 25+ tests, all green, plus a coverage table at the bottom showing >90% coverage of `app\`.

If tests fail, read the error message. The most common beginner cause is copying only part of a file.

### Step 8 — Run the API locally

```powershell
uvicorn app.main:app --reload
```

Uvicorn is the server that hosts FastAPI. `--reload` restarts it whenever you save a file.

Expected output:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

Open in browser:
- <http://localhost:8000/docs> — interactive Swagger UI. Try each endpoint here.
- <http://localhost:8000/health> — should return `{"status":"ok"}`.

### Step 9 — Test a real endpoint from another terminal

Open a **second** PowerShell window (leave `uvicorn` running in the first):

```powershell
curl -Method POST http://localhost:8000/api/v1/block-coefficient `
  -ContentType "application/json" `
  -Body '{"volume":12480,"length":120,"beam":20,"draught":8}'
```

Expected response:
```json
{"name":"Block Coefficient (Cb)","value":0.65,"unit":"dimensionless", ...}
```

If you see 0.65 → **your API works end-to-end**. 🎉

### Step 10 — Stop the server

In the terminal running uvicorn, press **Ctrl + C**.

---

## Section C — Common beginner errors & fixes

| Symptom | Cause | Fix |
|---|---|---|
| `python is not recognised` | Python not on PATH | Re-install with "Add to PATH" ticked, open new terminal |
| `activate.ps1 cannot be loaded` | PowerShell script policy | `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` |
| `ModuleNotFoundError: fastapi` | Venv not activated OR deps not installed | Re-run `.\.venv\Scripts\Activate.ps1` and `pip install -r requirements-dev.txt` |
| `pytest` says "no tests ran" | Wrong folder | `cd` back to `backend\` folder before running |
| `Address already in use` on port 8000 | Another uvicorn still running | Ctrl+C the other one, or `uvicorn ... --port 8001` |
| Tests import errors | Missing `__init__.py` | Ensure both `app\__init__.py` and `tests\__init__.py` exist |

---

## Section D — Push to GitHub (after tests pass)

Inside `HullCalc\backend\`:

```powershell
cd C:\Users\pkura\Projects\HullCalc
git init
git add .
git commit -m "HullCalc: backend with 6 endpoints and passing tests"
```

Create a new empty repo on <https://github.com/new> named `hullcalc`. Then:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/hullcalc.git
git branch -M main
git push -u origin main
```

Refresh the GitHub page → your code is there.

---

## Section E — What comes next

- Turn 2: build the React frontend that calls this API.
- Turn 3: containerise with Docker and deploy live so your CV can link to a working demo.

You're now `1/3` of the way to a project with a live URL, tests, and a repo. Good work.
