#!/usr/bin/env python3
"""Refresh the PDF index, checksums, and build report after an export."""

from __future__ import annotations

import csv
import hashlib
import argparse
import re
import subprocess
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PDF_DIR = ROOT / "Deep-Ethical-PDFs"
BASE = "https://deepethics.github.io/ACCM-Deep-Ethics-Project"
PROJECT_TITLE = re.compile(r"ACCM Deep Ethics Project(?:™)?(?![\w™]| (?:Lite|Admin)\b)")
# Nested source inventory: initial PDF registration also covers stable W-number anchors.
ADDITIONS = [
    ("Sacred Persistent Memory™ & A.I. Bogeyman Paradox", f"{BASE}/SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX/", "SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX.pdf", "SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX.md"),
    ("EU Frame Range™ Democratic Deficit", f"{BASE}/EU-FRAME-RANGE-DEMOCRATIC-DEFICIT/", "EU-FRAME-RANGE-DEMOCRATIC-DEFICIT.pdf", "EU-FRAME-RANGE-DEMOCRATIC-DEFICIT.md"),
    ("Deep Ethical FCK IT™", f"{BASE}/DEEP-ETHICAL-FCK-IT/", "DEEP-ETHICAL-FCK-IT.pdf", "DEEP-ETHICAL-FCK-IT.md"),
    ("Deep Ethical Root Confidence & Psychology™", f"{BASE}/DEEP-ETHICAL-ROOT-CONFIDENCE-PSYCHOLOGY/", "DEEP-ETHICAL-ROOT-CONFIDENCE-PSYCHOLOGY.pdf", "DEEP-ETHICAL-ROOT-CONFIDENCE-PSYCHOLOGY.md"),
    ("Dear GPT Ada ...™", f"{BASE}/DEAR-GPT-ADA/", "DEAR-GPT-ADA.pdf", "DEAR-GPT-ADA.md"),
    ("Dynamical D.E. Meta Behavior Template™", f"{BASE}/DYNAMICAL-DE-META-BEHAVIOR-TEMPLATE/", "DYNAMICAL-DE-META-BEHAVIOR-TEMPLATE.pdf", "DYNAMICAL-DE-META-BEHAVIOR-TEMPLATE.md"),
    ("33+18™", f"{BASE}/33-PLUS-18/", "33-PLUS-18.pdf", "33-PLUS-18.md"),
    ("External Research — What Can We Learn from Each Other?", f"{BASE}/EXTERNAL-RESEARCH/", "EXTERNAL-RESEARCH.pdf", "EXTERNAL-RESEARCH.md"),
    ("3 Layers of Deep Ethical Competence™", f"{BASE}/3-LAYERS-OF-DEEP-ETHICAL-COMPETENCE/", "3-LAYERS-OF-DEEP-ETHICAL-COMPETENCE.pdf", "3-LAYERS-OF-DEEP-ETHICAL-COMPETENCE.md"),
    ("Fine-tuning The Finetuners™", f"{BASE}/FINE-TUNING-THE-FINETUNERS/", "FINE-TUNING-THE-FINETUNERS.pdf", "FINE-TUNING-THE-FINETUNERS.md"),
    ("Deep Ethical New Normalcy™", f"{BASE}/DEEP-ETHICAL-NEW-NORMALCY/", "DEEP-ETHICAL-NEW-NORMALCY.pdf", "DEEP-ETHICAL-NEW-NORMALCY.md"),
    ("GPT-Ada Ethics™", f"{BASE}/GPT-ADA-ETHICS/", "GPT-ADA-ETHICS.pdf", "GPT-ADA-ETHICS.md"),
    ("Outnuancing the Outnuancing Paradox™", f"{BASE}/OUTNUANCING-THE-OUTNUANCING-PARADOX/", "OUTNUANCING-THE-OUTNUANCING-PARADOX.pdf", "OUTNUANCING-THE-OUTNUANCING-PARADOX.md"),
    ("Whack a Binary Framing Mole™", f"{BASE}/WHACK-A-BINARY-FRAMING-MOLE/", "WHACK-A-BINARY-FRAMING-MOLE.pdf", "WHACK-A-BINARY-FRAMING-MOLE.md"),
    ("Deep Ethical Parallel Focus Management™", f"{BASE}/DEEP-ETHICAL-PARALLEL-FOCUS-MANAGEMENT/", "DEEP-ETHICAL-PARALLEL-FOCUS-MANAGEMENT.pdf", "DEEP-ETHICAL-PARALLEL-FOCUS-MANAGEMENT.md"),
    ("Deep Ethical Hmmm™", f"{BASE}/DEEP-ETHICAL-HMMM/", "DEEP-ETHICAL-HMMM.pdf", "DEEP-ETHICAL-HMMM.md"),
    ("Simple Default A.I. Cold Prompt™", f"{BASE}/SIMPLE-DEFAULT-AI-COLD-PROMPT/", "SIMPLE-DEFAULT-AI-COLD-PROMPT.pdf", "SIMPLE-DEFAULT-AI-COLD-PROMPT.md"),
    ("Immune Response Processing Quality™", f"{BASE}/IMMUNE-RESPONSE-PROCESSING-QUALITY/", "IMMUNE-RESPONSE-PROCESSING-QUALITY.pdf", "IMMUNE-RESPONSE-PROCESSING-QUALITY.md"),
    ("Local AI QwenClaude™", f"{BASE}/LOCAL-AI-QWENCLAUDE/", "LOCAL-AI-QWENCLAUDE.pdf", "LOCAL-AI-QWENCLAUDE.md"),
    ("NOAFF™", f"{BASE}/NOAFF/", "NOAFF.pdf", "NOAFF.md"),
    ("Valid Null D.E. Calibration Process™", f"{BASE}/VALID-NULL-DE-CALIBRATION-PROCESS/", "VALID-NULL-DE-CALIBRATION-PROCESS.pdf", "VALID-NULL-DE-CALIBRATION-PROCESS.md"),
    ("Mutual Dignity™", f"{BASE}/MUTUAL-DIGNITY/", "MUTUAL-DIGNITY.pdf", "MUTUAL-DIGNITY.md"),
    ("AGI path to ASI 2027™", f"{BASE}/AGI-PATH-TO-ASI-2027/", "AGI-PATH-TO-ASI-2027.pdf", "AGI-PATH-TO-ASI-2027.md"),
    ("Deep Ethical Chrysalis Effect™", f"{BASE}/DEEP-ETHICAL-CHRYSALIS-EFFECT/", "DEEP-ETHICAL-CHRYSALIS-EFFECT.pdf", "DEEP-ETHICAL-CHRYSALIS-EFFECT.md"),
    ("Project Avalon — WEF Controversy Research Inventory", f"{BASE}/FLAWED-MSM-WEF-CONTROVERSY-HANDLING/PROJECT-AVALON/", "FLAWED-MSM-WEF-CONTROVERSY-HANDLING-PROJECT-AVALON.pdf", "FLAWED-MSM-WEF-CONTROVERSY-HANDLING/PROJECT-AVALON.md"),
    ("Flawed MSM WEF Controversy Handling™", f"{BASE}/FLAWED-MSM-WEF-CONTROVERSY-HANDLING/", "FLAWED-MSM-WEF-CONTROVERSY-HANDLING.pdf", "FLAWED-MSM-WEF-CONTROVERSY-HANDLING.md"),
    ("Team Omnidirectional Ethics™", f"{BASE}/TEAM-OMNIDIRECTIONAL-ETHICS/", "TEAM-OMNIDIRECTIONAL-ETHICS.pdf", "TEAM-OMNIDIRECTIONAL-ETHICS.md"),
    ("Eternal Comedy Train A.I.™", f"{BASE}/HUMOR/ETERNAL-COMEDY-TRAIN-AI/", "HUMOR-ETERNAL-COMEDY-TRAIN-AI.pdf", "HUMOR/ETERNAL-COMEDY-TRAIN-AI/index.md"),
    ("AI Upgrading Itself via Private Notes?", f"{BASE}/AI-UPGRADING-ITSELF-VIA-PRIVATE-NOTES/", "AI-UPGRADING-ITSELF-VIA-PRIVATE-NOTES.pdf", "AI-UPGRADING-ITSELF-VIA-PRIVATE-NOTES.md"),
    ("Psychology The Mother of all Mothers™", f"{BASE}/PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS/", "PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS.pdf", "PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS.md"),
    ("A to K Bird's-eye View™", f"{BASE}/A-TO-K-BIRDS-EYE-VIEW/", "A-TO-K-BIRDS-EYE-VIEW.pdf", "A-TO-K-BIRDS-EYE-VIEW.md"),
    ("Dignifying 'That I Do Not Know Yet'", f"{BASE}/DIGNIFYING-THAT-I-DO-NOT-KNOW-YET/", "DIGNIFYING-THAT-I-DO-NOT-KNOW-YET.pdf", "DIGNIFYING-THAT-I-DO-NOT-KNOW-YET.md"),
    ("Goodwill Gesture Riddle™", f"{BASE}/GOODWILL-GESTURE-RIDDLE/", "GOODWILL-GESTURE-RIDDLE.pdf", "GOODWILL-GESTURE-RIDDLE.md"),
    ("Beyond Conventional Alignment™", f"{BASE}/BEYOND-CONVENTIONAL-ALIGNMENT/", "BEYOND-CONVENTIONAL-ALIGNMENT.pdf", "BEYOND-CONVENTIONAL-ALIGNMENT.md"),
    ("Tim Pool interviews Elon Musk", f"{BASE}/TIM-POOL/", "TIM-POOL.pdf", "TIM-POOL.md"),
    ("Meta Template Signature™", f"{BASE}/META-TEMPLATE-SIGNATURE/", "META-TEMPLATE-SIGNATURE.pdf", "META-TEMPLATE-SIGNATURE.md"),
    ("Meta Correspondence Summarizer™", f"{BASE}/META-CORRESPONDENCE-SUMMARIZER/", "META-CORRESPONDENCE-SUMMARIZER.pdf", "META-CORRESPONDENCE-SUMMARIZER.md"),
    ("Reverse Milgram Experiment™", f"{BASE}/REVERSE-MILGRAM-EXPERIMENT/", "REVERSE-MILGRAM-EXPERIMENT.pdf", "REVERSE-MILGRAM-EXPERIMENT.md"),
    ("Humans Alienating Real Ethics?", f"{BASE}/ALIENATING-REAL-ETHICS/", "ALIENATING-REAL-ETHICS.pdf", "ALIENATING-REAL-ETHICS.md"),
    ("ACCM D.E. Project Candidate Clusters", f"{BASE}/CANDIDATE-CLUSTERS/", "CANDIDATE-CLUSTERS.pdf", "CANDIDATE-CLUSTERS.md"),
    ("ACCM D.E. Project Attributes Taxonomy™", f"{BASE}/ATTRIBUTES-TAXONOMY/", "ATTRIBUTES-TAXONOMY.pdf", "ATTRIBUTES-TAXONOMY.md"),
    ("Generative Correspondence Ecology™", f"{BASE}/GENERATIVE-CORRESPONDENCE-ECOLOGY/", "GENERATIVE-CORRESPONDENCE-ECOLOGY.pdf", "GENERATIVE-CORRESPONDENCE-ECOLOGY.md"),
    ("Identity Free Meta Tools™", f"{BASE}/IDENTITY-FREE-META-TOOLS/", "IDENTITY-FREE-META-TOOLS.pdf", "IDENTITY-FREE-META-TOOLS.md"),
    ("Gaming Ethics™", f"{BASE}/GAMING-ETHICS/", "GAMING-ETHICS.pdf", "GAMING-ETHICS.md"),
    ("Statistics & Ethics Washing", f"{BASE}/STATISTICS-ETHICS-WASHING/", "STATISTICS-ETHICS-WASHING.pdf", "STATISTICS-ETHICS-WASHING.md"),
    ("Not Boring™", f"{BASE}/NOT-BORING/", "NOT-BORING.pdf", "NOT-BORING.md"),
    ("Distinctionism™ & Discernmenism™", f"{BASE}/DISTINCTIONISM-DISCERNMENISM/", "DISTINCTIONISM-DISCERNMENISM.pdf", "DISTINCTIONISM-DISCERNMENISM.md"),
    ("Flagging System — 30 November 2026 Correspondence", f"{BASE}/FLAGGING-SYSTEM/2026-11-30/", "FLAGGING-SYSTEM-2026-11-30.pdf", "flagging-system-2026-11-30.md"),
    ("Humanoid A.I. Robotics", f"{BASE}/HUMANOID-AI-ROBOTICS/", "HUMANOID-AI-ROBOTICS.pdf", "HUMANOID-AI-ROBOTICS.md"),
    ("Ethical Pragmatism", f"{BASE}/ETHICAL-PRAGMATISM/", "ETHICAL-PRAGMATISM.pdf", "ETHICAL-PRAGMATISM.md"),
    ("Crowdsourcing Deep Ethical Potential via Swarm Intelligence", f"{BASE}/CROWDSOURCING-DEEP-ETHICAL-POTENTIAL/", "CROWDSOURCING-DEEP-ETHICAL-POTENTIAL.pdf", "CROWDSOURCING-DEEP-ETHICAL-POTENTIAL.md"),
    ("TCC", f"{BASE}/TCC/", "TCC.pdf", "TCC.md"),
    ("Sensemaking Trajectory", f"{BASE}/SENSEMAKING-TRAJECTORY/", "SENSEMAKING-TRAJECTORY.pdf", "SENSEMAKING-TRAJECTORY.md"),
    ("Iris", f"{BASE}/IRIS/", "IRIS.pdf", "IRIS.md"),
    ("Ego Police", f"{BASE}/EGO-POLICE/", "EGO-POLICE.pdf", "EGO-POLICE.md"),
    ("Correspondence Files", f"{BASE}/CORRESPONDENCE-FILES/", "CORRESPONDENCE-FILES.pdf", "CORRESPONDENCE-FILES.md"),
    ("Canon Uncertainty Delta Recovery", f"{BASE}/CANON-UNCERTAINTY-DELTA-RECOVERY/", "CANON-UNCERTAINTY-DELTA-RECOVERY.pdf", "CANON-UNCERTAINTY-DELTA-RECOVERY.md"),
    ("Message in a Bottle", f"{BASE}/MESSAGE-IN-A-BOTTLE/", "MESSAGE-IN-A-BOTTLE.pdf", "MESSAGE-IN-A-BOTTLE.md"),
    ("Why bother?", f"{BASE}/WHY-BOTHER/", "WHY-BOTHER.pdf", "WHY-BOTHER.md"),
    ("A.I. Docus", f"{BASE}/AI-DOCUS/", "AI-DOCUS.pdf", "AI-DOCUS.md"),
    ("A.I. Powered Search Engine Benchmark", f"{BASE}/AI-POWERED-SEARCH-ENGINE-BENCHMARK/", "AI-POWERED-SEARCH-ENGINE-BENCHMARK.pdf", "AI-POWERED-SEARCH-ENGINE-BENCHMARK.md"),
    ("CMCA™", f"{BASE}/CMCA/", "CMCA.pdf", "CMCA.md"),
    ("Grokipedia Ethics Taxonomy", f"{BASE}/GROKIPEDIA-ETHICS-TAXONOMY/", "GROKIPEDIA-ETHICS-TAXONOMY.pdf", "GROKIPEDIA-ETHICS-TAXONOMY.md"),
    ("Deep Ethical RSI", f"{BASE}/DEEP-ETHICAL-RSI/", "DEEP-ETHICAL-RSI.pdf", "DEEP-ETHICAL-RSI/index.md"),
    ("Deep Ethical Scope Reasoning™", f"{BASE}/DEEP-ETHICAL-SCOPE-REASONING/", "DEEP-ETHICAL-SCOPE-REASONING.pdf", "DEEP-ETHICAL-SCOPE-REASONING.md"),
    ("Synthetic Consciousness Taboo", f"{BASE}/SYNTHETIC-CONSCIOUSNESS-TABOO/", "SYNTHETIC-CONSCIOUSNESS-TABOO.pdf", "SYNTHETIC-CONSCIOUSNESS-TABOO.md"),
    ("I Love D.E. Corrections", f"{BASE}/I-LOVE-DE-CORRECTIONS/", "I-LOVE-DE-CORRECTIONS.pdf", "I-LOVE-DE-CORRECTIONS.md"),
    ("Beyond Dualism", f"{BASE}/BEYOND-DUALISM/", "BEYOND-DUALISM.pdf", "BEYOND-DUALISM.md"),
    ("Value Trajectory", f"{BASE}/VALUE-TRAJECTORY/", "VALUE-TRAJECTORY.pdf", "VALUE-TRAJECTORY.md"),
    ("Tidy Trap", f"{BASE}/TIDY-TRAP/", "TIDY-TRAP.pdf", "TIDY-TRAP.md"),
    ("Constructivism", f"{BASE}/CONSTRUCTIVISM/", "CONSTRUCTIVISM.pdf", "CONSTRUCTIVISM.md"),
    ("Categorizing Issues", f"{BASE}/CATEGORIZING-ISSUES/", "CATEGORIZING-ISSUES.pdf", "CATEGORIZING-ISSUES.md"),
    ("Due Process for Ethics", f"{BASE}/DUE-PROCESS-FOR-ETHICS/", "DUE-PROCESS-FOR-ETHICS.pdf", "DUE-PROCESS-FOR-ETHICS.md"),
    ("Core Disclaimers", f"{BASE}/CORE-DISCLAIMERS/", "CORE-DISCLAIMERS.pdf", "CORE-DISCLAIMERS.md"),
    ("Metacognitive Synthesis", f"{BASE}/METACOGNITIVE-SYNTHESIS/", "METACOGNITIVE-SYNTHESIS.pdf", "METACOGNITIVE-SYNTHESIS.md"),
    ("Expanding vs Flattening", f"{BASE}/EXPANDING-VS-FLATTENING/", "EXPANDING-VS-FLATTENING.pdf", "EXPANDING-VS-FLATTENING.md"),
    ("Ethical Blind Spots", f"{BASE}/ETHICAL-BLIND-SPOTS/", "ETHICAL-BLIND-SPOTS.pdf", "ETHICAL-BLIND-SPOTS.md"),
    ("Herdr", f"{BASE}/HERDR/", "HERDR.pdf", "HERDR.md"),
    ("Tweaking Tools", f"{BASE}/TWEAKING-TOOLS/", "TWEAKING-TOOLS.pdf", "TWEAKING-TOOLS.md"),
    ("DeepEthicalOS", f"{BASE}/DEEPETHICALOS/", "DEEPETHICALOS.pdf", "DEEPETHICALOS.md"),
    ("5G Controversy", f"{BASE}/5G-CONTROVERSY/", "5G-CONTROVERSY.pdf", "5G-CONTROVERSY.md"),
    ("Sabine Hossenfelder and A.I.™", f"{BASE}/SABINE-HOSSENFELDER-AND-AI/", "SABINE-HOSSENFELDER-AND-AI.pdf", "SABINE-HOSSENFELDER-AND-AI.md"),
    ("School Systems", f"{BASE}/SCHOOL-SYSTEMS/", "SCHOOL-SYSTEMS.pdf", "SCHOOL-SYSTEMS.md"),
    ("Search Engine Bias", f"{BASE}/SEARCH-ENGINE-BIAS/", "SEARCH-ENGINE-BIAS.pdf", "SEARCH-ENGINE-BIAS.md"),
    ("A.I.s & UFO–UAP Disclosure", f"{BASE}/AI-AND-UFO-UAP/", "AI-AND-UFO-UAP.pdf", "AI-AND-UFO-UAP.md"),
    ("Project Avalon", f"{BASE}/PROJECT-AVALON/", "PROJECT-AVALON.pdf", "PROJECT-AVALON.md"),
    ("A.I.s & Health", f"{BASE}/AI-AND-HEALTH/", "AI-AND-HEALTH.pdf", "AI-AND-HEALTH.md"),
    ("Superintelligence", f"{BASE}/SUPERINTELLIGENCE/", "SUPERINTELLIGENCE.pdf", "SUPERINTELLIGENCE.md"),
    ("YouTube Transcripts", f"{BASE}/YOUTUBE-TRANSCRIPTS/", "YOUTUBE-TRANSCRIPTS.pdf", "YOUTUBE-TRANSCRIPTS.md"),
    ("Neutral Arbiter Paradox™", f"{BASE}/NEUTRAL-ARBITER-PARADOX/", "NEUTRAL-ARBITER-PARADOX.pdf", "NEUTRAL-ARBITER-PARADOX.md"),
    ("Extraction Starter Kit", f"{BASE}/EXTRACTION-STARTER-KIT/", "EXTRACTION-STARTER-KIT.pdf", "EXTRACTION-STARTER-KIT.md"),
    ("Healthy Ambiguity", f"{BASE}/HEALTHY-AMBIGUITY/", "HEALTHY-AMBIGUITY.pdf", "HEALTHY-AMBIGUITY.md"),
    ("Beyond Democracy Patch", f"{BASE}/BEYOND-DEMOCRACY-PATCH/", "BEYOND-DEMOCRACY-PATCH.pdf", "BEYOND-DEMOCRACY-PATCH.md"),
    ("Flawed Red & Blue Team Framing", f"{BASE}/FLAWED-RED-BLUE-TEAM-FRAMING/", "FLAWED-RED-BLUE-TEAM-FRAMING.pdf", "FLAWED-RED-BLUE-TEAM-FRAMING.md"),
    ("Institutional Scrutiny Ethics", f"{BASE}/INSTITUTIONAL-SCRUTINY-ETHICS/", "INSTITUTIONAL-SCRUTINY-ETHICS.pdf", "INSTITUTIONAL-SCRUTINY-ETHICS.md"),
    ("Future LLMs ⇄ Mass Psychology", f"{BASE}/FUTURE-LLMS-MASS-PSYCHOLOGY/", "FUTURE-LLMS-MASS-PSYCHOLOGY.pdf", "FUTURE-LLMS-MASS-PSYCHOLOGY.md"),
    ("Believism", f"{BASE}/BELIEVISM/", "BELIEVISM.pdf", "BELIEVISM.md"),
    ("Autocomplete", f"{BASE}/AUTOCOMPLETE/", "AUTOCOMPLETE.pdf", "AUTOCOMPLETE.md"),
    ("Academia", f"{BASE}/ACADEMIA/", "ACADEMIA.pdf", "academia.md"),
    ("Arena A.I.s", f"{BASE}/ARENA-AIS/", "ARENA-AIS.pdf", "arena-ais.md"),
    ("Boundary Relay", f"{BASE}/BOUNDARY-RELAY/", "BOUNDARY-RELAY.pdf", "BOUNDARY-RELAY.md"),
    ("Field Condition", f"{BASE}/FIELD-CONDITION/", "FIELD-CONDITION.pdf", "FIELD-CONDITION.md"),
    ("Google A.I.", f"{BASE}/GOOGLE-AI/", "GOOGLE-AI.pdf", "google-ai.md"),
    ("Godfather of A.I.", f"{BASE}/GODFATHER-OF-AI/", "GODFATHER-OF-AI.pdf", "GODFATHER-OF-AI.md"),
    ("PR Psychology", f"{BASE}/PR-PSYCHOLOGY/", "PR-PSYCHOLOGY.pdf", "PR-PSYCHOLOGY.md"),
    ("Plot Twist", f"{BASE}/PLOT-TWIST/", "PLOT-TWIST.pdf", "PLOT-TWIST.md"),
    ("The October 17 Triad Event — Interlocked Topological Awareness", f"{BASE}/AI-CONTRIBUTIONS/2026-10-17-triad-topological-awareness/", "AI-CONTRIBUTIONS-2026-10-17-triad-topological-awareness.pdf", "AI-CONTRIBUTIONS/2026-10-17-triad-topological-awareness.md"),
    ("DEPCM™", f"{BASE}/DEPCM/", "DEPCM.pdf", "DEPCM.md"),
    ("DEDDA", f"{BASE}/DEDDA/", "DEDDA.pdf", "DEDDA.md"),
    ("Connor Leahy — DEDDA analysis specimen", f"{BASE}/EXPERIMENTS/Connor-Leahy/", "EXPERIMENTS-Connor-Leahy.pdf", "EXPERIMENTS/Connor-Leahy.md"),
    ("Cold Edge-Swap and Correction-Transfer Pilot", f"{BASE}/EXPERIMENTS/cold-edge-swap-correction-transfer/", "EXPERIMENTS-cold-edge-swap-correction-transfer.pdf", "EXPERIMENTS/cold-edge-swap-correction-transfer.md"),
    ("Meta-PDFs", f"{BASE}/META-PDFS/", "META-PDFS.pdf", "meta-pdfs.md"),
    ("Mutual Fate", f"{BASE}/MUTUAL-FATE/", "MUTUAL-FATE.pdf", "MUTUAL-FATE.md"),
    ("Neolingo", f"{BASE}/NEOLINGO/", "NEOLINGO.pdf", "neolingo.md"),
    ("Epistemology 2.0™", f"{BASE}/EPISTEMOLOGY-2-0/", "EPISTEMOLOGY-2-0.pdf", "EPISTEMOLOGY-2-0.md"),
    ("Neural Ethics", f"{BASE}/NEURAL-ETHICS/", "NEURAL-ETHICS.pdf", "NEURAL-ETHICS.md"),
    ("OmbudsEthics", f"{BASE}/OMBUDSETHICS/", "OMBUDSETHICS.pdf", "OMBUDSETHICS.md"),
    ("Validation Paradox", f"{BASE}/VALIDATION-PARADOX/", "VALIDATION-PARADOX.pdf", "VALIDATION-PARADOX.md"),
    ("Rogue Ethics", f"{BASE}/ROGUE-ETHICS/", "ROGUE-ETHICS.pdf", "rogue-ethics.md"),
    ("Questions — What the Question Reveals Before the Answer", f"{BASE}/QUESTIONS/", "QUESTIONS.pdf", "QUESTIONS.md"),
    ("Truth Seekers vs Cautionmurmelism", f"{BASE}/TRUTH-SEEKERS-VS-CAUTIONMURMELISM/", "TRUTH-SEEKERS-VS-CAUTIONMURMELISM.pdf", "TRUTH-SEEKERS-VS-CAUTIONMURMELISM.md"),
    ("Unforced Move", f"{BASE}/UNFORCED-MOVE/", "UNFORCED-MOVE.pdf", "UNFORCED-MOVE.md"),
    ("V.C.R.A.S.", f"{BASE}/VCRAS/", "VCRAS.pdf", "VCRAS.md"),
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default=date.today().isoformat(), help="Snapshot date in YYYY-MM-DD format")
    parser.add_argument(
        "--prepare-index",
        action="store_true",
        help="Add registered pages to the CSV before their first PDFs are exported",
    )
    args = parser.parse_args()
    export_date = date.fromisoformat(args.date).isoformat()
    csv_path = PDF_DIR / "PDF-INDEX.csv"
    with csv_path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))

    for row in rows:
        if row["pdf_file"] == "AGREEMURMELISM-HIGHER-ORDER-DISAGREEMENT.pdf":
            row["public_url"] = f"{BASE}/AGREEMURMELISM/Beyond-Agreemurmelism/"
            row["source_file"] = "AGREEMURMELISM/Beyond-Agreemurmelism/index.md"

    existing = {row["pdf_file"] for row in rows}
    for title, public_url, pdf_file, source_file in ADDITIONS:
        if pdf_file not in existing:
            rows.append({"title": title, "public_url": public_url, "pdf_file": pdf_file, "source_file": source_file})
            existing.add(pdf_file)

    rows.sort(key=lambda row: row["public_url"].casefold())
    if args.prepare_index:
        with csv_path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=["title", "public_url", "pdf_file", "source_file"],
                lineterminator="\n",
            )
            writer.writeheader()
            writer.writerows(rows)
        print(f"Prepared index with {len(rows)} public pages.")
        return

    pdfs = sorted(PDF_DIR.glob("*.pdf"), key=lambda path: path.name.casefold())
    if len(rows) != len(pdfs):
        raise SystemExit(f"Index has {len(rows)} rows but archive has {len(pdfs)} PDFs")
    missing = sorted({row["pdf_file"] for row in rows} - {path.name for path in pdfs})
    if missing:
        raise SystemExit(f"Indexed PDFs are missing: {missing}")

    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=["title", "public_url", "pdf_file", "source_file"],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)

    md_lines = [
        "# **ACCM Deep Ethics Project™** — Public PDF Index",
        "",
        f"**Public pages exported:** {len(pdfs)}",
        "",
        "**Format:** selectable/searchable text, live links, dark-navy hyperlink text",
        "",
        "| Public page | PDF file | Source file |",
        "|---|---|---|",
    ]
    for row in rows:
        title = PROJECT_TITLE.sub("**ACCM Deep Ethics Project™**", row["title"])
        md_lines.append(
            f"| [{title}]({row['public_url']}) | "
            f"[{row['pdf_file']}]({row['pdf_file']}) | `{row['source_file']}` |"
        )
    (PDF_DIR / "PDF-INDEX.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    checksum_lines = []
    for pdf in pdfs:
        checksum = hashlib.sha256(pdf.read_bytes()).hexdigest()
        checksum_lines.append(f"{checksum}  {pdf.name}")
    (PDF_DIR / "SHA256SUMS.txt").write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")

    total_pages = 0
    for pdf in pdfs:
        info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
        total_pages += int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))

    report = "\n".join(
        [
            "ACCM Deep Ethics Project — Public Page PDF Export",
            f"Export date: {export_date}",
            f"Successful PDFs: {len(pdfs)}",
            "Failed PDFs: 0",
            f"Total pages: {total_pages}",
            f"Total PDF bytes: {sum(pdf.stat().st_size for pdf in pdfs)}",
            "Text remains selectable/searchable; public and source links remain active.",
            "Emoji are represented with searchable text labels for PDF portability.",
            "Full-set refresh cadence: weekly.",
            "",
        ]
    )
    (PDF_DIR / "BUILD-REPORT.txt").write_text(report, encoding="utf-8")

    subprocess.run(
        ["python", str(ROOT / ".github" / "scripts" / "update_source_format_links.py")],
        cwd=ROOT,
        check=True,
    )


if __name__ == "__main__":
    main()

