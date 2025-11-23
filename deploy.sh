#!/bin/bash
# Production deployment script for Gate Compass

set -e

# 1. Build frontend
cd "$(dirname "$0")/../frontend"
echo "Building frontend..."
npm install
npm run build

# 2. Prepare backend
cd "../backend"
echo "Installing backend dependencies..."
pip install -r requirements.txt

# 3. Run backend server (production)
echo "Starting backend server..."
# Use gunicorn for production
if ! command -v gunicorn &> /dev/null; then
  pip install gunicorn
fi
gunicorn main:app -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000 &

# 4. Serve frontend (static)
cd "../frontend"
echo "Serving frontend..."
# Use serve if available, else install
if ! command -v serve &> /dev/null; then
  npm install -g serve
fi
serve -s dist -l 3000 &

# 5. Print access info
echo "Deployment complete!"
echo "Frontend: http://localhost:3000"
echo "Backend: http://localhost:8000"

echo "To stop servers, kill the respective processes."
