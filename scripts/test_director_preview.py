"""Static checks for the development preview. No generation API required."""
import json
import re
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "zy-cinematic-realism"
REF = SKILL / "references"
MODELS = REF / "models"


def read(p):
    return p.read_text(encoding="utf-8")


class DirectorPreview(unittest.TestCase):
    def test_registry(self):
        records = json.loads(read(MODELS / "registry.json"))["profiles"]
        ids = {p["id"]: p for p in records}
        self.assertEqual(len(ids), len(records))
        self.assertEqual(ids["kling45"]["max_seconds"], 45)
        self.assertEqual(ids["kling45"]["task"], "motion")
        routed = set(re.findall(r"models/([\w-]+\.md)", read(REF / "model-routing.md")))
        self.assertEqual(routed, {p["adapter"] for p in records})
        for p in records:
            with self.subTest(profile=p["id"]):
                date.fromisoformat(p["adapter_checked"])
                body = read(MODELS / p["adapter"])
                self.assertIn(p["source"], body)
                self.assertIn(p["adapter_checked"], body)

    def test_guides(self):
        entry = read(SKILL / "SKILL.md")
        for name in ("creative-exploration.md", "dream-critic.md", "film-language.md"):
            self.assertIn("references/" + name, entry)
            for path in re.findall(r"\]\(([^)]+\.md)\)", read(REF / name)):
                self.assertTrue((REF / path).is_file(), path)

    def test_review_example(self):
        case = read(ROOT / "docs/v3-motion.md")
        for cue in ("提前预告", "跟随薇拉", "延迟揭示", "假设", "待验证"):
            self.assertIn(cue, case)


if __name__ == "__main__":
    unittest.main()
