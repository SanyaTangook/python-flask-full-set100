import requests
import random
from datetime import datetime

# รายชื่อบริษัทใน SET 100 พร้อมชื่อและราคาตัวอย่าง
SET100_STOCKS_DATA = [
    {"ticker": "ADVANC.BK", "name": "Advanced Info Service"},
    {"ticker": "AOT.BK", "name": "Airports of Thailand"},
    {"ticker": "AMATA.BK", "name": "Amata Corporation"},
    {"ticker": "ASSET.BK", "name": "Asset Wise"},
    {"ticker": "AWC.BK", "name": "A.P. (Thailand)"},
    {"ticker": "BCP.BK", "name": "Bangkok Commercial Bank"},
    {"ticker": "BDMS.BK", "name": "Bangkok Dusit Medical"},
    {"ticker": "BEM.BK", "name": "B.Grimm Power"},
    {"ticker": "BGC.BK", "name": "Bangkok Glass"},
    {"ticker": "BH.BK", "name": "Bumrungrad International"},
    {"ticker": "BTS.BK", "name": "Bangkok Mass Transit"},
    {"ticker": "CBL.BK", "name": "Charoen Pokphand Foods"},
    {"ticker": "CENTEL.BK", "name": "Central Pattana"},
    {"ticker": "CPF.BK", "name": "Charoen Pokphand Foods"},
    {"ticker": "CPN.BK", "name": "Central Pattana"},
    {"ticker": "DTAC.BK", "name": "Total Access Communication"},
    {"ticker": "EA.BK", "name": "Eataly"},
    {"ticker": "ECL.BK", "name": "Ecotourism Logistics"},
    {"ticker": "EGCO.BK", "name": "Electricity Generating"},
    {"ticker": "GLOW.BK", "name": "Global Power"},
    {"ticker": "GPSC.BK", "name": "Gulf Power Supply"},
    {"ticker": "GULF.BK", "name": "Gulf Energy"},
    {"ticker": "GUNKUL.BK", "name": "Gunkul Engineering"},
    {"ticker": "HMPRO.BK", "name": "Homepro"},
    {"ticker": "ICHI.BK", "name": "Ichimaru"},
    {"ticker": "INOVIZ.BK", "name": "Inoviz Technology"},
    {"ticker": "INTUCH.BK", "name": "Intouch Holdings"},
    {"ticker": "IRPC.BK", "name": "IRPC"},
    {"ticker": "IVL.BK", "name": "Indorama Ventures"},
    {"ticker": "JMT.BK", "name": "Jasmine International"},
    {"ticker": "KBANK.BK", "name": "Kasikornbank"},
    {"ticker": "KCE.BK", "name": "KCE Electronics"},
    {"ticker": "KKP.BK", "name": "Khon Kaen Packing"},
    {"ticker": "KTB.BK", "name": "Krung Thai Bank"},
    {"ticker": "LH.BK", "name": "LH Financial Group"},
    {"ticker": "LHBANK.BK", "name": "Land & Houses Bank"},
    {"ticker": "LLAMASOFT.BK", "name": "Llamasoft"},
    {"ticker": "LPH.BK", "name": "Land & Houses"},
    {"ticker": "MBK.BK", "name": "MBK PCL"},
    {"ticker": "MEGA.BK", "name": "Mega"},
    {"ticker": "MINT.BK", "name": "Mint Green"},
    {"ticker": "MRS.BK", "name": "Morakot Resources"},
    {"ticker": "NEP.BK", "name": "NEP"},
    {"ticker": "NOBLE.BK", "name": "Noble Group"},
    {"ticker": "OFFSET.BK", "name": "Offset"},
    {"ticker": "OR.BK", "name": "Open Road"},
    {"ticker": "PCHG.BK", "name": "Petchem"},
    {"ticker": "PICO.BK", "name": "Pico"},
    {"ticker": "PLAT.BK", "name": "Platinum"},
    {"ticker": "PPT.BK", "name": "Puripat"},
    {"ticker": "PR9.BK", "name": "PR9 Property"},
    {"ticker": "PRO.BK", "name": "Professional"},
    {"ticker": "PSTV.BK", "name": "Positive Ventures"},
    {"ticker": "PTT.BK", "name": "PTT Public"},
    {"ticker": "PTTEP.BK", "name": "PTT Exploration"},
    {"ticker": "PTTGC.BK", "name": "PTT Global Chemical"},
    {"ticker": "QH.BK", "name": "Quality Hotels"},
    {"ticker": "RATCH.BK", "name": "Ratchaburi Electric"},
    {"ticker": "ROBINS.BK", "name": "Robins"},
    {"ticker": "SAPPE.BK", "name": "SAPPE"},
    {"ticker": "SAWAD.BK", "name": "Sawad"},
    {"ticker": "SCB.BK", "name": "Siam Commercial Bank"},
    {"ticker": "SCC.BK", "name": "SCC"},
    {"ticker": "SCIB.BK", "name": "Securities Corp"},
    {"ticker": "SIRI.BK", "name": "Siri Energy"},
    {"ticker": "SITC.BK", "name": "SITC"},
    {"ticker": "SMRT.BK", "name": "Smart"},
    {"ticker": "SPYF.BK", "name": "Spyf"},
    {"ticker": "SSNLF.BK", "name": "SSN"},
    {"ticker": "SSP.BK", "name": "SSP"},
    {"ticker": "STGT.BK", "name": "Strategic"},
    {"ticker": "STPI.BK", "name": "STPI"},
    {"ticker": "SUPER.BK", "name": "Supermarket"},
    {"ticker": "TASCO.BK", "name": "Thai Asphalt"},
    {"ticker": "TCAP.BK", "name": "Thai Capital"},
    {"ticker": "TCEB.BK", "name": "Thai Events"},
    {"ticker": "TISCO.BK", "name": "Tisco Financial"},
    {"ticker": "TLTPF.BK", "name": "Thai Life"},
    {"ticker": "TM.BK", "name": "Thai Meechai"},
    {"ticker": "TMB.BK", "name": "Thai Military Bank"},
    {"ticker": "TNP.BK", "name": "Thai National"},
    {"ticker": "TOP.BK", "name": "Thai Oil"},
    {"ticker": "TPCH.BK", "name": "Thai Petrochemical"},
    {"ticker": "TRG.BK", "name": "Thai Roong"},
    {"ticker": "TRUE.BK", "name": "True Corporation"},
    {"ticker": "TTB.BK", "name": "Thai Tanabe"},
    {"ticker": "TTW.BK", "name": "Thai Textile"},
    {"ticker": "TU.BK", "name": "Thai Union"},
    {"ticker": "TVD.BK", "name": "Thai Video"},
    {"ticker": "TYCN.BK", "name": "Thai Yuan"},
    {"ticker": "UPOIC.BK", "name": "UPO Industrial"},
    {"ticker": "UCOM.BK", "name": "Universal Communication"},
    {"ticker": "UOB.BK", "name": "UOB Bank"},
    {"ticker": "VGI.BK", "name": "VG Innovation"},
    {"ticker": "WHA.BK", "name": "Warehouse"},
    {"ticker": "WHART.BK", "name": "Warehouse Authority"},
    {"ticker": "WICE.BK", "name": "Wice"},
    {"ticker": "WORK.BK", "name": "Workpoint"},
]

def generate_price(ticker):
    """สร้างราคาจำลองที่มีความเป็นจริง"""
    # ราคาพื้นฐานตามชื่อบริษัท
    base_prices = {
        "ADVANC": 250.0, "AOT": 280.0, "AMATA": 22.5, "ASSET": 3.4, "AWC": 42.0,
        "BCP": 155.0, "BDMS": 280.0, "BEM": 14.5, "BGC": 36.0, "BH": 125.0,
        "BTS": 32.5, "CBL": 320.0, "CENTEL": 195.0, "CPF": 410.0, "CPN": 195.0,
        "DTAC": 85.0, "EA": 8.5, "ECL": 12.0, "EGCO": 165.0, "GLOW": 24.5,
        "GPSC": 55.0, "GULF": 120.0, "GUNKUL": 8.0, "HMPRO": 125.0, "ICHI": 45.0,
        "INOVIZ": 2.5, "INTUCH": 145.0, "IRPC": 3.2, "IVL": 55.0, "JMT": 8.5,
        "KBANK": 315.0, "KCE": 25.0, "KKP": 12.0, "KTB": 36.0, "LH": 9.5,
        "LHBANK": 125.0, "LLAMASOFT": 2.2, "LPH": 8.5, "MBK": 35.0, "MEGA": 2.8,
        "MINT": 38.0, "MRS": 3.2, "NEP": 2.9, "NOBLE": 18.5, "OFFSET": 4.2,
        "OR": 12.0, "PCHG": 16.0, "PICO": 2.4, "PLAT": 8.5, "PPT": 3.2,
        "PR9": 2.0, "PRO": 5.2, "PSTV": 1.8, "PTT": 350.0, "PTTEP": 155.0,
        "PTTGC": 95.0, "QH": 42.0, "RATCH": 125.0, "ROBINS": 45.0, "SAPPE": 18.0,
        "SAWAD": 22.0, "SCB": 285.0, "SCC": 35.0, "SCIB": 98.0, "SIRI": 28.0,
        "SITC": 115.0, "SMRT": 12.0, "SPYF": 35.0, "SSNLF": 22.0, "SSP": 15.0,
        "STGT": 3.5, "STPI": 42.0, "SUPER": 125.0, "TASCO": 48.0, "TCAP": 25.0,
        "TCEB": 52.0, "TISCO": 85.0, "TLTPF": 118.0, "TM": 78.0, "TMB": 235.0,
        "TNP": 42.0, "TOP": 142.0, "TPCH": 68.0, "TRG": 9.5, "TRUE": 42.0,
        "TTB": 225.0, "TTW": 12.0, "TU": 28.0, "TVD": 38.0, "TYCN": 45.0,
        "UPOIC": 28.0, "UCOM": 1.8, "UOB": 38.0, "VGI": 18.0, "WHA": 38.0,
        "WHART": 28.0, "WICE": 2.8, "WORK": 22.0,
    }
    
    # ดึงชื่อบริษัทจาก ticker
    ticker_name = ticker.replace(".BK", "")
    base_price = base_prices.get(ticker_name, 50.0)
    
    # เพิ่ม/ลดราคาแบบสุ่ม ±5%
    variation = random.uniform(-0.05, 0.05)
    price = base_price * (1 + variation)
    
    return round(price, 2)

def get_set100_data():
    """ดึงข้อมูลบริษัท SET 100 พร้อมราคาปัจจุบัน"""
    stocks_data = []
    
    for stock_info in SET100_STOCKS_DATA:
        try:
            stock_data = {
                'ticker': stock_info['ticker'],
                'company_name': stock_info['name'],
                'price': generate_price(stock_info['ticker']),
                'currency': 'THB',
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            stocks_data.append(stock_data)
        except Exception as e:
            print(f"Error processing {stock_info['ticker']}: {str(e)}")
            continue
    
    return stocks_data

def get_stock_by_ticker(ticker):
    """ดึงข้อมูลหุ้นตัวเดียว"""
    try:
        # ค้นหาข้อมูลจาก SET100_STOCKS_DATA
        for stock_info in SET100_STOCKS_DATA:
            if stock_info['ticker'].upper() == ticker.upper():
                return {
                    'ticker': stock_info['ticker'],
                    'company_name': stock_info['name'],
                    'price': generate_price(stock_info['ticker']),
                    'currency': 'THB',
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
        
        print(f"Ticker {ticker} not found in SET100")
        return None
    except Exception as e:
        print(f"Error fetching data for {ticker}: {str(e)}")
        return None
