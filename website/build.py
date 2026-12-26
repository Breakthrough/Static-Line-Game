"""Build the Static Line website using only the public checkout."""

import json
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

from render_site import build_web_fonts, credit_text, press_facts, render_pages


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "_site"


def build(output):
    site = json.loads((HERE / "site.json").read_text(encoding="ascii"))
    version = site["version"]
    base = site["site_url"].rstrip("/")
    if not base.startswith("https://"):
        raise ValueError("An HTTPS site URL is required.")
    if any(set(row) != {"label", "title", "detail"} for row in site["credits"]):
        raise ValueError("Unexpected credit fields.")

    shutil.copytree(HERE / "assets", output / "assets", ignore=shutil.ignore_patterns("*.ttf"))
    build_web_fonts(HERE / "assets/fonts", output / "assets/fonts")
    shutil.copyfile(HERE / "favicon.ico", output / "favicon.ico")
    (output / ".nojekyll").touch()
    video = output / "assets/video"
    names = ["teaser"] + [film["slug"] for film in site["films"]]
    if {p.name for p in video.iterdir()} != {name + suffix for name in names for suffix in (".mp4", ".vtt")}:
        raise ValueError("Expected the public teaser, the listed films and their captions only.")
    for name in names:
        with (video / f"{name}.mp4").open("rb") as stream:
            if stream.read(8)[4:] != b"ftyp":
                raise ValueError(f"Expected the full MP4 of {name}.")

    press = output / "assets/press/StaticLine-PressKit.zip"
    press.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(press, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("FACT_SHEET.txt", press_facts(site, version).encode("ascii"))
        archive.writestr("CREDITS.txt", credit_text(site["credits"]).encode("ascii"))
        for path in sorted((HERE / "press").rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(HERE / "press").as_posix())

    render_pages(output, site, version, base, True)
    errors = check_site(output, site)
    if errors:
        raise ValueError("\n".join(errors))


def check_site(output, site):
    from html import unescape
    from html.parser import HTMLParser
    from urllib.parse import urlsplit

    errors = []
    pages = {}
    links = []
    old_brand = re.compile(r"half-life(?! (?:2|universe)\b)|\bmod\b", re.I)
    with zipfile.ZipFile(output / "assets/press/StaticLine-PressKit.zip") as kit:
        if old_brand.search(kit.read("FACT_SHEET.txt").decode("ascii")):
            errors.append("Outdated branding in press fact sheet.")

    class Links(HTMLParser):
        def handle_starttag(self, tag, attrs):
            attr = dict(attrs)
            if attr.get("id"):
                pages[path].add(attr["id"])
            for key in ("href", "src", "poster", "action"):
                if attr.get(key):
                    links.append((path, attr[key]))
            for candidate in attr.get("srcset", "").split(","):
                if candidate.strip():
                    links.append((path, candidate.split()[0]))

    for path in output.rglob("*.html"):
        pages[path] = set()
        raw = path.read_text(encoding="ascii")
        Links().feed(raw)
        if old_brand.search(unescape(raw)):
            errors.append(f"Outdated branding in {path.relative_to(output)}")
        if "noindex" in raw or "{{" in raw or "{%" in raw or site["community"]["discord_url"] not in raw:
            errors.append(f"Invalid public output in {path.name}")
        if "#press" in raw or "press kit" in raw.lower():
            errors.append(f"Obsolete press kit reference in {path.relative_to(output)}")
    for page, href in links:
        prefix = site["site_url"].rstrip("/") + "/"
        parsed = urlsplit(href.removeprefix(prefix))
        if parsed.scheme or parsed.netloc:
            continue
        if href.startswith(prefix):
            target = (output / parsed.path).resolve()
        else:
            target = (page.parent / parsed.path).resolve() if parsed.path else page
        if target.is_dir():
            target = target / "index.html"
        if not target.is_relative_to(output) or not target.is_file() or (
                parsed.fragment and parsed.fragment not in pages.get(target, set())):
            errors.append(f"Broken link from {page.relative_to(output)} to {href}")
    credits = unescape((output / "credits/index.html").read_text(encoding="ascii"))
    download = output / "download/index.html"
    instructions = unescape(download.read_text(encoding="ascii"))
    ownership = re.search(r'<input [^>]*id="ownership"[^>]*>', instructions)
    if not ownership or "disabled" in ownership[0] or "required" not in ownership[0]:
        errors.append("The required ownership checkbox must remain interactive.")
    if 'for="ownership"' not in instructions or 'I acknowledge that I own these games.' not in instructions:
        errors.append("Missing game ownership acknowledgement.")
    if site["release"]["status"] != "live" and "/releases/download/" in instructions:
        errors.append("Unpublished release link in the download page.")
    if site["release"]["status"] == "live":
        publisher = site["release"]["verified_publisher"]
        support = unescape((output / "support/index.html").read_text(encoding="ascii"))
        if publisher and (publisher not in support or "installer is unsigned" in support):
            errors.append("Incorrect installer publisher notice.")
        if not publisher and "installer is unsigned" not in support:
            errors.append("Missing unsigned installer notice.")
        if re.search(r"\bsurrender\b", support, re.I):
            errors.append("Unexpected story-prompt control on the support page.")
        if (download, site["release"]["installer_url"]) not in links:
            errors.append("Missing Windows ZIP link on the download page.")
        release_notes = f"https://github.com/Breakthrough/Static-Line-Game/releases/tag/v{site['version']}"
        if (download, release_notes) not in links:
            errors.append("Missing GitHub release notes link on the download page.")
        for required in ("Install Static Line.exe", "game.zip", site["streaming"], site["release"]["sha256"]):
            if required not in instructions:
                errors.append("Incomplete download instructions: " + required)
    for row in site["credits"]:
        if any(text not in credits for text in row.values()):
            errors.append("Missing closing credit: " + row["title"])
    return errors


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=HERE.parent) as tmp:
        stage = Path(tmp).resolve() / "site"
        build(stage)
        if OUTPUT.exists():
            if OUTPUT.is_symlink() or not (OUTPUT / ".nojekyll").is_file() or (OUTPUT / ".git").exists():
                raise SystemExit("Refusing to replace an unrecognized output folder.")
            shutil.rmtree(OUTPUT)
        stage.rename(OUTPUT)
    print(f"Verified website in {OUTPUT}")
