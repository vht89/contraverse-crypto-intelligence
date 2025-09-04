# modules/state_manager.py
import os
import json

STATE_FILE = os.path.join("data", "token_states.json")

class StateManager:
    def __init__(self):
        if not os.path.exists("data"):
            os.makedirs("data")

    def load_states(self):
        if os.path.exists(STATE_FILE):
            with open(STATE_FILE, "r") as f:
                return json.load(f)
        return {}

    def save_states(self, states):
        with open(STATE_FILE, "w") as f:
            json.dump(states, f, indent=2)
