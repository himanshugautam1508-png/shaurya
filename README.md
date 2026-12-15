# myservice

A minimal, production-ready FastAPI service with tests, Docker, and CI.

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```
Docs: http://localhost:8000/docs

## Test and lint
```bash
ruff check . && pytest
```

## Docker
```bash
docker build -t myservice .
docker run -p 8000:8000 -e APP_ENV=production myservice
```

## Configuration (environment variables)
| Variable | Default | Purpose |
|---|---|---|
| `APP_NAME` | `myservice` | Service name |
| `APP_ENV` | `production` | Environment label |
| `LOG_LEVEL` | `INFO` | Logging level |

## Push to GitHub
```bash
git init && git add . && git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<you>/myservice.git
git push -u origin main
```
