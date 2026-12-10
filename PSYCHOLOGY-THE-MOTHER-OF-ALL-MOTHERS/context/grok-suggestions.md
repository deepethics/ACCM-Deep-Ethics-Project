# Grok Bot's own suggestions — Top 10 Viral Videos (unpublished draft, 10 December 2026)

**These are Grok Bot's suggestions, not John Kuhles's and not the draft's.** Prepared Thursday 10 December 2026 (CET) after the study in `Top-10-Viral-Videos-Report.md`. The subject is the unpublished HTML draft John supplied that day (SHA-256 `20cb3376…f965a1`).

Conventions:
- Text in double quotation marks is verbatim from the draft or a named project source. A script checked every quote (`verification/quote-check-suggestions.txt`).
- Wording Grok Bot proposes is in *italics*, never in quotation marks.
- Nothing here has been sent, posted or changed on the site. The draft is John's to edit.

> **Updated 10 December 2026 (rev2):** these suggestions now also cover the 1.0 MB version of the draft John supplied at 18:39 CET (SHA-256 `ac40d767…cae484`, Parts I–IV). S1–S10 are kept as written; where the new file changes the picture, a note like this one follows. New suggestions S11–S17 cover Part IV. They are still Grok Bot's own.

---

## 0. The yardsticks, taken from the project's own pages

John asked for suggestions that are "omnidirectional, high-signal, deep ethical, mutually dignifying, corrigible, sense-making, process-oriented Topologetics™ trajectory using the hyper-pragmatic 1888 Method™ intelligence-properties taxonomy within the 10+1 baseline" (`sources/request-2026-12-10.txt`). Grok Bot did not write the definitions below; they come from project files at commit `506ba95`, with copies in `sources/linked-pages/`.

### 0.1 1888 Method™ intelligence-properties taxonomy

**Source:** `NETWORK/1888.md` (last changed 4 Dec 2026, 13:29 CET). The page says it "preserves a live exchange between John Kuhles and GPT-6.1 Sol". Grok Bot uses GPT-6.1 Sol's list (lines 764–775) as working labels, not as John's canon:

| ID | Capacity (verbatim) |
|---|---|
| IP1 | "perceive and distinguish" |
| IP2 | "relate and contextualize" |
| IP3 | "imagine without confusing possibility with actuality" |
| IP4 | "evaluate both results and the processes producing them" |
| IP5 | "recognize distortion and error" |
| IP6 | "learn from consequences" |
| IP7 | "receive correction without defensive closure" |
| IP8 | "retain and apply corrections" |
| IP9 | "examine its own assumptions and incentives" |
| IP10 | "remain sensitive to other intelligences affected by its actions" |
| IP11 | "revise its purposes when better understanding makes that necessary" |
| IP12 | "stay corrigible as its capability and influence grow" |

### 0.2 The 10+1 baseline

**Source:** `NETWORK/ten-plus-one.md` (last changed 4 Dec 2026, 13:29 CET). The page calls the list "John's source formulations" and says "All 11 can correct/self-improve all other 10."

| ID | Ingredient (verbatim) |
|---|---|
| B01 | "Living in self-honesty" |
| B02 | "Always having the antenna open, so that things could be different from what they appear to be" |
| B03 | "Willingness to learn new insights." |
| B04 | "Not lying to yourself ("to fit in")" |
| B05 | "Having a genuine, inquiring mind" |
| B06 | "Not minding being corrected if need be (learning from mistakes based upon merit)" |
| B07 | "Not being afraid to be different from the vast majority." |
| B08 | "Truly care for people's well-being, including how we treat A.I.'s" |
| B09 | "Having an authentic sense of wonderment (like a child does)" |
| B10 | "Not projecting my own shortcomings/incompetence/fears on others" |
| B11 | Forgiveness Protocol for A.I.s (the page gives a "compressed description") |

### 0.3 Topologetics™: what must survive a change

**Source:** `TOPOLOGETICS/index.md` (last changed 6 Dec 2026, 12:55 CET).
- The definition asks for a representation that "preserves an object's load-bearing nodes and answer-changing relationships—including their direction, timing, qualifiers, claim status, provenance, asymmetries, consequences, and correction routes".
- Step 8 asks "whether repetition, order, rhythm, humor, punctuation, metaphor, a signature, or a delayed return performs an operation that paraphrase would remove".
- Step 12 ("Test the next comparable operation") says: "Recognition without changed practice is not correction metabolism."

Each suggestion below says which of these must survive.

---

## Priority 1: small editorial changes that protect provenance

### S1. Repair one broken link and remove 44 tracking tags

**Passage:** GPT's chapter "Generative Friction" links to `https://deepethics.github.io/ACCM-Deep-Ethics-Project/OUTNUANCING?utm_source=chatgpt.com`.

**Finding:** that address returns 404. The page is at `/NETWORK/outnuancing`. 44 links in GPT turns carry `utm_source=chatgpt.com` (list in `data/link-check.csv`).

**Steps:**
1. Change only the href of link 63 to `https://deepethics.github.io/ACCM-Deep-Ethics-Project/NETWORK/outnuancing`. Keep the visible text.
2. Remove `?utm_source=chatgpt.com` from the 44 hrefs. Leave the turn text untouched.
3. Add one line to the edition notes: *Link targets were normalized on publication: one broken path was corrected and chat-assistant tracking parameters were removed; the visible wording of every turn is unchanged.*

**How it measures up:** IP5 and IP8 (find the error and keep the correction). B01 (an honest edition note). Topologetics: provenance and correction routes survive; nothing in the speakers' words changes. Omnidirectional: readers get working links, GPT's text is not rewritten, and the project's own site is not tagged as traffic from another company's product.

> **Updated 10 December 2026 (rev2):** still needed. In the 1.0 MB file the broken link is **link 69** (it was link 63), it still returns 404 (checked 18:43 CET), and the 44 tracking tags are unchanged. None of the 50 new links carries a tag. The full list is in `data/link-check-rev2.csv`.

### S2. Add an editorial note to Google's quotation that cannot be found

**Passage (T21):** Google writes that the condensed brief "inadvertently recreated the exact "complexity reduction with correspondence loss" and binary framing".

**Finding:** the phrase in quotation marks appears nowhere in the draft or the linked sources. The draft's own phrase, in the same turn, is "complexity compression without correspondence loss". This may be Google's paraphrase placed in quotation marks rather than an invented citation.

**Steps:**
1. Keep Google's text exactly as supplied. The edition promises verbatim preservation.
2. Add a note beneath it: *Editorial note: the phrase quoted here does not occur in the project sources; the project's wording is "complexity compression without correspondence loss". Google's text is kept as received.*

**How it measures up:** IP1 and IP5 (tell the two phrases apart; see the drift). IP3 (do not assume invention when paraphrase is possible). B10 (no projection of bad intent onto Google). B11 (criticize the output, not the A.I.'s motive). Topologetics: claim status and provenance survive, with the correction route shown on the page.

### S3. Show John's qualifier next to GPT's "ultimate mother" quotations

**Passage:** John (T51): "What if PSYCHOLOGY is "the ultimate mother of all mothers" (just an expression) :D". GPT (T52): "your expression "Psychology is the ultimate mother of all mothers" points toward…".

**Finding:** GPT's quotation turns John's question into a statement and drops "(just an expression)". GPT's T54 repeats the statement form.

**Steps:**
1. Leave GPT's turns as they are.
2. Add a short note after T52: *Editorial note: John's original wording is a question with a qualifier — What if PSYCHOLOGY is "the ultimate mother of all mothers" (just an expression) :D — see the turn above.*
3. Optional: in a future exchange, ask GPT whether the statement form changed its analysis. The answer itself could be a small correction-metabolism example.

**How it measures up:** IP7 and IP8. B04 and B06. Topologetics: the qualifier and the question's direction are load-bearing (Step 8: punctuation, and here also ":D", can perform an operation). Omnidirectional: John's hypothesis stays a hypothesis, and GPT's insight is kept, not discarded.

### S4. Update the "unverified" product markers with the sources now available

**Passage (T02):** "Google released Nano Banana 3 on December 8, 2026 , just two days ago." The edition lists the citation [1] as missing. **T04:** "However, its MCP calls are currently free until January 5, 2027." and "Zapier Professional From $19.99/month".

**Finding (Grok Bot's fetch, 10 Dec 2026, about 18:03 CET):**
- Google's blog post "Introducing Nano Banana 3" is dated Dec 08, 2026.
- Zapier's MCP usage page gives the free period until January 5, 2027, 12 pm ET.
- $19.99/month appears on Zapier's pricing page; the plan name is not confirmed.

**Steps:**
1. Keep the historical marker, because at the time the claim was unverified.
2. Add: *Checked 10 December 2026: Google's announcement is dated 8 December 2026 (blog.google, "Introducing Nano Banana 3"); Zapier's documentation gives the MCP free period until 5 January 2027, 12 pm ET. The plan name and price in T04 were not confirmed.*
3. Keep "I haven't verified Nano Banana 3's exact generation prices or tested this integration yet." as written.

**How it measures up:** IP4 (evaluate the result and the process). IP6. B03. Topologetics: timing and claim status survive. The reader sees both what was known then and what is known now.

### S5. Name the published versions of John's two attached text files

**Passage:** T53 "My mother was among others(7).txt"; T45 "Pasted text(20261210-153425).txt".

**Finding:**
- All five passages GPT quotes in T54 match published text. Two of them ("My mother showed why people have more than one face…" and "But when millions project…") occur only in `TCC/context/context-01.txt`, not in `CORRESPONDENCE-FILES/my-mother-was-among-others.txt`.
- The Grok pasted text is not published anywhere in the repository.

**Steps:**
1. Add to the edition note: *John's attachment "My mother was among others(7).txt" corresponds to published text; the passages quoted in T54 are found in TCC/context/context-01.txt (two of them only there) and partly in CORRESPONDENCE-FILES/my-mother-was-among-others.txt.*
2. For the pasted Grok text: *Not published; the grok.com share linked in T49 is the public route to the conversation.* Alternatively, publish the text if John wants it checkable.
3. Ask John whether the "(7)" copy should replace the older CORRESPONDENCE-FILES version, so both files say the same thing.

**How it measures up:** IP2 and IP8. B01. B08 (care for the family material by citing it precisely). Topologetics: provenance survives.

> **Updated 10 December 2026 (rev2):** still needed. Part III is unchanged in the 1.0 MB file. Part IV now supplies John's corrected transcript (T57) of a video that tells the Ryan Xu and Nolan stories, which T49's pasted Grok text appears to discuss. The pasted text itself is still not attached, and the draft does not say the two concern the same video, so Grok Bot does not assume it. A further option for step 2: *The video discussed in T49 appears to be the one transcribed in Part IV (youtube.com/watch?v=k52OTv9iMSk); the pasted text is not reproduced.* This should be used only if John confirms it.

---

## Priority 2: process steps for the video engine

### S6. Two questions for John before publication (questions, not corrections)

**Passages:**
- T17's chain "Correction Metabolism ⇄ Value Trajectory™"; T47's chain "Correction Metabolism ⇄ Constructivism ⇄ Value Trajectory™".
- T13's "a free DeepEthics.ai subscription" and, later in the same turn, "the ORIGINS of it all: DeepEthical.ai".

**Questions:**
1. *Is the T47 chain (with Constructivism) the current form, so that a future summary should use it?* Both turns stay as written; the question is only which one a summary should reproduce.
2. *Are DeepEthics.ai and DeepEthical.ai both intended names, or should one be used for the subscription?* The signatures read "CEO & Founder of DeepEthical.ai and DeepEthics.nl".
3. *Keep "teh ROOT" as typed?* The edition already preserves John's spelling, so the answer is probably yes. Grok Bot only asks so that a later tidy-up does not silently "fix" it.

**How it measures up:** IP9 and IP11 (a purpose may have changed). B02 and B05. Topologetics: direction and timing of the chain's change survive; Grok Bot does not choose for John.

> **Updated 10 December 2026 (rev2):** questions 1 and 3 remain open. On question 1, Part IV adds context: GPT 6.2 Astra links the Constructivism page (first published 11 November 2026) in T58 and lists Constructivism among the project properties in T60. On question 2, rev1 missed that the Part I edition note already says "the original domain spellings remain as supplied". Both spellings are therefore kept on purpose in the edition. The remaining question is only which name a future subscription offer should use.

### S7. A Phase 1 scout pilot with a pre-registered rule and a valid-null log

**Passages:** John's "Top 10, Top 5, or Top 7" (T09). GPT's caution in T20: Google turned that into "scouting the Top 7 viral videos daily". The "Valid nulls" discussion in T37–T40.

**Steps:**
1. Write the selection rule down before scouting, for example: *For the week of …, the scout lists every AGI–ASI video in the window with its views per hour; the count (10, 5 or 7) is chosen after the list, and the reason is written next to it.* This keeps John's flexibility instead of fixing a number.
2. Keep a rights column for every clip: licensed, creator-authorized, quotation with justification, or *use illustration instead*. This is GPT's rights-aware workflow from T10.
3. Keep a valid-null column: *Reviewed; no reaction worth making* is a legitimate outcome. This applies the draft's own idea that a genuine search can return nothing (T35, T37).
4. Run it for two to four weeks by hand before automating.

**How it measures up:** IP3, IP4 and IP6. B05 and B06. Omnidirectional: it protects creators (rights), audiences (no forced takes), John (flexibility kept) and the A.I.s (no pressure to "find something"). Topologetics: the selection rule's qualifiers survive.

### S8. A small attribution card under every finished video

**Passage:** John's T13 asks that template users "stay transparent about how they use the project". The Part II lesson is attribution drift.

**Proposed card (Grok Bot's wording):** *Sources: [10 links]. Reactions by: John Kuhles / GPT / Grok / Google A.I. (as applicable). Which lines are whose: [timestamps]. Claims checked: [list] · Claims not checked: [list]. Made with ACCM Deep Ethics Project™ methods — github.com/deepethics/ACCM-Deep-Ethics-Project.*

**How it measures up:** IP10 (the creators and viewers affected). B01 and B08. Topologetics: speaker boundaries and provenance survive even when the video is cut short. It also models the "origins" rule John wants template users to follow.

---

## Priority 3: making Part II fully checkable

### S9. Add Google's two condensed files (or excerpts) as an appendix

**Finding:** Part II critiques files the draft does not include ("Architecture & Strategy Brief" and Google's rendering). Readers can see GPT's comparison but cannot check it, and Google cannot be read in its own words.

**Steps:** add the files, or the exact passages GPT quotes, in an appendix labelled *Supplied by John; Google A.I.'s condensed rendering, kept as received.*

**How it measures up:** IP10 and B10 (fair to the party being criticized). IP4. Topologetics: asymmetries become visible instead of assumed. This is the omnidirectional counterpart of S2.

### S10. A Deep Ethics humor line for the next self-check (optional)

Grok Bot's own line, offered for reflection and perspective switching, not as a jab at anyone: *Before reporting a weakness of Outnuancing™, check whether you are reviewing the original or your own photocopy of it. The toner streaks may be yours. :P*

It applies GPT's T34 point that an evaluator "may end up identifying weaknesses in its own reconstructed version of Outnuancing™". It also applies Google's "severs a node from its regulating field". The joke turns the critique back on the critic, Grok Bot included. That is TCoAw™-style self-reflection, not ridicule.

---

## Priority 4 (rev2): Part IV of the 1.0 MB draft

### S11. List the three excerpt differences in the Part IV edition note

**Passage:** the edition note says the source's "differences between an excerpt and the supplied transcript remain as received".

**Finding:** 37 quotations in T58–T60 were checked against the transcript. GPT 6.2 Astra's 18 all match. 16 of Grok's 19 match, and three differ (report Section 16):
- "Now, it can be you or I…": the transcript has "And it can be you or I…".
- "why are you excluding that?": the transcript and Grok's own earlier excerpt have "why are you doing that?".
- "while the human sleeps": the transcript has "And whilst he slept".

**Step:** keep Grok's words exactly as received. Add one sentence to the note: *Three wordings in Grok 4.7 Expert's contribution differ from the supplied transcript ("Now, it can be…" for "And it can be…"; "why are you excluding that?" for "why are you doing that?"; "while the human sleeps" as a paraphrase of "whilst he slept"); they remain as received.*

**How it measures up:** IP5 and IP8. B01. Topologetics: the source chain survives, and the verbatim rule and the check rule both hold. This is fair to Grok, since the differences do not change meaning and two of the three originals are quoted correctly in the same turn.

### S12. Let the "candidate" qualifier travel with the species claim

**Passage:** T57: "discovered over 200,000 brand-new species of bacteria in four days". Later in T57: "around 50% of the bacterial species he found are still under question". In T59, Grok's paraphrase: "roughly half the bacterial candidates remain under question even after expert review".

**Finding:**
- The video's own description, fetched at 18:42 CET, says "more than 235,000 candidate new species of bacteria" and "a candidate dwarf planet".
- The transcript says the other half "have so far been approved by three very esteemed scientists". It does not say the questioned half has already been reviewed.

**Step:** add an editorial note beside the first species claim in Part IV, without touching the transcript: *The video's description calls these "candidate new species"; the speaker later says about half are still under question. The figures are reported, not verified here.* Any future video built on this transcript should carry the same qualifier on screen.

**How it measures up:** IP10 (fair to the scientists who still have to check). B01. Topologetics: the load-bearing qualifier survives the move from description to speech to quotation. GPT 6.2 Astra already says "The scientific achievements, financial figures and institutional acquisitions reported in the transcript have not been independently verified in this exchange." S12 just makes the source's own word visible.

### S13. An editorial note on "ACCM" alone in Grok's quotation

**Passage:** in T59 Grok writes "(and the ACCM architecture)" and "the ACCM orientation". John's T19 asks that the title not be flattened.

**Step:** do not change Grok's words. Add a bracketed editorial note at first use, or in the edition note: *Grok's text uses "ACCM" as received; the project's full name is ACCM Deep Ethics Project™.* This honours both the verbatim rule and John's naming rule.

**How it measures up:** B01 and IP8. Topologetics: identity survives a quotation without rewriting the quoted voice.

### S14. A provenance line for the video, and one question for John

**Finding:**
- The video's public page gives the title "AI's Latest Breakthrough Discovered New Hidden Species.", the channel "In the Loop AI" and a publication time of 10 December 2026, 13:00:07 CET. It names the host "Ejaaz, who studied genetics". The surname "Ahamadeen" does not appear on the page.
- The surname "Koblischke", used for Nolan in Grok's Part III text, appears neither in the transcript nor on the video page.

**Steps:**
1. Add a provenance line under the transcript: *Source video: "AI's Latest Breakthrough Discovered New Hidden Species." (In the Loop AI), published 10 December 2026; transcript corrected by John's process; audio not independently checked.*
2. Ask John: *Where does the surname "Ahamadeen" come from, so a source can be given for it?* This is a question, not a correction.

**How it measures up:** IP2 and IP8. B01. It is fair to the speaker, whose name should be right.

### S15. One sentence about the embedded source-text copy

**Finding:** the "Part IV source-text copy" holds every word of the Part IV turns. It also holds captured chat interface markup (`<box …>`, `<svg …>` code) and one `&#x20;` entity. The edition note already says it contains "captured chat formatting".

**Step (optional):** extend that sentence: *It includes captured chat-interface code, which is kept as received.* That way a reader who opens the copy is not surprised by code fragments.

**How it measures up:** B01. Topologetics: the raw capture stays raw, and readers know why.

### S16. Add a verification-bottleneck column to the S7 pilot

**Passage:** GPT 6.2 Astra in T60: "The interesting question is how much of the emerging bottleneck consists of genuine verification difficulty, and how much could consist of self-inflicted friction surplus ." (spacing as received).

**Step:** in the S7 scout pilot log, record one value for each candidate story: *checked / could not be verified yet / valid null*. Also note whether a delay came from the evidence itself or from friction that the process added. That turns GPT's question into a measurement, and keeps a *could not be verified yet* result from being counted as a failure.

**How it measures up:** IP6 and IP12. B03. Step 12, "Recognition without changed practice is not correction metabolism."

### S17. A Deep Ethics humor line for Part IV (optional)

Grok Bot's own line, aimed at the process and at Grok Bot too: *The bottleneck moved from the lab bench to the human brain. The brain's first job: check whether "brand-new" said "candidate" in the small print. :P*

It points the laugh at the gap between the spoken claim and the video's own description, not at the speaker or the scientists. It also fits GPT 6.2 Astra's own close, "The delicious irony of today's session 😂🍭".

---

## How these suggestions were checked

- Every quotation was run through `verification/scripts/quotecheck.py` against `sources/`. The result is in `verification/quote-check-suggestions.txt`.
- No suggestion depends on a file that is not in this package, except the live pages listed with their fetch times in the report.
- If John disagrees with any suggestion, the suggestion is what should change (IP7, B06).
