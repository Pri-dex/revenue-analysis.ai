@echo off
echo Starting Business Analytics Dashboard...
echo.

echo Starting Backend Server...
start "Backend Server" cmd /k "node server/index-simple.js"

echo Waiting 3 seconds for server to start...
timeout /t 3 /nobreak > nul

echo Starting Frontend Client...
start "Frontend Client" cmd /k "cd client && npm start"

echo.
echo 🚀 Both servers are starting!
echo 📊 Backend: http://localhost:5000
echo 🌐 Frontend: http://localhost:3000
echo.
echo Press any key to close this window...
pause > nul 