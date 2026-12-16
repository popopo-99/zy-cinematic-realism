"""Run with python scripts/test_motion_preview.py from a checkout."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "zy-cinematic-realism"
REF = SKILL / "references"


def read(path):
    return path.read_text(encoding="utf-8")


class MotionPreview(unittest.TestCase):
    def test_routes(self):
        for path in (SKILL / "SKILL.md", REF / "model-routing.md"):
            source = read(path)
            for target in ("models/midjourney-v9.md", "models/midjourney.md",
                           "motion-director.md", "models/kling-45.md"):
                self.assertIn(target, source)
                self.assertTrue((REF / target).is_file())
            self.assertNotIn("V8.2 as the default target", source)
        self.assertIn("V8.2 Edit Model", read(REF / "models/midjourney-v9.md"))
        self.assertIn("--v 8.2", read(REF / "models/midjourney.md"))

    def test_nocturne(self):
        still, video = read(ROOT / "docs/v3-motion.md").split("## 第二步")
        self.assertIn("--ar 16:9 --v 9", still)
        video = video.split("## 第三步", 1)[0]
        self.assertNotIn("--", video)
        cursor = 0
        for start, stop in re.findall(r"> (\d+)–(\d+) 秒", video):
            self.assertEqual(int(start), cursor)
            self.assertGreater(int(stop), cursor)
            cursor = int(stop)
        self.assertEqual(cursor, 45)

    def test_adapter_links(self):
        for path in (REF / "motion-director.md", REF / "models/kling-45.md",
                     REF / "models/midjourney-v9.md"):
            for href in re.findall(r"\]\(([^)]+\.md)\)", read(path)):
                self.assertTrue((path.parent / href).is_file(), href)


if __name__ == "__main__":
    unittest.main()
