# modules/watcher.py
import time
from modules.collector import DataCollector
from modules.state_machine import StateMachine
from modules.state_manager import StateManager

class Watcher:
    def __init__(self, api_manager, interval_hours=4):
        self.collector = DataCollector(api_manager)
        self.state_machine = StateMachine()
        self.state_manager = StateManager()
        self.interval = interval_hours * 3600

    def run(self):
        while True:
            print("🔄 Running Contraverse cycle...")
            self.cycle()
            print(f"⏳ Sleeping {self.interval/3600}h...")
            time.sleep(self.interval)

    def cycle(self):
        states = self.state_manager.load_states()
        symbols = ["BTC/USDT", "ETH/USDT"]  # TODO: fetch từ Binance

        for sym in symbols:
            df = self.collector.fetch_volume(sym, "4h")
            vol_now = df["vol"].iloc[-1]
            vol_avg = df["vol"].iloc[:-1].mean()

            token_data = {
                "market_dynamics": {"volume_now": vol_now, "volume_avg": vol_avg},
                "investor_behavior": {"sentiment_score": 0.0},  # placeholder
                "fundamental_event": {"active": True},
                "timeframe": {"frame": "4h"},
                "trajectory": {"last_state": states.get(sym, {}).get("trajectory")}
            }

            state = self.state_machine.evaluate(token_data)
            states[sym] = state
            print(f"⭐ {sym}: {state}")

        self.state_manager.save_states(states)
