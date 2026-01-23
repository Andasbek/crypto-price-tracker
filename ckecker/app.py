import time
from datetime import datetime
import requests
from pymongo import MongoClient



# client = MongoClient("mongodb://localhost:27017")
client = MongoClient("mongodb://root:example@mymongo:27017")
db = client['crypto_database']
collection = db['btc_usdt_prices']

def get_binance_price():
    url = "https://api.binance.com/api/v3/ticker/price"
    params = {"symbol": "BTCUSDT"}
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data['price']
    except Exception as e:
        print(f"Error fetching price: {e}")
        return None

def save_price(price):
    if price is None:
        return
    
    timestamp = datetime.now().isoformat()
    price_data = {
        "symbol": "BTCUSDT",
        "price": price,
        "timestamp": timestamp
    }
    print(f"Price of BTC/USDT: {price} at {timestamp}")
    collection.insert_one(price_data)

def main():
    while True:
        price = get_binance_price()
        save_price(price)
        time.sleep(5)

if __name__ == "__main__":
    main()
