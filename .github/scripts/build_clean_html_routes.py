#!/usr/bin/env python3
"""Publish clean, query-free entry URLs alongside the original static sources."""
import argparse
import html
import json
import re
import tempfile
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import parse_qs, quote, unquote, urljoin, urlsplit, urlunsplit

BASE = "/ACCM-Deep-Ethics-Project/"
ORIGIN = "https://deepethics.github.io"
READER = "CORRESPONDENCE-FILES/read.html"
CATALOGUE = "CORRESPONDENCE-FILES/catalogue.json"
ATTR = re.compile(r"""(\s+)(href)(\s*=\s*)(["'])(.*?)\4""", re.I | re.S)
PRESERVED = "PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS/context/Top-10-Viral-Videos-ACCM-Deep-Ethics-Project-Complete-Extended.html"
MARKER = "<!-- ACCM generated clean route -->"

def public(path):
    return BASE + quote(str(path), safe="/")

def doc_url(path):
    return ORIGIN + public(path)

def title_of(text, default):
    m = re.search(r"<title\b[^>]*>(.*?)</title\s*>", text, re.I | re.S)
    return re.sub(r"\s+", " ", html.unescape(m.group(1))).strip() if m else default

class LinkEdits(HTMLParser):
    """Edit actual HTML link attributes, never text or archived link regions."""
    def __init__(self, source, rewrite):
        super().__init__(convert_charrefs=False)
        self.offsets = [0, *(m.end() for m in re.finditer(r"\n", source))]
        self.edits = []
        self.rewrite = rewrite
        self.archive = False
        self.feed(source)
        self.close()

    def handle_comment(self, data):
        if data.strip() == "ACCM_PRESERVE_ARCHIVE_LINKS_START":
            self.archive = True
        if data.strip() == "ACCM_PRESERVE_ARCHIVE_LINKS_END":
            self.archive = False

    def handle_starttag(self, name, attrs):
        if name not in ("a", "area"):
            return
        raw = self.get_starttag_text()
        def replace(m):
            old = html.unescape(m[5])
            new = self.rewrite(old, self.archive)
            if new == old:
                return m[0]
            return "".join(m.group(i) for i in (1, 2, 3, 4)) + html.escape(new, quote=True) + m[4]
        new = ATTR.sub(replace, raw)
        if new != raw:
            line, col = self.getpos()
            start = self.offsets[line - 1] + col
            self.edits.append((start, start + len(raw), new))

    def handle_startendtag(self, name, attrs):
        self.handle_starttag(name, attrs)

def edit_links(source, rewrite):
    for start, end, new in reversed(LinkEdits(source, rewrite).edits):
        source = source[:start] + new + source[end:]
    return source

def add_base(source, original, route):
    # All relative assets, downloads, CSS and fetch() calls retain the
    # original document's resource base. Keep explicit fragment-only links
    # on the extensionless page, including line references.
    attrs = f'<base href="{html.escape(public(original), quote=True)}">'
    existing = re.search(r"<base\b[^>]*>", source, re.I)
    if existing:
        # Keep a documented preexisting resource base, but resolve relative
        # bases against the original URL (not the generated directory).
        attrs = ATTR.sub(lambda m: "".join(m.group(i) for i in (1, 2, 3, 4))
                         + html.escape(urljoin(public(original), html.unescape(m[5])), quote=True)
                         + m[4], existing.group())
        source = source[:existing.start()] + attrs + source[existing.end():]
        source = edit_links(source, lambda u, _: public(route) + u if u.startswith(("#", "?")) else u)
        return MARKER + source
    # Deliberately leave original documents and their bytes alone.
    source = edit_links(source, lambda u, _: public(route) + u if u.startswith(("#", "?")) else u)
    head = re.search(r"<head\b[^>]*>", source, re.I)
    if head:
        return source[:head.end()] + "\n" + MARKER + attrs + "\n" + source[head.end():]
    # Some archive fragments lack a head; the browser accepts a leading base.
    return MARKER + attrs + "\n" + source

def shell(title, body):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · ACCM Deep Ethics Project™</title>{MARKER}
<style>body{{margin:0 auto;padding:clamp(1rem,4vw,2.4rem);max-width:56rem;font:1rem/1.65 system-ui,sans-serif;color:#153247;background:#f5f9fa}}a{{color:#064a79;text-decoration:underline;text-underline-offset:.18em}}li{{margin:.7rem 0;overflow-wrap:anywhere}}main{{background:white;padding:clamp(1rem,3vw,2rem);border:1px solid #bfd4dc;border-radius:.65rem}}h1{{line-height:1.2}}</style></head>
<body><main><p><a href="{BASE}">ACCM Deep Ethics Project™</a></p><h1>{html.escape(title)}</h1>{body}</main></body></html>'''

def write_new(root, rel, source):
    dest = root / rel
    if dest.exists():
        raise ValueError(f"Refusing to overwrite an existing route: {rel}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(source, encoding="utf-8")

def source_key(record):
    return next((record["formats"][f] for f in ("txt", "md", "markdown") if f in record["formats"]), None)

def clean_query(query):
    # Tracking is optional for sharing. Preserve every functional parameter.
    return "&".join(p for p in query.split("&") if p and unquote(p.partition("=")[0]).lower() != "utm_source")

def generate(root, source_root=None):
    root = root.resolve()
    restored_sources = []
    # Enumerate before generating aliases, so no duplicate or recursive copies.
    pages = {p.relative_to(root).as_posix(): p for p in sorted(root.rglob("*"))
             if p.is_file() and p.suffix.lower() in (".html", ".htm")
             and not any(part.startswith((".", "_")) for part in p.relative_to(root).parts)}
    titles = {}
    aliases = {}
    conflicts = []
    directories = defaultdict(list)
    for rel, p in pages.items():
        if PurePosixPath(rel).name.lower() in ("index.html", "index.htm", "404.html"):
            continue
        target = str(PurePosixPath(rel).with_suffix("")) + "/"
        dest = root / target / "index.html"
        if dest.exists() or ((root / target.rstrip("/")).is_file()):
            conflicts.append((rel, target))
            continue
        source = p.read_bytes().decode("utf-8-sig")
        titles[rel] = title_of(source, p.stem)
        aliases[rel] = target

    # A query-free version of each generic reading view retains the same
    # reader, line numbering, source selection, find and font controls.
    reads = {}
    if (root / CATALOGUE).is_file() and (root / READER).is_file():
        template = (root / READER).read_text(encoding="utf-8")
        selector = 'const p=new URLSearchParams(location.search).get("file")'
        line_ref = 'mark.href="#"'
        records = json.loads((root / CATALOGUE).read_text(encoding="utf-8"))["records"]
        for rec in records:
            keys = list(dict.fromkeys(rec["formats"][f] for f in ("txt", "md", "markdown") if f in rec["formats"]))
            rid = rec["id"]
            assert not PurePosixPath(rid).is_absolute() and ".." not in PurePosixPath(rid).parts
            for i, key in enumerate(keys):
                assert not PurePosixPath(key).is_absolute() and ".." not in PurePosixPath(key).parts
                if not (root / key).is_file():
                    # Jekyll converts public Markdown with front matter into
                    # rendered pages instead of retaining the .md download.
                    # Restore only exact files explicitly listed by the
                    # published catalogue, never arbitrary checkout content.
                    src = (source_root / key).resolve() if source_root else None
                    if not src or not src.is_relative_to(source_root.resolve()) or not src.is_file():
                        raise ValueError(f"Missing catalogue source: {key}")
                    dest = root / key
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(src.read_bytes())
                    restored_sources.append(key)
                if key in reads:
                    continue
                route = "CORRESPONDENCE-FILES/read/" + rid + ("/" if i == 0 else "/" + PurePosixPath(key).suffix[1:] + "/")
                assert template.count(selector) == 1 and template.count(line_ref) == 1
                fixed = template.replace(selector, "const p=" + json.dumps(key, ensure_ascii=True).replace("<", "\\u003c"), 1)
                fixed = fixed.replace(line_ref, 'mark.href=location.pathname+"#"', 1)
                fixed = fixed.replace("<title>Source reading view", "<title>" + html.escape(rec["title"]), 1)
                fixed = fixed.replace('<h1 id="title">Source reading view</h1>', '<h1 id="title">' + html.escape(rec["title"]) + '</h1>', 1)
                write_new(root, route + "index.html", add_base(fixed, READER, route))
                reads[key] = route
                if i == 0 and not rec["formats"].get("html") and not (root / rid / "index.html").exists() and not (root / rid).is_file() and rid + "/" not in aliases.values():
                    direct = rid + "/"
                    write_new(root, direct + "index.html", add_base(fixed, READER, direct))
                    directories[str(PurePosixPath(rid).parent)].append((direct, rec["title"]))
    clean_routes = set(aliases.values()) | set(reads.values())

    def preferred(u, original):
        if not u or u.startswith(("#", "?")):
            return u
        try:
            target = urlsplit(urljoin(doc_url(original), u))
        except ValueError:
            # Some historical HTML contains malformed external references.
            return u
        if target.hostname != "deepethics.github.io" or not target.path.startswith(BASE):
            return u
        rel = unquote(target.path[len(BASE):])
        params = parse_qs(target.query)
        if rel == READER and params.get("file", [""])[0] in reads:
            route = reads[params["file"][0]]
            left = "&".join(p for p in clean_query(target.query).split("&") if p and unquote(p.partition("=")[0]) != "file")
            return urlunsplit(("", "", public(route), left, target.fragment))
        if rel in aliases:
            return urlunsplit(("", "", public(aliases[rel]), clean_query(target.query), target.fragment))
        # The preceding project-link tagging pass can also add tracking to a
        # URL that is already extensionless. Keep those share links clean too.
        if rel.rstrip("/") + "/" in clean_routes:
            return urlunsplit(("", "", public(rel.rstrip("/") + "/"), clean_query(target.query), target.fragment))
        return u

    for rel, route in aliases.items():
        source = pages[rel].read_bytes().decode("utf-8-sig")
        # A true HTML alias, with the original resource base and links.
        # Avoid reinterpreting or reformatting the original archive.
        if rel != PRESERVED:
            source = edit_links(source, lambda u, archive: u if archive else preferred(u, rel))
        source = add_base(source, rel, route)
        write_new(root, route + "index.html", source)
        directories[str(PurePosixPath(rel).parent)].append((route, titles[rel]))

    # Provide an actual useful landing page at each bare source directory,
    # including /LOCAL-AI-QWENCLAUDE/context and nested report packages.
    for directory in list(directories):
        p = PurePosixPath(directory)
        for parent in p.parents:
            if str(parent) == ".":
                continue
            directories.setdefault(str(parent), [])
    made = []
    for directory in sorted(directories, key=lambda x: (-x.count("/"), x)):
        if directory == "." or (root / directory / "index.html").exists():
            continue
        links = list(directories[directory])
        for child in sorted((root / directory).iterdir()):
            if child.is_dir() and (child / "index.html").is_file() and not any(r == child.relative_to(root).as_posix() + "/" for r, _ in links):
                links.append((child.relative_to(root).as_posix() + "/", child.name.replace("-", " ")))
            elif child.is_file() and child.suffix.lower() in (".txt", ".odt", ".pdf", ".zip"):
                links.append((child.relative_to(root).as_posix(), child.name))
        if not links:
            continue
        items = "".join(f'<li><a href="{html.escape(public(r), quote=True)}">{html.escape(label)}</a></li>' for r, label in links)
        parent = str(PurePosixPath(directory).parent)
        up = "" if parent == "." else f'<p><a href="{public(parent)}/">Return to parent page</a></p>' if (root / parent / "index.html").exists() or parent in directories else ""
        write_new(root, directory + "/index.html", shell(directory.split("/")[-1].replace("-", " ").title(), up + "<p>Choose a complete reading edition or source download.</p><ul>" + items + "</ul>"))
        made.append(directory + "/")
        clean_routes.add(directory + "/")

    # Fixed reader views use the original reader's resource base. Promote
    # their static navigation links without touching JavaScript or source text.
    for route in reads.values():
        p = root / route / "index.html"
        s = p.read_text(encoding="utf-8")
        updated = edit_links(s, lambda u, archive: u if archive else preferred(u, READER))
        if updated != s:
            p.write_text(updated, encoding="utf-8")
    # Promote clean routes in editorial navigation. Do not edit historical
    # HTML/TXT/PDF source records; the rendered theme pages and catalogue
    # interfaces are the only original HTML outputs whose links are updated.
    for rel, p in pages.items():
        catalogue = rel in ("CORRESPONDENCE-FILES/overview.html", "CORRESPONDENCE-FILES/index.html")
        if not catalogue and not rel.endswith("/index.html") and rel != "index.html":
            continue
        s = p.read_text(encoding="utf-8-sig")
        if not catalogue and 'class="accm-main-column"' not in s:
            continue
        updated = edit_links(s, lambda u, archive: u if archive else preferred(u, rel))
        if updated != s:
            p.write_text(updated, encoding="utf-8")

    assert all((root / r / "index.html").is_file() for r in aliases.values())
    assert all((root / r / "index.html").is_file() for r in reads.values())
    manifest = {"html_aliases": aliases, "reading_views": reads, "directory_indexes": made,
                "existing_route_conflicts": conflicts, "restored_catalogue_sources": restored_sources}
    (root / "clean-html-routes.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Clean HTML routes: {len(aliases)} HTML aliases, {len(reads)} query-free catalogue readers, {len(made)} directory indexes; {len(conflicts)} existing route collisions.")
    print(f"Restored {len(restored_sources)} explicitly catalogued source downloads converted by Jekyll.")
    for c in conflicts:
        print("Existing route retained:", *c)
    return manifest

def self_test():
    with tempfile.TemporaryDirectory() as temp, tempfile.TemporaryDirectory() as sources:
        root = Path(temp)
        source_root = Path(sources)
        def put(rel, value):
            write_new(root, rel, value)
        raw = '<html><head><title>Source A</title></head><body><img src="pic.png"><a href="#line">Line</a><a href="other.html?utm_source=x#end">Other</a><a href="source.txt" download>TXT</a></body></html>'
        put("TOP/context/source.html", raw)
        put("TOP/context/other.html", '<html><head><base href="./"><title>Other</title></head><body>Other</body></html>')
        put("TOP/context/source.txt", "exact source")
        write_new(source_root, "TOP/context/source.md", "alternate exact source")
        put("TOP/existing.html", "<title>Old edition</title>")
        put("TOP/existing/index.html", "<title>Existing canonical edition</title>")
        put(READER, '<html><head><title>Source reading view</title></head><body><h1 id="title">Source reading view</h1><script>const p=new URLSearchParams(location.search).get("file");mark.href="#"</script></body></html>')
        put(CATALOGUE, json.dumps({"records": [{"id":"TOP/context/source","title":"Source A","formats":{"html":"TOP/context/source.html","txt":"TOP/context/source.txt","md":"TOP/context/source.md"}}]}))
        put("CORRESPONDENCE-FILES/overview.html", '<a href="read.html?file=TOP%2Fcontext%2Fsource.md#L1">read</a>')
        put("TOP/index.html", '<main class="accm-main-column"><a href="context/source/?utm_source=deepethical.ai#L1">clean</a><a href="context/?utm_source=deepethical.ai">index</a></main>')
        m = generate(root, source_root)
        assert m["restored_catalogue_sources"] == ["TOP/context/source.md"]
        assert (root / "TOP/context/source.md").read_text() == "alternate exact source"
        assert len(m["html_aliases"]) == 4 and len(m["reading_views"]) == 2
        assert (root / "TOP/context/source.html").read_text() == raw
        alias = (root / "TOP/context/source/index.html").read_text()
        assert 'base href="' + BASE + 'TOP/context/source.html"' in alias
        assert 'href="' + BASE + 'TOP/context/source/#line"' in alias
        assert 'href="' + BASE + 'TOP/context/other/#end"' in alias
        assert 'src="pic.png"' in alias and 'href="source.txt"' in alias
        assert (root / "TOP/context/index.html").is_file()
        assert (root / "TOP/existing/index.html").read_text() == "<title>Existing canonical edition</title>"
        nav = (root / "TOP/index.html").read_text()
        assert 'href="' + BASE + 'TOP/context/source/#L1"' in nav
        assert 'href="' + BASE + 'TOP/context/"' in nav
        reader = (root / "CORRESPONDENCE-FILES/read/TOP/context/source/md/index.html").read_text()
        assert 'const p="TOP/context/source.md"' in reader
        assert 'mark.href=location.pathname+"#"' in reader
        assert 'href="' + BASE + 'CORRESPONDENCE-FILES/read/TOP/context/source/md/#L1"' in (root / "CORRESPONDENCE-FILES/overview.html").read_text()

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("site", type=Path)
    self_test()
    args = p.parse_args()
    generate(args.site, Path(__file__).resolve().parents[2])
