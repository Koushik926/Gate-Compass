#!/bin/bash

# Startup script for GATE Compass
# This script starts both backend and frontend services

echo "================================================"
echo "  Starting GATE Compass"
echo "================================================"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if we're in the right directory
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo -e "${RED}Error: Please run this script from the Gate Compass root directory${NC}"
    exit 1
fi

# Function to cleanup on exit
cleanup() {
    echo -e "\n${YELLOW}Shutting down services...${NC}"
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 0
}

trap cleanup INT TERM

# Start Backend
echo -e "\n${GREEN}Starting Backend...${NC}"
cd backend

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${RED}Virtual environment not found!${NC}"
    echo -e "${YELLOW}Creating virtual environment...${NC}"
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Check if database exists
if [ ! -f "gate_compass.db" ]; then
    echo -e "${YELLOW}Database not found. Initializing...${NC}"
    python init_db.py
fi

# Start backend server
echo -e "${GREEN}Starting FastAPI server...${NC}"
uvicorn main:app --reload --host 0.0.0.0 --port 8000 > ../logs/backend.log 2>&1 &
BACKEND_PID=$!

cd ..

# Wait a bit for backend to start
sleep 3

# Start Frontend
echo -e "\n${GREEN}Starting Frontend...${NC}"
cd frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo -e "${YELLOW}Installing frontend dependencies...${NC}"
    npm install
fi

# Start frontend server
echo -e "${GREEN}Starting Vite dev server...${NC}"
npm run dev > ../logs/frontend.log 2>&1 &
FRONTEND_PID=$!

cd ..

# Create logs directory if it doesn't exist
mkdir -p logs

# Print status
echo -e "\n${GREEN}================================================${NC}"
echo -e "${GREEN}  GATE Compass is running!${NC}"
echo -e "${GREEN}================================================${NC}"
echo ""
echo -e "  Backend API:  ${GREEN}http://localhost:8000${NC}"
echo -e "  API Docs:     ${GREEN}http://localhost:8000/docs${NC}"
echo -e "  Frontend:     ${GREEN}http://localhost:5173${NC}"
echo ""
echo -e "  Logs: ./logs/"
echo ""
echo -e "${YELLOW}Press Ctrl+C to stop all services${NC}"
echo ""

# Monitor processes
while kill -0 $BACKEND_PID 2>/dev/null && kill -0 $FRONTEND_PID 2>/dev/null; do
    sleep 1
done

# If we get here, one of the processes died
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${RED}Backend process died. Check logs/backend.log${NC}"
fi

if ! kill -0 $FRONTEND_PID 2>/dev/null; then
    echo -e "${RED}Frontend process died. Check logs/frontend.log${NC}"
fi

cleanup
