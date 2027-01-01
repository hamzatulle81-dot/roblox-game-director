"""Offline packaging and failure-path tests. Run from the repository root."""
import tempfile
import unittest
import zipfile
from pathlib import Path

from tools.build import FILES, NAME, build, sources, studio_body, validate


class DistributionTest(unittest.TestCase):
    def test_extract_and_rebuild(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = build(root / "first")
            with zipfile.ZipFile(first) as bundle:
                self.assertIsNone(bundle.testzip())
                self.assertEqual(set(bundle.namelist()),
                                 {f"{NAME}/{n}" for n in (*FILES, "LICENSE")})
                bundle.extractall(root)
            (root / NAME / "personal.rbxlx").write_bytes(b"private")
            second = build(root / "second", root / NAME)
            self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_no_dangling_links_in_studio(self):
        body = studio_body(sources())
        self.assertTrue(body.startswith("# Roblox Game Director"))
        self.assertNotIn("](references/", body)
        self.assertNotIn("](sightlines.luau)", body)
        self.assertEqual(body.count(sources()["references/sightlines.luau"]), 1)

    def test_unreachable_guide_is_rejected(self):
        data = sources()
        data["SKILL.md"] = data["SKILL.md"].replace("genres.md", "world.md")
        with self.assertRaisesRegex(ValueError, "Unreachable"):
            validate(data)

    def test_missing_helper_is_rejected(self):
        data = sources()
        del data["references/sightlines.luau"]
        with self.assertRaisesRegex(ValueError, "Unknown skill link"):
            validate(data)

    def test_wrong_command_is_rejected(self):
        data = sources()
        data["agents/openai.yaml"] = data["agents/openai.yaml"].replace(NAME, "other")
        with self.assertRaisesRegex(ValueError, "invocation"):
            validate(data)


if __name__ == "__main__":
    unittest.main()
