# modules/state_machine.py

class StateMachine:
    def __init__(self):
        pass

    def evaluate(self, token_data):
        """
        token_data = {
          "market_dynamics": {...},
          "investor_behavior": {...},
          "fundamental_event": {...},
          "timeframe": {...},
          "trajectory": {...}
        }
        """
        state = {}

        # Market Dynamics
        if token_data["market_dynamics"]["volume_now"] < 0.5 * token_data["market_dynamics"]["volume_avg"]:
            state["market_dynamics"] = "forgotten"
        elif token_data["market_dynamics"]["volume_now"] > 2.0 * token_data["market_dynamics"]["volume_avg"]:
            state["market_dynamics"] = "wake_up"
        else:
            state["market_dynamics"] = "neutral"

        # Investor Behavior
        sentiment = token_data["investor_behavior"]["sentiment_score"]
        if sentiment < -0.5:
            state["investor_behavior"] = "bearish"
        elif sentiment > 0.5:
            state["investor_behavior"] = "bullish"
        else:
            state["investor_behavior"] = "neutral"

        # Fundamental Event
        state["fundamental_event"] = "active" if token_data["fundamental_event"]["active"] else "dead"

        # Timeframe (placeholder)
        state["timeframe"] = token_data["timeframe"]

        # Trajectory (quỹ đạo chuyển pha)
        prev_state = token_data["trajectory"].get("last_state")
        if prev_state == "forgotten" and state["market_dynamics"] == "wake_up":
            state["trajectory"] = "awakening"
        else:
            state["trajectory"] = "stable"

        return state
