# Changes since rev1 — Top 10 Viral Videos (unpublished draft)

Prepared by Grok Bot on Thursday 10 December 2026, from 18:39 CET. **Rev1** is the study of the 849 KB draft (869,279 bytes, SHA-256 `20cb3376…f965a1`, received 17:56 CET). **Rev2** adds the 1.0 MB draft (1,072,141 bytes, SHA-256 `ac40d7672516f5cab8a615d74d0e84b2eff07805529d21072294f81384cae484`, received 18:39 CET). Both drafts are unpublished and supplied by John. Both HTML files are in `sources/attachment/`. Item by item, the changes are in `data/changes-since-rev1.csv`.

## 1. What changed in the draft

- **Parts I–III are untouched.** All 56 earlier speaker turns are word for word identical and in the same order. The three earlier edition notes are unchanged. The full text diff is in `sources/attachment/text-diff-rev1-to-rev2.txt`.
- **Part IV is new:** "Independent human–A.I. research: the current-session exchanges". It has three chapters (29–31) and a closing request, 8,920 words in 5 turns:
  - **T57:** John supplies a corrected transcript of a YouTube video by Ejaaz (4,259 words in 34 paragraphs), with the request "Extract quotes made by Ejaaz Ahamadeen in this video transcript that actually explain the dynamics of me and our project very well... almost like a universal new template interface humans have :)".
  - **T58:** GPT 6.2 Astra selects quotations and maps them to project pages.
  - **T59:** John shares Grok 4.7 Expert's quotations and analysis.
  - **T60:** GPT 6.2 Astra's further synthesis.
  - **T61:** John asks to add these turns "verbatim (but with a better layout)".
- **A fourth edition note** ("About Part IV: verbatim wording, renewed layout") and an embedded, downloadable **Part IV source-text copy** (69,188 bytes).
- **Navigation and intro:**
  - "Parts I, II & III" became "Parts I–IV".
  - The intro sentence was rewritten for four parts.
  - Two navigation labels changed.
  - The only text removed is the old intro wording and those navigation labels.
- **Links:** 151 became 198 (50 added, 3 navigation links relabelled). Every new link works.

## 2. Status of the rev1 issues

| Rev1 issue | Status in the 1.0 MB draft |
|---|---|
| Broken link `/OUTNUANCING?utm_source=chatgpt.com` | **Remains** (now link 69, still HTTP 404) |
| 44 `utm_source=chatgpt.com` tags | **Remains** (44; Part IV adds none) |
| Google T21 "complexity reduction with correspondence loss" | **Remains** (turn unchanged) |
| GPT T52/T54 drops "(just an expression)" | **Remains** |
| GPT T26 drops ":P" | **Remains** |
| The two attached text files | **Remain labels only.** Eased in part: the transcript of the video that Part III's Grok exchange appears to discuss (Ryan Xu, the PhD student Nolan) is now in T57. The draft does not say it is the same video, and the pasted Grok text is still absent. |
| Question: Constructivism in the T47 chain | **Open, with context added:** GPT 6.2 Astra links the Constructivism page (published 11 November 2026) in T58 and lists Constructivism in its T60 diagram. |
| Question: DeepEthics.ai vs DeepEthical.ai | **Open. Rev1 corrected:** the Part I edition note already says "the original domain spellings remain as supplied", which rev1 missed. |

## 3. What changed in this study

- The report keeps every rev1 section and sentence. Superseded points carry a dated note: *Updated 10 December 2026 (rev2)*. New Sections 13–22 cover Part IV.
- The suggestions keep S1–S10 with dated notes. S11–S17 are new.
- New data:
  - `quote-check-part4.csv` (37 quotations against the transcript);
  - `link-check-rev2.csv` (198 links);
  - `turns-rev2.csv`;
  - `changes-since-rev1.csv`.
  - `claims.csv` grows from 37 to 55 rows, and three rev1 rows carry dated notes.
- New sources:
  - the 1.0 MB HTML;
  - the decoded Part IV source-text copy;
  - repository sources for the Constructivism and Field Condition pages;
  - a video metadata check (`sources/video-check/`).
- The rev1 zip is kept as `previous/Top-10-Viral-Videos-ACCM-Deep-Ethics-Project-Complete-Extended-v1.zip`.
- A Grok Bot artifact is corrected: rev1's `links-all.csv` cut link texts at 80 characters. The hrefs were complete.
