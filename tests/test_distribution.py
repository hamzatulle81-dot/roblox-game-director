"""Offline packaging and failure-path tests. Run from the repository root."""
import tempfile
import unittest
import zipfile
from pathlib import Path

from xml.etree import ElementTree as ET

from tools.build import FILES, GUIDES, MODULES, NAME, VERSION, build, sources, studio_body, studio_model, validate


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
        self.assertLess(len(body.splitlines()), 500)
        for name in GUIDES:
            heading = sources()[f"references/{name}.md"].splitlines()[0]
            self.assertIn(heading, body)

    def test_model_contains_exact_sources_without_executable_scripts(self):
        data = sources()
        root = ET.fromstring(studio_model(data))
        items = list(root.iter("Item"))
        self.assertEqual([n.attrib["class"] for n in items],
                         ["Folder"] + ["ModuleScript"] * len(MODULES))
        self.assertEqual(items[0].findtext("./Properties/string"), "DirectorTools")
        self.assertEqual(len(set(i.attrib["referent"] for i in items)), len(items))
        for item, name in zip(items[1:], MODULES):
            self.assertEqual(item.findtext("./Properties/string"), name)
            self.assertEqual(item.findtext("./Properties/ProtectedString"),
                             data[f"references/{name.lower()}.luau"])

    def test_version_mismatch(self):
        data = sources()
        data["SKILL.md"] = data["SKILL.md"].replace(VERSION, "0.0.0")
        with self.assertRaisesRegex(ValueError, "Version mismatch"):
            validate(data)

    def test_no_local_paths_or_publishing_links(self):
        files = sources()
        files["Studio"] = studio_body(files)
        for item, content in files.items():
            for forbidden in ("C:\\Users\\", "/Users/", "/home/", "releases/latest/download"):
                self.assertNotIn(forbidden, content, item)

    def test_wrapped_markdown_examples(self):
        data = sources()
        body = studio_body(data)
        self.assertEqual(body.count("```luau"), 6)
        self.assertEqual(body.count("```"), 12)
        for name in MODULES:
            self.assertIn("DirectorTools", body)
            self.assertIn("." + name + ")", body)

    def test_rebuilds_preserve_model_and_studio(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = build(root / "first")
            with zipfile.ZipFile(archive) as bundle:
                bundle.extractall(root)
            build(root / "second", root / NAME)
            for output in ("DirectorTools.rbxmx", "studio.md"):
                self.assertEqual((root / "first" / output).read_bytes(),
                                 (root / "second" / output).read_bytes())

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
