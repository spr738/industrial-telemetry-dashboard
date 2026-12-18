import unittest
from telemetry.stream import Telemetry


class StreamTests(unittest.TestCase):
    def test_bounded_history(self):
        s = Telemetry(3)
        for _ in range(5):
            s.tick()
        self.assertEqual([x["sequence"] for x in s.history()], [3, 4, 5])

    def test_alert_interval(self):
        s = Telemetry()
        for _ in range(22):
            last = s.tick()
        self.assertTrue(last["flag"])

    def test_history_is_copied(self):
        s = Telemetry()
        s.tick()
        s.history()[0]["sequence"] = 99
        self.assertEqual(s.history()[0]["sequence"], 1)
