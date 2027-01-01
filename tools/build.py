"""Validate and package the skill with Python 3.10+ and the standard library."""
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "roblox-game-director"
SOURCE = ROOT / "skills" / NAME
GUIDES = ("genres", "world", "feel", "systems", "playtests")
FILES = ("SKILL.md", "agents/openai.yaml", "references/sightlines.luau",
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
    """The project's frontmatter intentionally uses two unquoted, single-line fields."""
    match = re.fullmatch(r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n\n(.+)",
                         data["SKILL.md"], re.S)
    if not match or match[1] != NAME or len(match[2]) > 1024 or ": " in match[2]:
        raise ValueError("Check the name and single-line description")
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
            dest = (Path(page).parent / href).as_posix()
            if dest not in data:
                raise ValueError(f"Unknown skill link {page} -> {href}")
            queue.append(dest)
    missing = set(FILES) - seen - {"agents/openai.yaml"}
    if missing:
        raise ValueError(f"Unreachable files {sorted(missing)}")
    return match[3]


def studio_body(data):
    """Inline guides for Studio Assistant, which accepts one Markdown body."""
    body = validate(data)
    pages = [body.replace("Read only what changes the job", "Guide index")]
    pages.extend(data[f"references/{name}.md"] for name in GUIDES)
    plain = LINK.sub(lambda m: m[1], "\n".join(pages))
    return (plain + "\n## Sightline helper\n\n```luau\n"
            + data["references/sightlines.luau"] + "```\n")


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
    return archive


if __name__ == "__main__":
    print(build(ROOT / "dist"))
