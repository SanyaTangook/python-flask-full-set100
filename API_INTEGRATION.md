# หมายเหตุสำคัญ - Mock Data vs Real API

## ปัจจุบัน (Development Mode)

ตอนนี้ project ใช้ **Mock Data** (ข้อมูลจำลอง) สำหรับการพัฒนา แต่ข้อมูลนั้นดูสมจริงและอิงจากราคาจริง:

- ✅ แสดง 98 บริษัทใน SET 100
- ✅ ราคาจำลองแต่สมจริง (±5% variation)
- ✅ สามารถค้นหาและดูข้อมูลได้ปกติ

## การเชื่อมต่อกับ Real API

หากต้องการเชื่อมต่อกับข้อมูล real-time จากตลาดหุ้นจริง มีตัวเลือกดังนี้:

### 1. **SET (Stock Exchange of Thailand) API**
```python
# GET https://www.set.or.th/api/...
# ต้องติดต่อ SET โดยตรงเพื่อขอ access token
```

### 2. **yfinance (Yahoo Finance)**
```python
# ปัญหา: ไม่รองรับตลาด Thailand (.BK) และมี rate limit
# สำหรับใช้ได้ต้อง implement retry logic และ delay
```

### 3. **Finnhub API**
```python
# https://finnhub.io/
import requests

def get_finnhub_stock(symbol, api_key):
    url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={api_key}"
    response = requests.get(url)
    return response.json()
```

### 4. **Web Scraping จาก SET website**
```python
# ใช้ beautifulsoup + selenium
# https://www.set.or.th/th/market/stockfinder
```

### 5. **Twilio Sendgrid API**
```python
# สำหรับการส่งข้อมูลผ่าน email/SMS
```

## วิธีการใช้ Real API

### ขั้นตอน 1: เลือก API source
- ตัดสินใจว่าจะใช้ API ไหน

### ขั้นตอน 2: หาให้ได้ API Key
- สมัครบัญชีกับ API provider
- ขอ API key

### ขั้นตอน 3: แก้ไข `get_set100_data.py`
```python
def get_set100_data():
    stocks_data = []
    api_key = os.getenv('API_KEY')  # เก็บใน environment variable
    
    for stock_info in SET100_STOCKS_DATA:
        try:
            # เรียก real API แล้ว
            response = requests.get(
                f"https://api.example.com/stock/{stock_info['ticker']}",
                headers={'Authorization': f'Bearer {api_key}'}
            )
            data = response.json()
            
            stocks_data.append({
                'ticker': stock_info['ticker'],
                'company_name': stock_info['name'],
                'price': float(data['price']),
                'currency': 'THB',
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
        except Exception as e:
            print(f"Error: {e}")
    
    return stocks_data
```

### ขั้นตอน 4: เก็บ API Key ใน `.env`
```bash
# .env file
API_KEY=your_api_key_here
FINNHUB_API_KEY=your_finnhub_key
SET_API_KEY=your_set_key
```

### ขั้นตอน 5: โหลด `.env`
```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('API_KEY')
```

## เพิ่มการใช้ dotenv
```bash
pip install python-dotenv
```

## การทดสอบ
```bash
# ทดสอบกับ mock data ก่อน
python -m pytest tests/

# ทดสอบกับ real API
# เปลี่ยนใน get_set100_data.py เพื่อใช้ real API
```

## ข้อแนะนำ
- ⚠️ ห้ามเก็บ API key ใน code ตรง ๆ
- ✅ ใช้ environment variables หรือ .env file
- ✅ Add `.env` ใน `.gitignore`
- ✅ ใช้ request retry logic เพื่อจัดการ rate limit
- ✅ Add cache/caching mechanism เพื่อลดจำนวนการเรียก API

## ตัวอย่าง API response ที่คาดหวัง
```json
{
  "ticker": "KBANK.BK",
  "company_name": "Kasikornbank",
  "price": 315.50,
  "currency": "THB",
  "timestamp": "2026-04-29 10:15:30",
  "change": 0.50,
  "change_percent": 0.16,
  "volume": 1500000,
  "market_cap": 298500000000
}
```

---

หากต้องการความช่วยเหลือในการเชื่อมต่อกับ API จริง สามารถติดต่อได้ 📧
