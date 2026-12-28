#!/usr/bin/env python3
"""Build a first-party literal full-text index of the actual public site."""
import argparse, collections, hashlib, json, os, re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote

BLOCK = set("address article aside blockquote br dd div dl dt figcaption figure footer h1 h2 h3 h4 h5 h6 header hr li main nav ol p pre section table td th tr ul details summary".split())
SKIP = {"script","style","template","noscript","svg","iframe"}
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
CHROME = {"site-header","site-footer","accm-header-inner","accm-pdf-service-host","accm-download-services","accm-source-format-links","accm-sidebar","accm-alphabetical-sidebar"}
def clean(s): return re.sub(r"\s+", " ", s).strip()

class Reader(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.stack=[]; self.title=[]; self.all=[]; self.main=[]; self.preferred=[]; self.noindex=False; self.redirect=False
        self.feed(source); self.close()
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); classes=set((a.get("class") or "").split())
        if tag=="meta":
            if (a.get("name") or "").lower() in {"robots","googlebot"} and "noindex" in (a.get("content") or "").lower(): self.noindex=True
            if (a.get("http-equiv") or "").lower()=="refresh": self.redirect=True
        parent=self.stack[-1] if self.stack else ("",False,False,False,False)
        hide=parent[1] or tag in SKIP or bool(classes&CHROME) or "hidden" in a or a.get("aria-hidden")=="true" or tag=="nav"
        main=parent[2] or tag=="main" or a.get("role")=="main"
        preferred=parent[3] or "accm-main-column" in classes
        title=parent[4] or tag=="title"
        if tag in BLOCK and not hide: self.add("\n",main,preferred)
        if tag not in VOID: self.stack.append((tag,hide,main,preferred,title))
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag,attrs)
        if tag not in VOID: self.handle_endtag(tag)
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1,-1,-1):
            if self.stack[i][0]==tag:
                entry=self.stack[i]
                if tag in BLOCK and not entry[1]: self.add("\n",entry[2],entry[3])
                del self.stack[i:]; break
    def add(self,data,main,preferred):
        self.all.append(data)
        if main:self.main.append(data)
        if preferred:self.preferred.append(data)
    def handle_data(self,data):
        tag,hide,main,preferred,title=self.stack[-1] if self.stack else ("",False,False,False,False)
        if title: self.title.append(data)
        elif not hide and not any(x[0]=="head" for x in self.stack): self.add(data,main,preferred)
    def content(self): return clean("".join(self.preferred)) or clean("".join(self.main)) or clean("".join(self.all))

def build(root):
    docs=[]; excluded=[]; errors=[]; total=0
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in {".html",".htm",".txt"}: continue
        rel=p.relative_to(root).as_posix()
        if rel.startswith(("SEARCH/","assets/search-index/")):
            excluded.append([rel,"search interface/index"]); continue
        if rel.startswith("GPT-QUESTION-INVENTORY/"):
            excluded.append([rel,"legacy questions inventory route"]); continue
        if any(part.startswith(".") or part=="_upstream" for part in p.relative_to(root).parts):
            excluded.append([rel,"hidden/infrastructure"]); continue
        try:
            raw=p.read_bytes(); s=raw.decode("utf-8-sig")
        except (UnicodeError,OSError) as exc:
            errors.append([rel,str(exc)]); continue
        kind="TXT" if p.suffix.lower()==".txt" else "HTML"
        if kind=="HTML":
            parser=Reader(s)
            if parser.noindex or parser.redirect:
                excluded.append([rel,"noindex or redirect"]); continue
            body=parser.content(); title=clean("".join(parser.title)) or p.stem
        else: body=clean(s); title=p.name
        if not body:
            excluded.append([rel,"no extractable text"]); continue
        route=rel[:-len("index.html")] if rel.endswith("/index.html") or rel=="index.html" else rel
        docs.append({"path":rel,"url":quote(route,safe="/"),"title":title,"kind":kind,"text":body,"sha256":hashlib.sha256(raw).hexdigest()})
        total+=len(body)
    return docs,excluded,errors,total

def test():
    r=Reader("<html><head><title>Test</title></head><body><header class='site-header'>noise</header><main><div class='accm-main-column'><p>John: exact <b>phrase</b></p><pre>Grok: another line</pre><script>noise</script></div></main></body></html>")
    assert r.content()=="John: exact phrase Grok: another line",r.content()
    assert clean("".join(r.title))=="Test"
    assert Reader('<meta name="robots" content="noindex">').noindex
    assert Reader('<meta http-equiv="refresh" content="0;url=x">').redirect

def main():
    a=argparse.ArgumentParser();a.add_argument("site",type=Path);args=a.parse_args();test()
    root=args.site.resolve()
    if not (root/"index.html").is_file(): raise SystemExit("Missing rendered site")
    docs,excluded,errors,total=build(root)
    if not docs or not any(d["kind"]=="TXT" for d in docs): raise SystemExit("Expected HTML and TXT public corpus")
    out=root/"assets/search-index";out.mkdir(parents=True,exist_ok=True)
    # Smaller first-party shards; no query is ever sent to the server.
    shards=[]
    for i in range(0,len(docs),24):
        name=f"part-{i//24:04d}.json"
        data=json.dumps(docs[i:i+24],ensure_ascii=False,separators=(",",":")).encode()
        (out/name).write_bytes(data);shards.append({"file":name,"documents":len(docs[i:i+24]),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
    manifest={"version":1,"built_utc":datetime.now(timezone.utc).isoformat(),"source_commit":os.getenv("GITHUB_SHA","unknown"),"documents":len(docs),"formats":dict(collections.Counter(d["kind"] for d in docs)),"characters":total,"shards":shards,"excluded":excluded,"errors":errors,"method":"Literal case-insensitive Unicode text search; whitespace collapsed; visible extracted HTML and UTF-8 TXT; repeated shared navigation removed where identifiable. No speaker attribution inferred."}
    (out/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({k:v for k,v in manifest.items() if k not in {"shards","excluded","errors"}},ensure_ascii=False))
    print(f"Shards: {len(shards)}; exclusions: {len(excluded)}; decode/read errors: {len(errors)}")
    # Both deployment workflows call this shared post-Jekyll step. Generate
    # aliases after indexing, so copies never inflate the search corpus.
    from build_clean_html_routes import generate, self_test
    self_test()
    generate(root, Path(__file__).resolve().parents[2])
if __name__=="__main__":main()
