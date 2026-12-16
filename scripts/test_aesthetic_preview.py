"""Run from the checkout with unittest discovery under scripts."""
import tempfile
import unittest
from pathlib import Path

try:
    import PIL
except ImportError:
    PIL = None
else:
    from PIL import Image
    from aesthetic_proof import proof

ROOT = Path(__file__).resolve().parents[1] / "zy-cinematic-realism"


class Routing(unittest.TestCase):
    def test_entry_points(self):
        for path in ("SKILL.md", "references/dream-critic.md", "references/creative-exploration.md"):
            self.assertIn("aesthetic-direction.md", (ROOT / path).read_text(encoding="utf-8"))
        self.assertTrue((ROOT / "references/aesthetic-direction.md").is_file())


@unittest.skipUnless(PIL, "Optional visual proof requires Pillow")
class Proof(unittest.TestCase):
    def test_limits(self):
        for paths in ([], ["x"] * 13):
            with self.assertRaises(ValueError):
                proof(paths)

    def test_order_and_gray(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = [Path(tmp) / (color + ".png") for color in ("red", "blue")]
            for path in paths:
                Image.new("RGB", (640, 360), path.stem).save(path)
            panel = proof(paths)
            self.assertEqual(panel.size, (960, 388))
            self.assertEqual(panel.getpixel((160, 118)), (255, 0, 0))
            self.assertEqual(panel.getpixel((160, 298)), (0, 0, 255))
            for x in (480, 800):
                self.assertEqual(len(set(panel.getpixel((x, 118)))), 1)

    def test_portrait_and_alpha(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "frame.png"
            Image.new("RGBA", (180, 360), (255, 0, 0, 0)).save(path)
            panel = proof([path])
            self.assertEqual(panel.getpixel((160, 118)), (128, 128, 128))
            self.assertEqual(panel.getpixel((10, 118)), (36, 36, 36))
