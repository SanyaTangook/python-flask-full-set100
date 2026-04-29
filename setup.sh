#!/bin/bash

# SET 100 Stock Price Viewer - Setup Script

echo "🚀 SET 100 Stock Price Viewer - Setup"
echo "======================================"
echo ""

# สร้าง virtual environment ถ้ายังไม่มี
if [ ! -d "venv" ]; then
    echo "📦 สร้าง virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "✅ Activate virtual environment..."
source venv/bin/activate

# ติดตั้ง dependencies
echo "📥 ติดตั้ง dependencies..."
pip install -r requirements.txt

echo ""
echo "✨ Setup เสร็จแล้ว!"
echo ""
echo "📝 วิธีรัน:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. รัน app: python app.py"
echo "  3. เปิด http://localhost:5000 ในเว็บเบราว์เซอร์"
echo ""
