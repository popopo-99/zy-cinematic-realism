"""Check distribution and test isolation. These tests do not grade model replies."""
import hashlib
from pathlib import Path, PurePosixPath
import re
import tempfile
import unittest
import zipfile

import build_release

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "zy-cinematic-realism"
SKILL = ROOT / PACKAGE
CURRENT = ROOT / "downloads/zy-cinematic-realism-v3.0.0.zip"
PRIVATE = re.compile(r"chatgpt\.com/library\?|libfile_[a-f0-9]{16,}|sediment://|/workspace/scratch/|kling_\d{8}_作品_")


def text(path):
    return path.read_text(encoding="utf-8")


class ReleaseDelivery(unittest.TestCase):
    def test_clean_install(self):
        with zipfile.ZipFile(CURRENT) as archive, tempfile.TemporaryDirectory() as tmp:
            for name in archive.namelist():
                path = PurePosixPath(name)
                self.assertEqual(path.parts[0], PACKAGE)
                self.assertNotIn("..", path.parts)
                self.assertNotIn("\\", name)
                self.assertNotIn("__pycache__", path.parts)
            archive.extractall(tmp)
            dest = Path(tmp) / PACKAGE
            entry = text(dest / "SKILL.md")
            self.assertIn("name: " + PACKAGE, entry.split("---", 2)[1])
            self.assertIn("Public edition: 《造梦师 v3.0.0", entry)
            self.assertNotIn("Development preview:", entry)
            self.assertIn('display_name: "造梦师 · Dream Director 3.0"', text(dest / "agents/openai.yaml"))
            for target in ("first-frame.md", "motion-cases.md", "motion-director.md", "motion-review.md",
                           "continuity-cards.md", "models/kling-45.md"):
                self.assertTrue((dest / "references" / target).is_file(), target)

    def test_public_bundle_excludes_private_records(self):
        with zipfile.ZipFile(CURRENT) as archive:
            for entry in archive.namelist():
                self.assertNotIn("/trial/", entry)
                self.assertNotIn(PurePosixPath(entry).suffix.lower(), {".mp4", ".mov", ".webm"})
                if entry.endswith((".md", ".yaml", ".txt", ".json")):
                    self.assertNotRegex(archive.read(entry).decode("utf-8"), PRIVATE, entry)
        for doc in ("docs/beta.md", "docs/beta3-cases.md", "docs/v3-motion.md"):
            self.assertNotRegex(text(ROOT / doc), PRIVATE)

    def test_rollback_packages(self):
        for number in (1, 2, 3):
            target = CURRENT.with_name(f"DreamDirector-3.0-Beta{number}.zip")
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            self.assertEqual(text(target.with_suffix(".zip.sha256")), f"{digest}  {target.name}\n")
            with zipfile.ZipFile(target) as archive:
                self.assertIsNone(archive.testzip())
                self.assertIn(f"Development preview: v3.0.0-beta.{number}",
                              archive.read(PACKAGE + "/SKILL.md").decode("utf-8"))

    def test_ci_verifies_current_distribution(self):
        ci = text(ROOT / ".github/workflows/validate.yml")
        self.assertIn("--verify-download downloads/" + CURRENT.name, ci)
        self.assertIn("unittest discover", ci)
        self.assertIn(CURRENT.name + ".sha256", text(ROOT / "RELEASE_NOTES.md"))
        self.assertIn("DreamDirector-3.0-Beta3.zip.sha256", text(ROOT / "docs/beta.md"))

    def test_reject_wrong_checksum_and_mismatched_contents(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / CURRENT.name
            with zipfile.ZipFile(copy, "w") as out:
                out.writestr(PACKAGE + "/SKILL.md", "incomplete")
            sidecar = copy.with_suffix(".zip.sha256")
            sidecar.write_text("wrong\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "checksum"):
                build_release.verify_download(CURRENT, copy)
            digest = hashlib.sha256(copy.read_bytes()).hexdigest()
            sidecar.write_text(f"{digest}  {copy.name}\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "file list"):
                build_release.verify_download(CURRENT, copy)

    def test_reject_stale_entry_even_with_updated_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / CURRENT.name
            with zipfile.ZipFile(CURRENT) as src, zipfile.ZipFile(copy, "w") as out:
                for name in src.namelist():
                    data = b"old" if name == PACKAGE + "/SKILL.md" else src.read(name)
                    out.writestr(name, data)
            digest = hashlib.sha256(copy.read_bytes()).hexdigest()
            copy.with_suffix(".zip.sha256").write_text(f"{digest}  {copy.name}\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "content differs"):
                build_release.verify_download(CURRENT, copy)

    def test_fixture_quality_and_navigation(self):
        suite = text(SKILL / "tests/manual-regression.md")
        rows = [row for row in suite.splitlines() if re.match(r"^\| M\d\d ", row)]
        for row in rows:
            fields = [v.strip() for v in row.strip("|").split("|")]
            self.assertEqual(len(fields), 3, row)
            self.assertTrue(all(fields))
        doc = text(ROOT / "docs/beta3-cases.md")
        self.assertEqual(re.findall(r"^## (\d\d)　", doc, re.M),
                         [f"{idx:02d}" for idx in range(1, 8)])
        self.assertIn("beta3-cases.md", text(ROOT / "docs/beta.md"))
        for path in ("README.md", "README_EN.md", "docs/getting-started.md",
                     "docs/getting-started_EN.md", "docs/beta3-cases.md", "RELEASE_NOTES.md"):
            self.assertIn("references/motion-cases.md", text(ROOT / path))

    def test_stable_casebook(self):
        book = text(SKILL / "references/motion-cases.md")
        chapters = re.split(r"^## [0-9]{2}　", book, flags=re.M)[1:]
        expected = ["白鸽", "台球", "第七号夜曲", "查无此人", "流星的由来", "目送", "共呼吸"]
        self.assertEqual(len(chapters), len(expected))
        for title, chapter in zip(expected, chapters):
            self.assertTrue(chapter.startswith(f"《{title}》"))
            for label in ("目标", "样片", "改写", "取舍"):
                self.assertEqual(chapter.count(f"**{label}**"), 1, title)
            self.assertRegex(chapter, r"(?m)^> .+")
        self.assertIn("原生无缝尚未验证", chapters[1])
        self.assertIn("失败反例", chapters[5])
        self.assertIn("不上高清", chapters[5])
        self.assertIn("静音播放", chapters[6])
        anchors = re.findall(r'<a id="([^"]+)">', book)
        self.assertEqual(len(set(anchors)), 7)
        self.assertEqual(anchors, re.findall(r"\]\(#([^)]+)\)", book))
        self.assertIn("](references/motion-cases.md)", text(SKILL / "SKILL.md"))

    def test_release_links(self):
        prefix = "https://github.com/popopo-99/zy-cinematic-realism/"
        for path in ("README.md", "README_EN.md", "RELEASE_NOTES.md",
                     "docs/getting-started.md", "docs/getting-started_EN.md"):
            body = text(ROOT / path).split("\n---\n", 1)[0]
            self.assertNotRegex(body, PRIVATE)
            for suffix in ("", ".sha256"):
                url = f"{prefix}releases/download/v3.0.0/{CURRENT.name}{suffix}"
                self.assertIn("](" + url + ")", body)
            for target in re.findall(re.escape(prefix) + r"blob/v3\.0\.0/([^)#]+)", body):
                self.assertTrue((ROOT / target).is_file(), target)

    def test_release_is_gated(self):
        workflow = text(ROOT / ".github/workflows/validate.yml")
        checks, publish = workflow.split("\n  release:\n")
        self.assertNotIn("contents: write", checks)
        for rule in ("needs: static-and-package", "github.event_name == 'push'",
                     "github.ref == 'refs/heads/main'", "github.repository == 'popopo-99/zy-cinematic-realism'",
                     "github.event.head_commit.message", "gh release create v3.0.0",
                     '--target "$GITHUB_SHA"', "persist-credentials: false"):
            self.assertIn(rule, publish)
        self.assertLess(publish.index("sha256sum -c"), publish.index("gh release create"))
        self.assertNotIn("--prerelease", publish)

    def test_motion_route_edges(self):
        edges = {
            "reference-role-router.md": ["first-frame.md"],
            "dream-decode.md": ["motion-director.md"],
            "motion-director.md": ["motion-cases.md", "continuity-cards.md", "first-frame.md", "dream-decode.md"],
            "prompt-compiler.md": ["continuity-cards.md"],
            "dream-critic.md": ["motion-review.md"],
            "motion-review.md": ["motion-cases.md", "project-handoff.md", "first-frame.md"],
            "models/kling-45.md": ["../first-frame.md", "../motion-review.md"],
        }
        for name, targets in edges.items():
            src = SKILL / "references" / name
            for target in targets:
                with self.subTest(source=name, target=target):
                    self.assertIn("](" + target + ")", text(src))
                    self.assertTrue((src.parent / target).is_file())


if __name__ == "__main__":
    unittest.main()
