#!/usr/bin/env python3
"""One-time presentation audit: visible project URLs in quote-bearing public editions."""
import argparse, bisect, collections, html, json, re, subprocess
from pathlib import Path
from urllib.parse import urlsplit, unquote

BASE = "https://deepethics.github.io/ACCM-Deep-Ethics-Project"
URL = re.escape(BASE) + r"(?:/[^\s<>\[\]()\"'\x60]*|(?=$|[\s<>\[\]()\"'\x60]))"
MD = re.compile(r"\[(" + URL + r")\]\((\1)\)")
ANCHOR = re.compile(r"<a\b(?P<attrs>[^>]*?)>(?P<label>"+URL+r")</a\s*>",re.I)
BARE = re.compile(URL)
ANGLE = re.compile(r"<("+URL+r")>")
HREF = re.compile(r"""\bhref\s*=\s*(["'])(.*?)\1""",re.I|re.S)
FENCE = re.compile(r"(?ms)^[ \t]*(?:>[ \t]*)?(\x60{3,}|~{3,})[^\n]*\n.*?^[ \t]*(?:>[ \t]*)?\1[ \t]*$")
TAG = re.compile(r"""<!--[\s\S]*?-->|<(?:(?:"[^"]*"|'[^']*'|[^'">])*)>""")
BLOCK = re.compile(r"(?is)<(script|style|textarea|code|kbd|samp)\b[^>]*>.*?</\1\s*>")
LINK = re.compile(r"(?is)<a\b[^>]*>.*?</a\s*>")
MDLINK = re.compile(r"""!?\[[^\]\n]*\]\([^)\n]*\)""")
INLINE = re.compile(r"\x60+[^\n\x60]+\x60+")
PREF = re.compile(r"(?is)<pre\b[^>]*>.*?</pre\s*>")
COLD = re.compile(r"cold[- ]url|cold[- ]start|cold[- ]test|literal[- ]url|bare[- ]url|url[- ]only|exact[- ]url|unprimed|raw[- ]url|google interface|search query|test input|query input|url as (?:the |an )?input",re.I)
HUMAN = re.compile(r"John Kuhles|John\s*[:·—]|class=[\"'][^\"']*\bhuman\b|speaker\s*[:=]\s*John",re.I)
QUOTE = re.compile(r"verbatim|blockquote|accm-rounded-quote|class=[\"'][^\"']*\b(?:turn|quote|human)\b|(?:^|\n)\s*>|(?:^|\n)#{1,6}\s+.*(?:John|Turn \d+)",re.I)
EXCLUDE = re.compile(r"(^|/)(?:\.github|_upstream|_layouts|_data|_sass|assets|node_modules)(?:/|$)|^README\.md$",re.I)
COLD_PATH = re.compile(r"(?:^|/)(?:cold-tests|cold-url[^/]*|cold-start[^/]*|cold-orientation[^/]*)",re.I)
TITLE_BAD = re.compile(r"[\n\r\[\]<>]")

def git(*args):
    return subprocess.check_output(["git",*args])
def key(route):
    return unquote(route).rstrip("/") or "/"
def yaml_scalar(x):
    x=x.strip()
    if len(x)>=2 and x[0]==x[-1] and x[0] in "\"'":
        return x[1:-1]
    return x
def canonical_titles(files, texts):
    titles={"/":"ACCM Deep Ethics Project™"}
    idx=Path("_data/alphabetical_index.yml").read_text(encoding="utf-8")
    for m in re.finditer(r"(?m)^- label:\s*(.+)\n\s+url:\s*(/[^\n]+)",idx):
        route=m[2].strip().split("#",1)[0]
        label=yaml_scalar(m[1])
        if route!="/" and not TITLE_BAD.search(label):
            titles[key(route)]=label
    # Prefer the exact navigation label. Fill missing routes from actual page front matter.
    for p,s in texts.items():
        if not p.endswith(".md") or not s.startswith("---\n"):
            continue
        front=s.split("\n---",1)[0]
        title=re.search(r"(?m)^title:\s*(.+)$",front)
        route=re.search(r"(?m)^permalink:\s*(/[^\n]+)$",front)
        if title and route:
            label=yaml_scalar(title[1])
            if not TITLE_BAD.search(label):
                titles.setdefault(key(yaml_scalar(route[1])),label)
    # Standalone HTML reading editions have a title, but their raw source URLs may be research inputs.
    # Limit automatic labels to named project pages, not context artifacts or downloads.
    return titles
def label_for(url,titles):
    u=html.unescape(url)
    try:
        parts=urlsplit(u)
    except ValueError:
        return None
    if parts.netloc!="deepethics.github.io" or not parts.path.startswith("/ACCM-Deep-Ethics-Project"):
        return None
    route=parts.path[len("/ACCM-Deep-Ethics-Project"):]
    if route and not route.startswith("/"):
        return None
    return titles.get(key(route))
def spans(pattern,s):
    return [(m.start(),m.end()) for m in pattern.finditer(s)]
def intersects(a,b,regions):
    return any(a<y and b>x for x,y in regions)
def quote_context(s,a,b):
    # A speaker heading, attributed quotation, or explicit John turn near a bare URL.
    left=s[max(0,a-1800):a]
    right=s[b:b+900]
    local=s[max(0,a-180):b+180]
    if re.search(r"(?im)(?:^|\n|<p[^>]*>)\s*John(?: Kuhles)?\s*[:·—]",local):
        return True
    headings=list(re.finditer(r"(?im)^#{1,6}\s+([^\n]+)|<h[1-6]\b[^>]*>(.*?)</h[1-6]>",left))
    if headings:
        last=headings[-1].group(1) or headings[-1].group(2)
        if re.search(r"\bJohn\b",last,re.I):
            return True
    sections=list(re.finditer(r"(?is)<section\b[^>]*>|</section>",left))
    if sections and re.search(r"\bhuman\b",sections[-1][0],re.I):
        return True
    if re.search(r"(?im)(?:^|\n)\s*>",local) and HUMAN.search(right):
        return True
    if re.search(r"(?is)<(?:blockquote|div)\b[^>]*(?:accm-rounded-quote|blockquote)[^>]*>",left) and re.search(r"(?i)(?:—|&mdash;|–)\s*(?:\*\*)?John",right):
        return True
    return False
def experimental(s,a,b,path):
    if COLD_PATH.search(path):
        return True
    local=s[max(0,a-180):min(len(s),b+180)]
    return bool(COLD.search(local))
def html_anchor(url,label):
    return '<a href="'+html.escape(html.unescape(url),quote=True)+'">'+html.escape(label)+'</a>'
def md_anchor(url,label):
    return "["+label+"]("+url+")"
def audit(path,s,titles):
    is_html=path.endswith(".html")
    # Quote-bearing pages and reading editions only. Non-quote pages still get counted as scanned.
    attributed=bool(HUMAN.search(s) and QUOTE.search(s))
    excluded=bool(EXCLUDE.search(path))
    # Keep front matter, actual code, hidden HTML and literal preformatted source untouched.
    protected=spans(FENCE,s)+spans(INLINE,s)+spans(BLOCK,s)+spans(PREF,s)
    if s.startswith("---\n"):
        m=re.search(r"(?m)^---\s*$",s[4:])
        if m: protected.append((0,4+m.end()))
    comments=spans(re.compile(r"(?s)<!--.*?-->"),s)
    protected+=comments
    tagspans=spans(TAG,s)
    all_links=spans(LINK,s)+spans(MDLINK,s)
    edits=[]; skipped=[]; seen=[]
    def record(a,b,url,kind,replacement=None,reason=None):
        seen.append((a,b))
        if reason is None:
            if excluded: reason="non-public or infrastructure file"
            elif not attributed: reason="no clear quotation-bearing attribution"
            elif intersects(a,b,protected): reason="code, raw preformatted source, or metadata"
            elif experimental(s,a,b,path): reason="literal URL / cold-test context"
            elif replacement is None: reason="unmapped destination"
        if reason:
            skipped.append({"line":s.count("\n",0,a)+1,"url":url,"kind":kind,"reason":reason})
        else:
            edits.append((a,b,s[a:b],replacement,url,kind))
    # Only replace links whose entire displayed label equals their own destination.
    for m in MD.finditer(s):
        a,b=m.span()
        if intersects(a,b,tagspans): continue
        url=m[1]; label=label_for(url,titles)
        replacement=(html_anchor(url,label) if is_html else md_anchor(url,label)) if label else None
        record(a,b,url,"URL-labelled Markdown link",replacement)
    for m in ANCHOR.finditer(s):
        a,b=m.span()
        href=HREF.search(m["attrs"])
        if not href or html.unescape(href[2])!=html.unescape(m["label"]): continue
        url=href[2]; label=label_for(url,titles)
        # Preserve the original <a> attributes and the literal href byte-for-byte.
        replacement=s[a:m.start("label")]+html.escape(label)+s[m.end("label"):b] if label else None
        record(a,b,url,"URL-labelled HTML anchor",replacement)
    if not is_html:
        for m in ANGLE.finditer(s):
            a,b=m.span()
            if intersects(a,b,seen+all_links): continue
            url=m[1]; label=label_for(url,titles)
            record(a,b,url,"Markdown autolink",md_anchor(url,label) if label else None,
                   None if quote_context(s,a,b) else "bare URL without clear local human attribution")
    for m in BARE.finditer(s):
        a,b=m.span()
        if intersects(a,b,seen+tagspans+all_links): continue
        # Exclude URL destinations in references, metadata and Liquid, even if not caught above.
        if a>0 and s[a-1] in "\"'=(\x60[": continue
        url=m[0].rstrip(".,;:!?")
        if not url: continue
        b=a+len(url)
        if intersects(a,b,seen): continue
        label=label_for(url,titles)
        replacement=(html_anchor(url,label) if is_html else md_anchor(url,label)) if label else None
        record(a,b,url,"visible bare URL",replacement,
               None if quote_context(s,a,b) else "bare URL without clear local human attribution")
    edits.sort()
    out=s
    # Non-overlapping changes and reversible reconstruction.
    assert all(edits[i][1]<=edits[i+1][0] for i in range(len(edits)-1)),path
    for a,b,old,new,url,kind in reversed(edits):
        assert out[a:b]==old
        out=out[:a]+new+out[b:]
    offset=0
    reverse=[]
    for a,b,old,new,url,kind in edits:
        reverse.append((a+offset,a+offset+len(new),new,old))
        offset+=len(new)-len(old)
    restored=out
    for a,b,new,old in reversed(reverse):
        assert restored[a:b]==new
        restored=restored[:a]+old+restored[b:]
    assert restored==s
    return out,[{"line":s.count("\n",0,a)+1,"url":url,"kind":kind} for a,b,old,new,url,kind in edits],skipped,attributed

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    files=[p.decode("utf-8") for p in git("ls-files","-z").split(b"\0") if p]
    selected=[p for p in files if p.lower().endswith((".md",".html"))]
    texts={}; errors=[]
    for p in selected:
        try: texts[p]=Path(p).read_bytes().decode("utf-8")
        except (UnicodeError,OSError) as exc: errors.append({"file":p,"error":str(exc)})
    titles=canonical_titles(files,texts)
    report={"baseline":git("rev-parse","HEAD").decode().strip(),"scope":"Tracked .md and .html; no .txt writes; conservative public quotation-bearing reading editions; original destinations unchanged","files_inventory":len(selected),"files_read":len(texts),"markdown":sum(p.endswith(".md") for p in texts),"html":sum(p.endswith(".html") for p in texts),"known_page_routes":len(titles),"quote_bearing_files":0,"errors":errors,"changed":[],"skipped":[]}
    skipped_counts=collections.Counter()
    for path,s in texts.items():
        out,edits,skipped,attributed=audit(path,s,titles)
        report["quote_bearing_files"]+=int(attributed)
        if edits:
            report["changed"].append({"file":path,"count":len(edits),"edits":edits})
            if args.write:
                assert path.endswith((".md",".html"))
                Path(path).write_bytes(out.encode("utf-8"))
        if skipped:
            report["skipped"].append({"file":path,"count":len(skipped),"items":skipped})
            skipped_counts.update(x["reason"] for x in skipped)
    report["changed_files"]=len(report["changed"])
    report["display_replacements"]=sum(x["count"] for x in report["changed"])
    report["skipped_reasons"]=dict(skipped_counts)
    dest=Path(".github/reports/project-link-display-audit-2026-12-02.json")
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k not in ("changed","skipped")},ensure_ascii=False,indent=2))
    print("Changed files:",json.dumps([(x["file"],x["count"]) for x in report["changed"]],ensure_ascii=False))
    if errors: raise SystemExit("Some source files could not be decoded; inspect the report.")

if __name__=="__main__":
    main()
