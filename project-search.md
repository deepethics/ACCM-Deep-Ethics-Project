---
layout: default
title: Project Search
permalink: /SEARCH/
---
<style>
.accm-search{max-width:980px;margin:0 auto}.accm-search h1{font-size:clamp(1.7rem,4vw,2.4rem)}.accm-search label{display:block;font-weight:600;margin:.55rem 0 .25rem}.accm-search input,.accm-search select,.accm-search button{font:inherit;box-sizing:border-box;padding:.55rem .7rem;border:1px solid #8da7b7;border-radius:6px}.accm-search input[type=search]{width:100%;font-size:1.15rem}.accm-search button{cursor:pointer;background:#174f85;color:white}.accm-search .filters{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.75rem;margin:.75rem 0}.accm-search .filters input,.accm-search .filters select{width:100%}.search-result{border-top:1px solid #b8cad5;padding:1rem 0}.search-result h3{margin:0 0 .3rem}.search-meta{font-size:.85rem;overflow-wrap:anywhere;color:#536879}.search-excerpt{background:#f1f6f8;border-left:3px solid #729ba9;padding:.65rem .8rem;white-space:pre-wrap;overflow-wrap:anywhere}.search-excerpt mark{background:#ffdf80;color:#142635}.accm-search pre{white-space:pre-wrap;overflow-wrap:anywhere;max-height:28rem;overflow:auto}.accm-search summary{cursor:pointer}.accm-search [hidden]{display:none!important}.accm-search button:focus-visible,.accm-search input:focus-visible,.accm-search select:focus-visible{outline:3px solid #c4872b;outline-offset:3px}
</style>
<section class="accm-search">
<h1>ACCM Deep Ethics Project™ Search</h1>
<p>Find your own words, John Kuhles's contributions, GPT, Grok, Google A.I. and other speakers in the public HTML and TXT archive. Search actual extracted text, then inspect the original source and speaker attribution.</p>
<form id="search-form" role="search">
<label for="search-query">Keyword or exact phrase</label><input id="search-query" type="search" placeholder="e.g. Rosetta Stone, what did you skip, Grok" required>
<div class="filters">
<div><label for="search-mode">Matching</label><select id="search-mode"><option value="phrase">Exact phrase</option><option value="all">All words / quoted phrases</option></select></div>
<div><label for="search-format">Source format</label><select id="search-format"><option value="all">HTML + TXT</option><option>HTML</option><option>TXT</option></select></div>
<div><label for="search-order">Order</label><select id="search-order"><option value="count">Title match, then occurrence count</option><option value="alpha">Alphabetical title</option><option value="path">Source path</option></select></div>
<div><label for="search-scope">Path contains (optional)</label><input id="search-scope" placeholder="e.g. TCC/context"></div>
</div><button type="submit">Search public archive</button>
</form>
<p id="search-status" role="status" aria-live="polite">Ready. The full index loads when you first search.</p>
<div id="search-results"></div><button id="search-more" type="button" hidden>Show next 25 documents</button>
<hr><h2>Search transparency</h2><p>Case-insensitive literal matching with whitespace normalized. Exact phrase mode preserves punctuation; all-words mode requires every term in the same document. No inferred speaker labels: a mention of Grok is not proof Grok authored the surrounding words. HTML and TXT versions may both match. Results are not deduplicated; each source is recoverable. All matching documents are available in batches of 25; each has up to three excerpts initially, with remaining locations expandable. Occurrence counts are literal term counts, not measures of truth, relevance or independent evidence.</p>
<p>The index covers extracted public HTML body text and UTF-8 TXT files in the rendered site, including public sibling portals where present. It excludes redirects, noindex pages, hidden infrastructure, shared navigation where identifiable, scripts, styles and non-text media. PDF contents and image text are outside this first version. Browser-generated content and text inside external embeds may be absent. Queries execute in your browser; no external search engine, analytics or query submission service is used. Static index requests are ordinary site requests. The navigation search uses a URL query parameter to open this page.</p>
<button id="load-coverage" type="button">Load index coverage and audit</button><p id="search-index-summary">Coverage not loaded.</p><details><summary>Full index manifest, exclusions and errors</summary><pre id="search-audit"></pre><p><a href="{{ '/assets/search-index/manifest.json' | relative_url }}">Download index manifest</a> (lists every shard, with checksums).</p></details>
<noscript>JavaScript is required for browser-local search. You can still browse <a href="{{ '/PAGES/' | relative_url }}">All Pages</a>.</noscript>
</section>
<script defer src="{{ '/assets/project-search.js' | relative_url }}"></script>
