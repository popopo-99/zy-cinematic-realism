"""Static contracts only. Behavioral and video trials live in manual-regression.md."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "zy-cinematic-realism"
REF = SKILL / "references"


def read(path):
    return path.read_text(encoding="utf-8")


def segment(text, name):
    start, end = (f"<!-- {name}:{edge} -->" for edge in ("start", "end"))
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError(f"Missing or ambiguous {name} markers")
    return text.split(start)[1].split(end)[0].strip()


def intervals(prompt, duration):
    if "--" in prompt:
        raise ValueError("Image flags in video")
    cursor = 0
    pairs = re.findall(r"^(?:> )?(\d+)–(\d+) 秒", prompt, re.M)
    for start, stop in pairs:
        if int(start) != cursor or int(stop) <= cursor:
            raise ValueError("Gap, overlap or backwards interval")
        cursor = int(stop)
    if cursor != duration:
        raise ValueError("Incomplete timeline")
    return len(pairs)


class MotionPreview(unittest.TestCase):
    def test_routes(self):
        for path in (SKILL / "SKILL.md", REF / "model-routing.md"):
            source = read(path)
            for target in ("models/midjourney-v9.md", "models/midjourney.md",
                           "motion-director.md", "models/kling-45.md",
                           "first-frame.md", "motion-review.md"):
                self.assertIn(target, source)
                self.assertTrue((REF / target).is_file())
            self.assertNotIn("V8.2 as the default target", source)
        self.assertIn("V8.2 Edit Model", read(REF / "models/midjourney-v9.md"))
        self.assertIn("--v 8.2", read(REF / "models/midjourney.md"))

    def test_nocturne(self):
        for path, ratio, length, beats in (
                ("docs/v3-motion.md", "16:9", 45, 5),
                ("docs/examples/v3-motion/README.md", "9:16", 15, 4)):
            with self.subTest(path=path):
                text = read(ROOT / path)
                self.assertIn(f"--ar {ratio} --v 9", segment(text, "still"))
                video = segment(text, "motion")
                self.assertEqual(intervals(video, length), beats)
                self.assertIn("胸前完整覆盖", video)
                if length == 15:
                    for phrase in ("一镜到底", "无声", "不透明高领"):
                        self.assertIn(phrase, video)
                    self.assertLess(video.index("压上窗框"), video.index("滚转"))

    def test_invalid_timeline(self):
        for bad in ("1–5 秒", "0–4 秒\n3–5 秒", "0–2 秒\n3–5 秒",
                    "0–0 秒\n0–5 秒", "0–4 秒", "0–5 秒 --raw"):
            with self.subTest(prompt=bad), self.assertRaises(ValueError):
                intervals(bad, 5)

    def test_adapter_links(self):
        for path in (REF / "motion-director.md", REF / "models/kling-45.md",
                     REF / "models/midjourney-v9.md", REF / "first-frame.md",
                     REF / "motion-review.md", ROOT / "docs/examples/v3-motion/README.md"):
            for href in re.findall(r"\]\(([^)]+\.md)\)", read(path)):
                if "://" not in href:
                    self.assertTrue((path.parent / href).is_file(), href)

    def test_endpoint_evidence(self):
        models = REF / "models"
        profiles = json.loads(read(models / "registry.json"))["profiles"]
        kling = next(p for p in profiles if p["id"] == "kling45")
        self.assertEqual(kling["limit_basis"], "reported_ceiling")
        self.assertEqual(set(kling["verify_in_client"]),
                         {"frame_inputs", "duration", "resolution", "audio"})
        for field in ("endpoint_guide", "review_guide"):
            guide = kling[field]
            self.assertIn(guide, read(models / kling["adapter"]))
            self.assertTrue((models / guide).is_file())

    def test_manual_fixtures(self):
        text = read(SKILL / "tests/manual-regression.md")
        self.assertEqual(re.findall(r"^\| M(\d+) \|", text, re.M),
                         [f"{n:02d}" for n in range(1, 29)])

    def test_public_version(self):
        self.assertIn("Public edition: 《造梦师 v3.0.0", read(SKILL / "SKILL.md"))
        self.assertNotIn("Development preview:", read(SKILL / "SKILL.md"))
        self.assertIn('display_name: "造梦师 · Dream Director 3.0"', read(SKILL / "agents/openai.yaml"))
        for path in ("README.md", "README_EN.md", "docs/getting-started.md", "docs/getting-started_EN.md"):
            self.assertIn("releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)", read(ROOT / path))
            self.assertNotIn("beta/downloads/", read(ROOT / path))
        self.assertIn("DreamDirector-3.0-Beta3.zip)", read(ROOT / "docs/beta.md"))
        self.assertIn("DreamDirector-3.0-Beta2.zip)", read(ROOT / "docs/beta.md"))
        self.assertIn("DreamDirector-3.0-Beta1.zip)", read(ROOT / "docs/beta.md"))


if __name__ == "__main__":
    unittest.main()
