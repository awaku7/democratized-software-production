#!/usr/bin/env python3
"""Build the GitHub Pages HTML files from the Markdown paper sources.

The canonical texts are PAPER.md (English) and PAPER.ja.md (Japanese).
This script converts them with a small standard-library-only Markdown
subset (headings, paragraphs, lists, bold, inline code), writes the
English page at paper/index.html, the Japanese page at
paper/ja/index.html, and a small landing page at index.html.
Re-run after editing the sources.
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
<title>Software Production When Everyone Can Build</title>
</head>
<body>
<h1>Software Production When Everyone Can Build</h1>
<p>Silo formation, wheel reinvention, and operational debt in the age
of AI-assisted development. A position paper by H. Ukawa (UAG
Project), v0.1, for discussion.</p>
<ul>
<li><a href="paper/">Paper (English)</a></li>
<li><a href="paper/ja/">Paper (Japanese)</a></li>
</ul>
<p>See the repository README for details. License: CC BY 4.0.</p>
</body>
</html>
"""


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def convert(markdown_text: str) -> str:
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
        if heading:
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
    page = PAGE.format(lang=lang, title=title, body=convert(text))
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
    (ROOT / "index.html").write_text(LANDING, encoding="utf-8")
    print("wrote index.html")


if __name__ == "__main__":
    main()
