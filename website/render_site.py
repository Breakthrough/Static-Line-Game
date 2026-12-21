"""Render Static Line web pages and credits from public project data."""

import re
from pathlib import Path

from fontTools.ttLib.woff2 import compress
from jinja2 import Environment, FileSystemLoader, StrictUndefined

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"


def build_web_fonts(source, output):
    """Use the same full glyph sets as the game without serving uncompressed fonts."""
    output.mkdir(exist_ok=True, parents=True)
    for name in ("Jost-Medium", "Jost-SemiBold", "Saira-SemiBold", "JetBrainsMono-Regular"):
        compress(source / (name + ".ttf"), output / (name + ".woff2"))


def validate_release(site, version):
    release = site["release"]
    if release["status"] != "live":
        return
    filename = release["installer_filename"].format(version=version)
    if not re.fullmatch(r"StaticLine-[0-9A-Za-z._-]+\.zip", filename):
        raise ValueError("Unexpected Windows package filename.")
    expected = f"https://github.com/Breakthrough/Static-Line-Game/releases/download/v{version}/{filename}"
    if release["installer_url"] != expected:
        raise ValueError("The installer URL must match the public release tag and ZIP filename.")
    if release["sha256"] and not re.fullmatch(r"[a-fA-F0-9]{64}", release["sha256"]):
        raise ValueError("Invalid SHA-256 for the Windows ZIP.")


def credit_groups(rows):
    starts = {
        "Design and code": "Design, writing and art",
        "Animation": "Animation, sound and voices",
        "Music on this ride": "Score, menu and closing music",
        "KVET  /  1310 AM": "Sector G radio",
        "Fonts": "Technology and acknowledgments",
    }
    groups = {}
    for row in rows:
        if row["label"] in starts:
            group = starts[row["label"]]
            groups[group] = []
        groups[group].append(row)
    return groups


def credit_text(rows):
    blocks = ["HALF-LIFE: STATIC LINE - CLOSING CREDITS"]
    for row in rows:
        blocks.append("\n".join(row[key] for key in ("label", "title", "detail") if row[key]))
    return "\n\n".join(blocks) + "\n"


def press_facts(site, version):
    credits = "\n\n".join(
        f"{entry['game']} - {entry['studio']}\n{entry['url']}"
        for entry in site["game_credits"]
    )
    return f"""HALF-LIFE: STATIC LINE - PRESS FACT SHEET
=========================================

Title:        {site['title']}
Creator:      {site['creator']} (creative direction and programming)
Type:         Free single-player Half-Life mod
Engine:       Source SDK Base 2013 Singleplayer with Mapbase
Platform:     Windows 10 / 11 (Keyboard/Mouse + Full Xbox & Steam Input Controller Support)
Build:        v{version} ({site['release']['status_label']})
Requirements: Steam, Source SDK Base 2013 Singleplayer (upcoming branch)
              and ownership of the games listed below.

{site['release']['status_note']}
{site['site_url'].rstrip('/')}/download/

STREAMING
---------
{site['streaming']}

OFFICIAL SPOILER-FREE SYNOPSIS
------------------------------
{site['synopsis']}

(Please stop here in public previews and store/mod descriptions to avoid spoiling the campaign.)

ASSETS INCLUDED IN THIS ARCHIVE
-------------------------------
- CREDITS.txt                        (Closing credits)
- logos/staticline-shield-512.png     (Transparent 512x512 Static Shield emblem)
- logos/staticline-shield-256.png     (Transparent 256x256 Static Shield emblem)
- logos/staticline.ico                (Multi-resolution Windows icon)
- logos/staticline-wordmark-white.png (Transparent Saira wordmark lockup)
- key-art/og-card-1200x630.png        (Social / thumbnail key art)
- screenshots/00..{len(site['screenshots']):02d}_*.jpg            ({1 + len(site['screenshots'])} in-game captures at 1920x1080)

REQUIRED GAMES AND CREDITS
--------------------------
{site['ownership_notice']}

{credits}

Built with Mapbase. Thanks to its contributors and the Source modding community.
https://github.com/mapbase-source/source-sdk-2013/wiki/Using-Mapbase-Content

DISCLAIMER
----------
{site['notice']}
Brandon Castellano's original contributions are dedicated under CC0 1.0.
Third-party assets and trademarks retain their own terms.
https://github.com/Breakthrough/Static-Line-Game/blob/main/CREDITS.md
"""

def format_size(num_bytes: int) -> str:
    if num_bytes >= 1_000_000:
        return f"{num_bytes / 1_000_000:.1f} MB"
    return f"{round(num_bytes / 1024)} KB"


def render_pages(build_dir, site, version, site_url, show_trailer, private_mode=False):
    validate_release(site, version)
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=True,
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )

    installer_filename = site["release"]["installer_filename"].format(version=version)

    pages = [
        {
            "template": "home.html",
            "out": build_dir / "index.html",
            "root": "",
            "slug": "",
            "nav_key": "home",
            "page_title": f"{site['title']} - A free single-player mod",
            "page_description": site["synopsis"],
        },
        {
            "template": "download.html",
            "out": build_dir / "download" / "index.html",
            "root": "../",
            "slug": "download/",
            "nav_key": "download",
            "page_title": f"Download & install | {site['title']}",
            "page_description": f"Check Windows alpha availability, required Steam games and installation steps for {site['title']}.",
        },
        {
            "template": "support.html",
            "out": build_dir / "support" / "index.html",
            "root": "../",
            "slug": "support/",
            "nav_key": "support",
            "page_title": f"Support & Controls | {site['title']}",
            "page_description": f"Troubleshooting FAQ, keyboard and controller reference, and community support for {site['title']}.",
        },
        {
            "template": "credits.html",
            "out": build_dir / "credits" / "index.html",
            "root": "../",
            "slug": "credits/",
            "nav_key": "credits",
            "page_title": f"Credits | {site['title']}",
            "page_description": f"Meet the contributors and see the game, music, artwork and software credits for {site['title']}.",
        },
        {
            "template": "404.html",
            "out": build_dir / "404.html",
            # Pages serves this document at the requested URL, even several folders deep.
            "root": f"{site_url}/" if site_url else "",
            "slug": "404.html",
            "nav_key": "",
            "page_title": f"Signal Lost (404) | {site['title']}",
            "page_description": f"Page not found on {site['title']}.",
        },
    ]

    for page in pages:
        og_image = f"{site_url}/assets/img/og-card.png" if site_url else f"{page['root']}assets/img/og-card.png"
        canonical = f"{site_url}/{page['slug']}" if site_url and page["slug"] != "404.html" else ""
        html = env.get_template(page["template"]).render(
            site=site,
            credit_groups=credit_groups(site["credits"]),
            version=version,
            private_mode=private_mode,
            show_trailer=show_trailer,
            root=page["root"],
            nav_key=page["nav_key"],
            page_title=page["page_title"],
            page_description=page["page_description"],
            og_image_url=og_image,
            canonical_url=canonical,
            installer_filename=installer_filename,
        )
        page["out"].parent.mkdir(parents=True, exist_ok=True)
        page["out"].write_text(html, encoding="utf-8", newline="\n")

    # Crawling and canonical links
    if private_mode:
        (build_dir / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8", newline="\n")
    else:
        robots = "User-agent: *\nAllow: /\n"
        if site_url:
            robots += f"\nSitemap: {site_url}/sitemap.xml\n"
            urls = "\n".join(
                f"  <url><loc>{site_url}/{p['slug']}</loc></url>"
                for p in pages
                if p["slug"] != "404.html"
            )
            sitemap = (
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                f"{urls}\n"
                "</urlset>\n"
            )
            (build_dir / "sitemap.xml").write_text(sitemap, encoding="utf-8", newline="\n")
        (build_dir / "robots.txt").write_text(robots, encoding="utf-8", newline="\n")
