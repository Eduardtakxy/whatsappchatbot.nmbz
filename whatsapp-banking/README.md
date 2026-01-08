# WhatsApp Banking (scaffold)

This repository contains a minimal FastAPI scaffold for a WhatsApp banking chatbot backend.

Quick start

1. Create and activate a virtual environment (PowerShell):

```powershell
cd C:\Users\edwardt\whatsapp-banking
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pytest pytest-asyncio httpx
```

2. Run the server

```powershell
.\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

3. Run tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Project structure

- `app.py` — main FastAPI app
- `routers/` — endpoint scaffolding (account, transfer, auth, selfie)
- `tests/` — test suite (pytest + TestClient)

Next recommended steps

- Implement JWT-based auth and protect transaction endpoints
- Integrate a selfie/liveness provider (configure via env vars)
- Add persistent storage and migrations
- Add CI and Dockerfiles
 
New features added in scaffold:

- Selfie provider stub (`selfie_provider.py`) with pluggable interface
- SQLAlchemy models (`models.py`) and `database.py` (SQLite by default)
- Alembic scaffold under `alembic/` for migrations
- `Dockerfile` and `docker-compose.yml` for local containerized run
- GitHub Actions CI workflow at `.github/workflows/ci.yml`

Run tests and start server (venv):

```powershell
cd C:\Users\edwardt\whatsapp-banking
.\.venv\Scripts\Activate.ps1
python -m pytest -q
python -m uvicorn app:app --reload --port 8000
```
