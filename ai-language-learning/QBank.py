import json
import random
from pathlib import Path

BASE_DIR = Path(__file__).parent
PROMPTS_PATH = BASE_DIR / "prompts.json"
STATE_PATH = BASE_DIR / "state.json"


class QBank:
    def __init__(self, prompts_path=PROMPTS_PATH, state_path=STATE_PATH):
        self.prompts_path = Path(prompts_path)
        self.state_path = Path(state_path)
        with open(self.prompts_path) as f:
            self.prompts = json.load(f)

    def _load_state(self):
        if self.state_path.exists():
            with open(self.state_path) as f:
                return json.load(f)
        return {"used_ids": []}

    def _save_state(self, state):
        with open(self.state_path, "w") as f:
            json.dump(state, f, indent=2)

    def next_prompt(self):
        """Pick a prompt not yet used this cycle; reshuffle once exhausted."""
        state = self._load_state()
        used = set(state.get("used_ids", []))
        available = [p for p in self.prompts if p["id"] not in used]

        if not available:
            used = set()
            available = self.prompts

        chosen = random.choice(available)
        used.add(chosen["id"])
        state["used_ids"] = sorted(used)
        self._save_state(state)
        return chosen


if __name__ == "__main__":
    bank = QBank()
    print(bank.next_prompt())
