#!/usr/bin/env python3
"""Normalize the Neutral Arbiter Paradox title in rendered public reading pages.

Preserve URLs, anchor IDs, raw source files and preformatted or executable data.
Used before project hyperlink attribution and public search indexing.
"""
import re
from html.parser import HTMLParser

NAME = "Neutral Arbiter Paradox"
LABEL = NAME + "™"
URL = "https://deepethics.github.io/ACCM-Deep-Ethics-Project/NEUTRAL-ARBITER-PARADOX/"
MATCH = re.compile(re.escape(NAME) + r"(?:™)?")
ENTITY = re.compile(r"(?:&trade;|&#0*8482;|&#x0*2122;)", re.I)
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
PROTECTED = set("script style pre code kbd samp textarea template svg math".split())
PLAIN = {"title", "option", "select", "button"}

class References(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.offsets = [0, *(m.end() for m in re.finditer(r"\n", source))]
        self.stack = []
        self.edits = []
        self.feed(source)
        self.close()

    def handle_starttag(self, name, attrs):
        if name not in VOID:
            self.stack.append(name)

    def handle_startendtag(self, name, attrs):
        pass

    def handle_endtag(self, name):
        if name in self.stack:
            # Tolerate optional/missing end tags without treating a subsequent
            # paragraph as part of an already closed link.
            while self.stack.pop() != name:
                pass

    def handle_data(self, data):
        if NAME not in data or PROTECTED.intersection(self.stack):
            return
        line, col = self.getpos()
        offset = self.offsets[line - 1] + col
        for match in MATCH.finditer(data):
            start, end = offset + match.start(), offset + match.end()
            if not match[0].endswith("™"):
                entity = ENTITY.match(self.source, end)
                if entity:
                    end = entity.end()
            inside_link = "a" in self.stack
            inside_bold = bool({"strong", "b"}.intersection(self.stack))
            replacement = LABEL
            if not PLAIN.intersection(self.stack):
                if not inside_bold:
                    replacement = "<strong>" + replacement + "</strong>"
                if not inside_link:
                    replacement = '<a href="' + URL + '">' + replacement + '</a>'
            if self.source[start:end] != replacement:
                self.edits.append((start, end, replacement))

def transform(source):
    edits = References(source).edits
    result = source
    for start, end, replacement in reversed(edits):
        result = result[:start] + replacement + result[end:]
    return result, len(edits)

def self_test():
    sample = ('<html><head><title>' + NAME + '</title>'
              '<script>const x="' + NAME + '";</script></head><body>'
              '<a href="#v-029">' + NAME + '</a>'
              '<a href="/NEUTRAL-ARBITER-PARADOX/?q=1#x"><strong>' + NAME + '™</strong></a>'
              '<p id="old">' + NAME + ' &amp; <strong>' + NAME + '&trade;</strong></p>'
              '<pre>' + NAME + '</pre><code>' + NAME + '</code>'
              '<p><a href="/x">See ' + NAME + '</a></p></body></html>')
    result, count = transform(sample)
    assert count == 5, (count, result)
    assert '<title>' + LABEL + '</title>' in result
    assert '<a href="#v-029"><strong>' + LABEL + '</strong></a>' in result
    assert 'href="/NEUTRAL-ARBITER-PARADOX/?q=1#x"' in result
    assert '<p id="old"><a href="' + URL + '"><strong>' + LABEL + '</strong></a>' in result
    assert '&trade;' not in result and LABEL + '™' not in result
    assert '<pre>' + NAME + '</pre><code>' + NAME + '</code>' in result
    assert '<script>const x="' + NAME + '";</script>' in result
    assert '<a href="/x">See <strong>' + LABEL + '</strong></a>' in result
    assert transform(result) == (result, 0), result

if __name__ == "__main__":
    self_test()
