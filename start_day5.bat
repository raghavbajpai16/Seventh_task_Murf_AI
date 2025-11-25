@echo off
echo ========================================
echo Starting Day 5 - SDR Agent with Zerodha
echo ========================================
echo.

REM Check if livekit-server.exe exists
if not exist "livekit-server.exe" (
    echo ERROR: livekit-server.exe not found!
    echo Please make sure livekit-server.exe is in the project root directory.
    pause
    exit /b 1
)

echo Starting LiveKit Server...
start "LiveKit Server" cmd /k "livekit-server.exe --dev"

timeout /t 3 /nobreak >nul

echo Starting Backend Agent (Day 5 SDR)...
cd backend
start "Backend Agent" cmd /k "uv run python src/day5_sdr_agent.py dev"

timeout /t 3 /nobreak >nul

echo Starting Frontend...
cd ..\frontend
start "Frontend" cmd /k "pnpm dev"

echo.
echo ========================================
echo All services started!
echo ========================================
echo.
echo LiveKit Server: Running in dev mode
echo Backend Agent: Running Day 5 SDR Agent
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit (services will continue running)
pause >nul
