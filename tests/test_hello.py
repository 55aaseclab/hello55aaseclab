import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "hello.py"


class GreetingTest(unittest.TestCase):
    def test_default_greeting(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            check=True,
            capture_output=True,
            text=True,
        )

        self.assertEqual(result.stdout, "Hello, 55AA SecLab!\n")
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
