# modules/api_manager.py
import os
import json
from dotenv import load_dotenv
import ccxt

CONFIG_PATH = os.path.join("config", "api_keys.json")

class APIManager:
    def __init__(self):
        load_dotenv()
        self.keys = self.load_keys()
        self.clients = {}

    def load_keys(self):
        if os.path.exists(CONFIG_PATH):
            with open(CONFIG_PATH, "r") as f:
                return json.load(f)
        return {}

    def get_binance_client(self):
        if "binance" not in self.clients:
            key = self.keys.get("binance", {}).get("key", "")
            secret = self.keys.get("binance", {}).get("secret", "")
            self.clients["binance"] = ccxt.binance({
                "apiKey": key,
                "secret": secret,
                "enableRateLimit": True,
            })
        return self.clients["binance"]
