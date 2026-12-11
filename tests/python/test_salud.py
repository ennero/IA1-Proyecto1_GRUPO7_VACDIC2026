import json
import os
import unittest
from urllib.request import urlopen


class SaludTest(unittest.TestCase):
    def test_health(self):
        port = os.environ.get("PORT", "5000")
        with urlopen(f"http://127.0.0.1:{port}/health", timeout=2) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.load(response), {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
