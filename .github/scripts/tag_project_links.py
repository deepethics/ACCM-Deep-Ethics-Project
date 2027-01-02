#!/usr/bin/env python3
"""Tag published project page/text hyperlinks; preserve canonical metadata and raw sources."""
import argparse
import html
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote, unquote_plus, quote
from normalize_arbiter_references import transform as normalize_arbiter, self_test as test_arbiter

BASE = "/ACCM-Deep-Ethics-Project"
ORIGIN = "https://deepethics.github.io"
SOURCE = "deepethical.ai"
REPO = "/deepethics/ACCM-Deep-Ethics-Project"
ATTR = re.compile(r"""(\s+href\s*=\s*)(["'])(.*?)\2""", re.I | re.S)
LEGACY = re.compile(r"(?<=[?&])utm_source=(?:chatgpt\.com|deepethial\.ai)(?=[&#]|$)", re.I)
ARCHIVE_START = "ACCM_PRESERVE_ARCHIVE_LINKS_START"
ARCHIVE_END = "ACCM_PRESERVE_ARCHIVE_LINKS_END"

def tag(url):
    before, sep, fragment = url.partition("#")
    path, q, query = before.partition("?")
    parts = query.split("&") if query else []
    kept = [p for p in parts if unquote_plus(p.partition("=")[0]).lower() != "utm_source"]
    kept.append("utm_source=" + SOURCE)
    return path + "?" + "&".join(kept) + (sep + fragment if sep else "")

def eligible(url, page_url, root):
    if not url or url.startswith(("#", "?")):
        return False
    try:
        raw = urlsplit(url)
        if raw.scheme and raw.scheme.lower() not in ("http", "https"):
            return False
        target = urlsplit(urljoin(page_url, url))
    except ValueError:
        return False
    host = (target.hostname or "").lower()
    path = unquote(target.path)
    if host in ("github.com", "raw.githubusercontent.com"):
        return (path == REPO or path.startswith(REPO + "/")) and Path(path).suffix.lower() in (".md", ".html", ".htm", ".txt")
    if host != "deepethics.github.io" or not (path == BASE or path.startswith(BASE + "/")):
        return False
    relative = path[len(BASE):].lstrip("/")
    candidate = root / relative
    if candidate.is_file():
        return candidate.suffix.lower() in (".html", ".htm", ".md", ".txt")
    return (candidate / "index.html").is_file() or candidate.with_suffix(".html").is_file()

class Links(HTMLParser):
    def __init__(self, source, page_url, root):
        super().__init__(convert_charrefs=False)
        self.page_url, self.root = page_url, root
        self.offsets = [0, *(m.end() for m in re.finditer(r"\n", source))]
        self.edits = []
        self.preserve_archive_links = False
        self.feed(source)
        self.close()

    def handle_comment(self, data):
        marker = data.strip()
        if marker == ARCHIVE_START:
            self.preserve_archive_links = True
        elif marker == ARCHIVE_END:
            self.preserve_archive_links = False

    def handle_starttag(self, name, attrs):
        if self.preserve_archive_links or name not in ("a", "area"):
            return
        raw = self.get_starttag_text()
        def rewrite(m):
            value = html.unescape(m[3])
            if eligible(value, self.page_url, self.root):
                updated = tag(value)
            else:
                updated = LEGACY.sub("utm_source=" + SOURCE, value)
            if updated == value:
                return m[0]
            return m[1] + m[2] + html.escape(updated, quote=True) + m[2]
        new = ATTR.sub(rewrite, raw)
        if new != raw:
            line, col = self.getpos()
            start = self.offsets[line - 1] + col
            self.edits.append((start, start + len(raw), new))

    def handle_startendtag(self, name, attrs):
        self.handle_starttag(name, attrs)

def transform(source, page_url, root):
    edits = Links(source, page_url, root).edits
    result = source
    for start, end, new in reversed(edits):
        result = result[:start] + new + result[end:]
    return result, len(edits)

def self_test():
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as d:
        root = Path(d)
        (root / "BIOGRAPHY").mkdir()
        (root / "BIOGRAPHY/index.html").touch()
        (root / "text.txt").touch()
        page = ORIGIN + BASE + "/index.html"
        source = '<link rel="canonical" href="' + page + '"><a href="BIOGRAPHY/#x">Bio</a><a href="text.txt?x=1&amp;utm_source=chatgpt.com#y">text</a><a href="#x">local</a><a href="https://example.com/">external</a><img src="text.txt">'
        new, count = transform(source, page, root)
        assert count == 2, (count, new)
        assert 'BIOGRAPHY/?utm_source=deepethical.ai#x' in new
        assert 'text.txt?x=1&amp;utm_source=deepethical.ai#y' in new
        assert '<link rel="canonical" href="' + page + '">' in new
        assert '<a href="#x">' in new and '<a href="https://example.com/">' in new
        assert '<img src="text.txt">' in new
        assert transform(new, page, root) == (new, 0)
        assert tag("x?a=1&utm_source=old&utm_source=duplicate#f") == "x?a=1&utm_source=deepethical.ai#f"
        assert tag("x#f") == "x?utm_source=deepethical.ai#f"
        assert not eligible("https://deepethics.github.io/OtherProject/", page, root)
        archived = '<a href="text.txt?x=1&amp;utm_source=chatgpt.com#y">Archive</a>'
        editorial = '<a href="text.txt?x=1#y">Editorial</a>'
        source = f'<!-- {ARCHIVE_START} -->\n{archived}\n<!-- {ARCHIVE_END} -->\n{editorial}'
        new, count = transform(source, page, root)
        assert count == 1 and archived in new
        assert 'text.txt?x=1&amp;utm_source=deepethical.ai#y' in new

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("site", type=Path)
    args = parser.parse_args()
    self_test()
    test_arbiter()
    root = args.site.resolve()
    if not (root / "index.html").is_file():
        raise SystemExit("Missing rendered site index.html")
    files = changed = links = normalized_files = normalized_refs = 0
    for p in sorted(root.rglob("*.html")):
        # Preserve supplied complete-session archives and frozen original trial reports byte for byte.
        if p.relative_to(root).as_posix() in {
            "PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS/context/Top-10-Viral-Videos-ACCM-Deep-Ethics-Project-Complete-Extended.html",
            "DEAR-GPT-ADA/context/index.html",
            "SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX/context/index.html",
            "SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX/context/source-fragment.html",
            "DEAR-GPT-ADA/triad/google/index.html",
            "DEAR-GPT-ADA/triad/index.html",
            "DEAR-GPT-ADA/trials/when-attention-shifts/index.html",
            "DEAR-GPT-ADA/trials/prompt-test/index.html",
        }:
            continue
        files += 1
        source = p.read_bytes().decode("utf-8")
        page_url = ORIGIN + BASE + "/" + quote(p.relative_to(root).as_posix())
        normalized, replacements = normalize_arbiter(source)
        if replacements:
            assert normalize_arbiter(normalized) == (normalized, 0), p
            normalized_files += 1
            normalized_refs += replacements
        new, count = transform(normalized, page_url, root)
        if count or replacements:
            assert transform(new, page_url, root) == (new, 0), p
            p.write_bytes(new.encode("utf-8"))
            changed += 1
            links += count
    print(f"Neutral Arbiter Paradox title normalization: scanned {files} rendered HTML files; changed {normalized_files}; updated {normalized_refs} text occurrences.")
    print(f"Project UTM tagging: scanned {files} rendered HTML files; changed {changed}; updated {links} hyperlink tags.")

if __name__ == "__main__":
    main()
