@echo off
REM Startup script for GATE Compass on Windows
REM This script starts both backend and frontend services

echo ================================================
echo   Starting GATE Compass
echo ================================================

REM Check if we're in the right directory
if not exist "backend" (
    echo Error: Please run this script from the Gate Compass root directory
    exit /b 1
)

if not exist "frontend" (
    echo Error: Please run this script from the Gate Compass root directory
    exit /b 1
)

REM Create logs directory
if not exist "logs" mkdir logs

REM Start Backend
echo.
echo Starting Backend...
cd backend

REM Check if virtual environment exists
if not exist "venv" (
    echo Virtual environment not found!
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    python -m pip install --upgrade pip
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)

REM Check if database exists
if not exist "gate_compass.db" (
    echo Database not found. Initializing...
    python init_db.py
)

REM Start backend server in new window
echo Starting FastAPI server...
start "GATE Compass Backend" cmd /k "venv\Scripts\activate.bat && uvicorn main:app --reload"

cd ..

REM Wait for backend to start
timeout /t 3 /nobreak > nul

REM Start Frontend
echo.
echo Starting Frontend...
cd frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing frontend dependencies...
    call npm install
)

REM Start frontend server in new window
echo Starting Vite dev server...
start "GATE Compass Frontend" cmd /k "npm run dev"

cd ..

REM Print status
echo.
echo ================================================
echo   GATE Compass is running!
echo ================================================
echo.
echo   Backend API:  http://localhost:8000
echo   API Docs:     http://localhost:8000/docs
echo   Frontend:     http://localhost:5173
echo.
echo   Check the opened terminal windows for logs
echo.
echo   Press any key to close this window
echo.
pause > nul
