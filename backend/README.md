
# Backend (FastAPI)

Run locally (linux/mac):
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

API Endpoints:
- GET /health
- POST /api/v1/transfers/transfer  -> start transfer
- GET /api/v1/transfers/{id} -> get transfer status
- GET /api/v1/oauth/spotify/login -> redirect user to spotify (frontend should call)
- GET /api/v1/oauth/spotify/callback -> exchange code and store tokens (stub)
(similar endpoints for youtube/apple)
