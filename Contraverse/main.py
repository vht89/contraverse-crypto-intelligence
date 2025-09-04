# main.py
from modules.api_manager import APIManager
from modules.watcher import Watcher

if __name__ == "__main__":
    print("🚀 Contraverse initialized. Starting watcher...")
    api_manager = APIManager()
    watcher = Watcher(api_manager, interval_hours=4)
    watcher.run()
