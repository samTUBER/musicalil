
#!/usr/bin/env bash
set -e
# load .env if exists
if [ -f .env ]; then
  export $(grep -v '^#' .env | xargs)
fi
echo "Starting backend..."
cd backend
if [ ! -d "venv" ]; then
  python3 -m venv venv
fi
source venv/bin/activate
pip install -r requirements.txt >/dev/null 2>&1 || true
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACK_PID=$!
cd ..
echo "Starting frontend..."
cd frontend
if [ ! -d "node_modules" ]; then
  npm install >/dev/null 2>&1 || true
fi
npm run dev &
FRONT_PID=$!
echo "Backend PID: $BACK_PID, Frontend PID: $FRONT_PID"
echo "Press Ctrl+C to stop"
wait
