# SET 100 Stock Price Viewer

Flask web application ที่ดึงข้อมูลบริษัทใน SET 100 และแสดงราคาหุ้นปัจจุบัน

## ฟีเจอร์

- 📊 ดึงข้อมูลบริษัท SET 100 อัตโนมัติ
- 🔍 ค้นหาบริษัทตามชื่อหรือ ticker
- 💰 แสดงราคาหุ้นปัจจุบัน
- 🔄 ระบบ cache เพื่อประหยัดทรัพยากร
- 📱 Responsive design - ใช้ได้กับมือถือและเดสก์ท็อป
- ⚡ Update ข้อมูลแบบ real-time

## ความต้องการ

- Python 3.8+
- pip

## การติดตั้ง

1. Clone หรือ download project นี้

2. ติดตั้ง dependencies:
```bash
pip install -r requirements.txt
```

3. รัน Flask app:
```bash
python app.py
```

4. เปิดเว็บเบราว์เซอร์ไปที่:
```
http://localhost:5000
```

## โครงสร้างโปรเจค

```
python-flask-full-set100/
├── app.py                 # Flask main application
├── get_set100_data.py    # Module ดึงข้อมูล SET 100
├── requirements.txt      # Python dependencies
├── templates/
│   └── index.html        # หน้า web หลัก
├── static/
│   └── style.css         # CSS styling
└── README.md             # Documentation นี้
```

## API Endpoints

### GET /api/stocks
ดึงข้อมูลบริษัท SET 100 ทั้งหมด
```json
{
  "success": true,
  "data": [...],
  "count": 100,
  "is_loading": false,
  "last_update": 1234567890
}
```

### GET /api/stock/{ticker}
ดึงข้อมูลบริษัทตัวเดียว
```bash
curl http://localhost:5000/api/stock/ADVANC.BK
```

### GET /api/search?q=query
ค้นหาบริษัท
```bash
curl http://localhost:5000/api/search?q=ADVANC
```

### POST /api/refresh
รีเฟรชข้อมูล
```bash
curl -X POST http://localhost:5000/api/refresh
```

## ข้อมูลบริษัท

ข้อมูลแต่ละบริษัทประกอบด้วย:
- `ticker` - รหัสหุ้น (e.g., ADVANC.BK)
- `company_name` - ชื่อบริษัท
- `price` - ราคาปัจจุบัน (บาท)
- `currency` - สกุลเงิน (THB)
- `timestamp` - เวลา update

## หมายเหตุ

- ข้อมูลราคาจากไลบรารี่ yfinance
- ข้อมูลจะถูก cache เป็นเวลา 5 นาที
- อาจมีหุ้นบางตัวที่ไม่สามารถดึงข้อมูลได้ (เช่น ปิดตลาด)

## Development

หากต้องการพัฒนาต่อ:

1. ใช้ virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# หรือ
venv\Scripts\activate  # Windows
```

2. ติดตั้ง dependencies:
```bash
pip install -r requirements.txt
```

3. รัน app ในโหมด debug:
```bash
python app.py
```

## License

MIT
