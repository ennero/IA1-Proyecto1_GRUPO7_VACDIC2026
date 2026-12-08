import json
import unittest
from urllib.request import urlopen


class SaludTest(unittest.TestCase):
    def test_health(self):
        with urlopen("http://127.0.0.1:5000/health", timeout=2) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.load(response), {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
