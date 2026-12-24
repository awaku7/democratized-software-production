#!/usr/bin/env python3
"""Build the GitHub Pages HTML files from the Markdown paper sources.

The canonical texts are PAPER.md / PAPER.ja.md (the first essay),
BUILDING_WELL.md / BUILDING_WELL.ja.md (the second essay),
CHOOSING_TRUST.md / CHOOSING_TRUST.ja.md (the third essay), and
WORK_OR_SERVICE.md / WORK_OR_SERVICE.ja.md (the fourth essay). This
script converts them with a small standard-library-only Markdown
subset (headings, paragraphs, lists, bold, inline code, links,
images on their own line),
writes the English pages at paper/index.html, building-well/index.html,
choosing-and-trusting/index.html and work-or-service/index.html, the
Japanese pages under each essay's ja/ directory, and a small landing
page at index.html. Re-run after editing the sources.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAGE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
body {{ max-width: 44em; margin: 2em auto; padding: 0 1em;
       line-height: 1.7; font-family: sans-serif; }}
h1 {{ font-size: 1.6em; }} h2 {{ font-size: 1.3em; margin-top: 1.6em; }}
h3 {{ font-size: 1.1em; margin-top: 1.3em; }}
img {{ max-width: 100%; height: auto; display: block; margin: 1em auto; }}
</style>
</head>
<body>
{body}
</body>
</html>
"""

LANDING = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Software Production Essays — H. Ukawa</title>
</head>
<body>
<h1>Software Production Essays</h1>
<p>Four position papers by H. Ukawa (UAG Project), v0.1, for
discussion, on software production in the age of AI-assisted
development.</p>
<h2>1. Software Production When Everyone Can Build</h2>
<p>Silo formation, wheel reinvention, and operational debt, and what
systems and organizations can do about them.</p>
<ul>
<li><a href="paper/">Essay (English)</a></li>
<li><a href="paper/ja/">Essay (Japanese)</a></li>
</ul>
<h2>2. What New Builders Need to Build Well</h2>
<p>Knowledge, habits, and cheap failures for young and
non-professional builders, including independent developers outside
organizations.</p>
<ul>
<li><a href="building-well/">Essay (English)</a></li>
<li><a href="building-well/ja/">Essay (Japanese)</a></li>
</ul>
<h2>3. Choosing and Trusting Software When Everyone Can Build</h2>
<p>What users and society need: evidence that costs money, time, or effort,
registration, reputation, verification, and the ability to leave.</p>
<ul>
<li><a href="choosing-and-trusting/">Essay (English)</a></li>
<li><a href="choosing-and-trusting/ja/">Essay (Japanese)</a></li>
</ul>
<h2>4. A Work Is Not a Service</h2>
<p>The responsibility of publishing: separating the names work,
prototype, and service; the questions a service must answer; and why
published services go unused.</p>
<ul>
<li><a href="work-or-service/">Essay (English)</a></li>
<li><a href="work-or-service/ja/">Essay (Japanese)</a></li>
</ul>
<p>See the repository README for details. License: CC BY 4.0.</p>
</body>
</html>
"""


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", r'<a href="\2">\1</a>', text)
    return text


def convert(markdown_text: str, page_dir: str = "") -> str:
    out: list[str] = []
    paragraph: list[str] = []
    list_tag: str | None = None

    def flush_paragraph() -> None:
        if paragraph:
            out.append("<p>" + inline(" ".join(paragraph)) + "</p>")
            paragraph.clear()

    def flush_list() -> None:
        nonlocal list_tag
        if list_tag:
            out.append(f"</{list_tag}>")
            list_tag = None

    for raw in markdown_text.splitlines():
        line = raw.rstrip()
        heading = re.match(r"^(#{1,3}) (.+)$", line)
        bullet = re.match(r"^- (.+)$", line)
        numbered = re.match(r"^\d+\. (.+)$", line)
        image = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", line)
        if image:
            flush_paragraph()
            flush_list()
            src = image.group(2)
            if page_dir and src.startswith(page_dir + "/"):
                src = src[len(page_dir) + 1:]
            out.append(
                f'<p><img src="{html.escape(src, quote=True)}" '
                f'alt="{html.escape(image.group(1), quote=True)}"></p>'
            )
        elif heading:
            flush_paragraph()
            flush_list()
            level = len(heading.group(1))
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
        elif bullet or numbered:
            flush_paragraph()
            tag = "ul" if bullet else "ol"
            if list_tag != tag:
                flush_list()
                out.append(f"<{tag}>")
                list_tag = tag
            out.append(f"<li>{inline((bullet or numbered).group(1))}</li>")
        elif line == "":
            flush_paragraph()
            flush_list()
        elif line == "---":
            flush_paragraph()
            flush_list()
            out.append("<hr>")
        else:
            paragraph.append(line)
    flush_paragraph()
    flush_list()
    return "\n".join(out)


def build(source: str, target: str, lang: str, title: str) -> None:
    text = (ROOT / source).read_text(encoding="utf-8")
    page = PAGE.format(
        lang=lang, title=title, body=convert(text, target.rsplit("/", 1)[0])
    )
    out = ROOT / target
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"wrote {target}")


def main() -> None:
    build(
        "PAPER.md",
        "paper/index.html",
        "en",
        "Software Production When Everyone Can Build",
    )
    build(
        "PAPER.ja.md",
        "paper/ja/index.html",
        "ja",
        "作れる人が増えた時代のソフトウェア生産",
    )
    build(
        "BUILDING_WELL.md",
        "building-well/index.html",
        "en",
        "What New Builders Need to Build Well",
    )
    build(
        "BUILDING_WELL.ja.md",
        "building-well/ja/index.html",
        "ja",
        "作れるようになった人が、きっちり作るために",
    )
    build(
        "CHOOSING_TRUST.md",
        "choosing-and-trusting/index.html",
        "en",
        "Choosing and Trusting Software When Everyone Can Build",
    )
    build(
        "CHOOSING_TRUST.ja.md",
        "choosing-and-trusting/ja/index.html",
        "ja",
        "選ぶことと信じること",
    )
    build(
        "WORK_OR_SERVICE.md",
        "work-or-service/index.html",
        "en",
        "A Work Is Not a Service",
    )
    build(
        "WORK_OR_SERVICE.ja.md",
        "work-or-service/ja/index.html",
        "ja",
        "作品とサービスは違う",
    )
    (ROOT / "index.html").write_text(LANDING, encoding="utf-8")
    print("wrote index.html")


if __name__ == "__main__":
    main()
