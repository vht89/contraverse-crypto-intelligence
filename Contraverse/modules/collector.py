# modules/collector.py
import time
import pandas as pd

class DataCollector:
    def __init__(self, api_manager):
        self.api_manager = api_manager
        self.binance = self.api_manager.get_binance_client()

    def fetch_volume(self, symbol, timeframe="4h", lookback=20):
        ohlcv = self.binance.fetch_ohlcv(symbol, timeframe, limit=lookback)
        df = pd.DataFrame(ohlcv, columns=["ts","open","high","low","close","vol"])
        return df

    def fetch_orderbook(self, symbol, depth=20):
        return self.binance.fetch_order_book(symbol, limit=depth)

    def fetch_sentiment(self, symbol):
        # TODO: hook với API ngoài (Twitter, Santiment, LunarCrush...)
        return {"sentiment_score": 0.0, "mentions": 0}

    def fetch_fundamentals(self, symbol):
        # TODO: hook với Coingecko / Messari / DefiLlama
        return {"active": True, "category": "Layer1"}
