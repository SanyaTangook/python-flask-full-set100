from flask import Flask, render_template, jsonify, request
from get_set100_data import get_set100_data, get_stock_by_ticker
import threading
import time

app = Flask(__name__)

# เก็บข้อมูล cache
cached_data = {
    'stocks': [],
    'last_update': None,
    'is_loading': False
}

def fetch_data_background():
    """ดึงข้อมูลในพื้นหลัง"""
    cached_data['is_loading'] = True
    try:
        stocks = get_set100_data()
        cached_data['stocks'] = stocks
        cached_data['last_update'] = time.time()
    except Exception as e:
        print(f"Error fetching data: {str(e)}")
    finally:
        cached_data['is_loading'] = False

@app.route('/')
def index():
    """หน้าแรกแสดงข้อมูล SET 100"""
    return render_template('index.html')

@app.route('/api/stocks', methods=['GET'])
def get_stocks():
    """API ส่งข้อมูลหุ้น SET 100"""
    # ถ้าข้อมูลว่างหรือเก่าเกิน 5 นาที ให้ดึงใหม่
    if not cached_data['stocks'] or (time.time() - (cached_data['last_update'] or 0) > 300):
        if not cached_data['is_loading']:
            # ดึงข้อมูลในพื้นหลัง
            thread = threading.Thread(target=fetch_data_background)
            thread.daemon = True
            thread.start()
    
    return jsonify({
        'success': True,
        'data': cached_data['stocks'],
        'count': len(cached_data['stocks']),
        'is_loading': cached_data['is_loading'],
        'last_update': cached_data['last_update']
    })

@app.route('/api/stock/<ticker>', methods=['GET'])
def get_stock(ticker):
    """API ดึงข้อมูลหุ้นตัวเดียว"""
    stock_data = get_stock_by_ticker(ticker)
    
    if stock_data:
        return jsonify({
            'success': True,
            'data': stock_data
        })
    else:
        return jsonify({
            'success': False,
            'message': f'ไม่พบข้อมูลสำหรับ {ticker}'
        }), 404

@app.route('/api/search', methods=['GET'])
def search_stocks():
    """ค้นหาหุ้นจากชื่อหรือ ticker"""
    query = request.args.get('q', '').lower()
    
    if not query:
        return jsonify({'success': False, 'message': 'กรุณากรอกคำค้นหา'}), 400
    
    results = [
        stock for stock in cached_data['stocks']
        if query in stock['ticker'].lower() or query in stock['company_name'].lower()
    ]
    
    return jsonify({
        'success': True,
        'data': results,
        'count': len(results)
    })

@app.route('/api/refresh', methods=['POST'])
def refresh_data():
    """รีเฟรชข้อมูล"""
    if not cached_data['is_loading']:
        thread = threading.Thread(target=fetch_data_background)
        thread.daemon = True
        thread.start()
        return jsonify({'success': True, 'message': 'กำลังอัปเดตข้อมูล...'})
    else:
        return jsonify({'success': False, 'message': 'กำลังดึงข้อมูลอยู่แล้ว'})

if __name__ == '__main__':
    # ดึงข้อมูลตั้งแต่เริ่มต้น
    thread = threading.Thread(target=fetch_data_background)
    thread.daemon = True
    thread.start()
    
    app.run(debug=True, host='0.0.0.0', port=5001)
