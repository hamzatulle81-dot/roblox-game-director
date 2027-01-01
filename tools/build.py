"""Validate and package the skill with Python 3.10+ and the standard library."""
from pathlib import Path
import posixpath
from xml.etree import ElementTree as ET
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "roblox-game-director"
SOURCE = ROOT / "skills" / NAME
VERSION = "4.0.0"
GUIDES = ("direction", "genres", "world", "art", "routes", "feel", "actors",
          "progression", "systems", "engineering", "measure", "playtests", "signature", "prototypes", "interface",
          "timing", "variation", "session", "performance", "lab",
          "research", "frames", "visual-language", "continuity", "interaction-flow", "screen-study")
MODULES = ("Sightlines", "Clearance", "Framing", "Progression",
           "Footing", "RouteScan", "Layout", "Windows", "Lifecycle", "FrameBudget")
FILES = ("SKILL.md", "scripts/screen_study.py", "assets/marsh.json", "agents/openai.yaml",
         *(f"references/{name.lower()}.luau" for name in MODULES),
         *(f"references/{name}.md" for name in GUIDES))
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def sources(folder=SOURCE):
    """Allow only the release manifest. Normalize line endings across platforms."""
    data = {}
    for item in FILES:
        path = folder / item
        if path.resolve() != folder.resolve() / item:
            raise ValueError(f"Refusing linked source {item}")
        text = path.read_text(encoding="utf-8").strip()
        if not text or "\x00" in text:
            raise ValueError(f"Invalid source {item}")
        data[item] = text + "\n"
    return data


def validate(data):
    """The project's frontmatter intentionally uses a fixed release schema."""
    match = re.fullmatch(r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\nmetadata:\n  version: \"([0-9.]+)\"\n---\n\n(.+)",
                         data["SKILL.md"], re.S)
    if not match or match[1] != NAME or len(match[2]) > 1024 or ": " in match[2]:
        raise ValueError("Check the name and single-line description")
    if match[3] != VERSION:
        raise ValueError("Version mismatch")
    if f"${NAME}" not in data["agents/openai.yaml"]:
        raise ValueError("Incorrect Codex invocation")
    seen = set()
    queue = ["SKILL.md"]
    while queue:
        page = queue.pop()
        if page in seen:
            continue
        seen.add(page)
        if not page.endswith(".md"):
            continue
        for _, href in LINK.findall(data[page]):
            dest = posixpath.normpath((Path(page).parent / href).as_posix())
            if dest not in data:
                raise ValueError(f"Unknown skill link {page} -> {href}")
            queue.append(dest)
    missing = set(FILES) - seen - {"agents/openai.yaml"}
    if missing:
        raise ValueError(f"Unreachable files {sorted(missing)}")
    return match[4]


def studio_body(data):
    """Standalone personal-skill text. The optional modules ship as a local model."""
    body = validate(data)
    # The full guides follow immediately. Omit the duplicated routing list.
    body = body.split("## Load only relevant guidance")[0] + "## Combine checks" + body.split("## Combine checks")[1]
    # The single-body host has no attached Python or JSON files.
    pages = [body]
    for name in GUIDES:
        page = data[f"references/{name}.md"]
        if name == "screen-study":
            page = page.split("For a disputed")[0] + (
                "Compare simultaneous controls with reserved action regions in a single coordinate space. "
                "For each viewport subtract insets once. Check clipping, minimum touch size, overlap, contrast "
                "and the full movement corridor. Use DirectorTools.Layout for rectangles and inspect actual input. "
                "An optional offline Python comparison is available in the full skill folder.")
        pages.append(page)
    text = LINK.sub(lambda m: m[1], "\n".join(pages))
    text = text.replace("from the linked sources", "from the local skill's references folder")
    text = text.replace("Load its returned function in a temporary command or test context.",
                        "See Measurement tools for the local model and examples.")
    # Retain fenced examples, headings and tables. Compact prose for the single-body host.
    lines, fenced = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if line or fenced:
            lines.append(line)
    compact = []
    for i, line in enumerate(lines):
        if i and lines[i-1].startswith("## ") and line and not line.startswith(("#", "|", "-", "1.", "`")):
            compact[-1] = "**" + compact[-1][3:] + ".** " + line
        else:
            compact.append(line)
    text = "\n".join(compact) + "\n"
    if len(text.splitlines()) >= 500:
        raise ValueError("Review the size of the Studio body")
    return text


def studio_model(data):
    """Roblox XML model with a folder of inert ModuleScripts, no auto-runner."""
    doc = ET.Element("roblox", version="4")
    for value in ("null", "nil"):
        ET.SubElement(doc, "External").text = value
    folder = ET.SubElement(doc, "Item", {"class": "Folder", "referent": "RBX0"})
    props = ET.SubElement(folder, "Properties")
    ET.SubElement(props, "string", name="Name").text = "DirectorTools"
    for index, module in enumerate(MODULES, 1):
        item = ET.SubElement(folder, "Item", {"class": "ModuleScript", "referent": f"RBX{index}"})
        props = ET.SubElement(item, "Properties")
        ET.SubElement(props, "string", name="Name").text = module
        ET.SubElement(props, "ProtectedString", name="Source").text = data[
            f"references/{module.lower()}.luau"]
    ET.indent(doc)
    return ET.tostring(doc, encoding="utf-8") + b"\n"


def build(dest, folder=SOURCE):
    data = sources(folder)
    studio = studio_body(data)
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    dest.mkdir(exist_ok=True, parents=True)
    archive = dest / f"{NAME}.zip"
    with ZipFile(archive, "w") as bundle:
        for item, content in sorted({**data, "LICENSE": license_text}.items()):
            info = ZipInfo(f"{NAME}/{item}", (2027, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, content.encode("utf-8"), compress_type=ZIP_DEFLATED)
    (dest / "studio.md").write_text(studio, encoding="utf-8", newline="\n")
    (dest / "DirectorTools.rbxmx").write_bytes(studio_model(data))
    return archive


if __name__ == "__main__":
    print(build(ROOT / "dist"))
