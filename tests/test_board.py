import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_board import check

EXAMPLE = ROOT / "examples" / "last-shift.json"


class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        self.shots = self.board["shots"]

    def reject(self, msg):
        with self.assertRaisesRegex(ValueError, msg):
            check(self.board)

    def test_example_cli(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/check_board.py"),
                                 str(EXAMPLE)], capture_output=True, text=True, check=True)
        self.assertIn("12000 ms", result.stdout)

    def test_gap(self):
        self.shots[1]["start_ms"] += 1
        self.reject("expected 3000")

    def test_overlap(self):
        self.shots[1]["start_ms"] -= 1
        self.reject("expected 3000")

    def test_duplicate(self):
        self.shots[1]["id"] = self.shots[0]["id"]
        self.reject("duplicate")

    def test_wrong_hand(self):
        self.shots[-1]["in"]["key"] = "梅左手"
        self.reject("cut mismatch key")

    def test_axis_teleport(self):
        self.shots[1]["in"]["axis"] = "北"
        self.reject("cut mismatch axis")

    def test_unexplained_change(self):
        del self.shots[-1]["change"]
        self.reject("explain")

    def test_missing_tracked_prop(self):
        del self.shots[-1]["out"]["key"]
        self.reject("state keys")

    def test_short_timeline(self):
        self.board["target_ms"] += 1
        self.reject("timeline ends")

    def test_same_voice_overlaps(self):
        self.board["audio"].append(dict(self.board["audio"][2], start_ms=7000))
        self.reject("overlapping")

    def test_audio_overrun(self):
        self.board["audio"][0]["end_ms"] += 1
        self.reject("invalid millisecond")

    def test_reject_bool(self):
        self.shots[0]["start_ms"] = False
        self.reject("invalid millisecond")

    def test_boundary_and_out_of_order(self):
        self.board["audio"].append(dict(self.board["audio"][2], start_ms=3300, end_ms=4100))
        check(self.board)


if __name__ == "__main__":
    unittest.main()
