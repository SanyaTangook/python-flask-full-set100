@echo off
REM SET 100 Stock Price Viewer - Setup Script (Windows)

echo.
echo 🚀 SET 100 Stock Price Viewer - Setup
echo ======================================
echo.

REM สร้าง virtual environment ถ้ายังไม่มี
if not exist "venv" (
    echo 📦 สร้าง virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo ✅ Activate virtual environment...
call venv\Scripts\activate.bat

REM ติดตั้ง dependencies
echo 📥 ติดตั้ง dependencies...
pip install -r requirements.txt

echo.
echo ✨ Setup เสร็จแล้ว!
echo.
echo 📝 วิธีรัน:
echo   1. Activate virtual environment: venv\Scripts\activate.bat
echo   2. รัน app: python app.py
echo   3. เปิด http://localhost:5000 ในเว็บเบราว์เซอร์
echo.
