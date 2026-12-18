"""Thread-safe bounded history of simulated equipment readings."""
from collections import deque
from datetime import datetime, timezone
from random import Random
from threading import Lock


class Telemetry:
    def __init__(self, capacity=120):
        self.samples = deque(maxlen=capacity)
        self.lock = Lock()
        self.rng = Random(42)
        self.sequence = 0

    def tick(self):
        with self.lock:
            self.sequence += 1
            elevated = self.sequence % 30 in range(22, 27)
            item = {"sequence": self.sequence, "time": datetime.now(timezone.utc).isoformat(),
                    "temperature": round(self.rng.gauss(58 + 20 * elevated, 2), 2),
                    "vibration": round(max(0, self.rng.gauss(2.3 + 2.8 * elevated, .2)), 2)}
            item["flag"] = item["temperature"] >= 75 or item["vibration"] >= 4.5
            self.samples.append(item)
            return item.copy()

    def history(self):
        with self.lock:
            return [item.copy() for item in self.samples]
