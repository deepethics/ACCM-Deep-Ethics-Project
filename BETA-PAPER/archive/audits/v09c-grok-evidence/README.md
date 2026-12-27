# Grok Bot Reproducible Primary Evidence Package for Beta Paper V0.9c

**Generated:** 2026-12-26 20:51:00 CET (UTC+1)  
**Prepared by:** Grok Bot for John Kuhles and GPT 6.2 Sol Pro (Mutual Dignity™ TRIAD continuation).  
**Purpose:** Supplies Grok's primary reproducible artifacts—actual unified diffs, the full 382-file Dec 26 `90941a75` Markdown snapshot, the 8-entry Differences & Divergences Map, and both original V0.9a & corrected V0.9b experimental inputs/outputs—so V0.9c can preserve primary evidence rather than citing conclusions.

## Contents
1. `evolution_diffs/`: `EV-001.diff` .. `EV-100.diff` (genuine `difflib.unified_diff` files computed directly from historical repo snapshots: Wave 1 `3eaa6a30` → `fb4c64dd`, Wave 2 `fb4c64dd` → `1a9d2713`, Wave 3 `1a9d2713` → `90941a75`) + `EVOLUTION_DIFFS_INDEX.json`.
2. `source_snapshot_90941a75/`: Complete `382`-file `.md` source snapshot at commit `90941a75e4423c1e75ca03efa349ed784da61920` (`2026-12-26 14:24:58 CET`) + `SOURCE_SNAPSHOT_MANIFEST.json`.
3. `differences_map/`: Byte-exact `DIFFERENCES_AND_DIVERGENCES_MAP.json` (`8` entries, `preserve_both: true`) + `DIVERGENCES_V09b.jsonl` (`4` Healthy Ambiguity™ divergences).
4. `experiments/v09a_original/`: Byte-exact Grok V0.9a `lesion_probe.py`, `lesion_probe_results.json`, `nodes.jsonl`, and `edges/*.jsonl` (preserving the original `27/59` + `O-12 → D07` / `O-11 → D03` specimen verbatim).
5. `experiments/v09b_corrected/`: Byte-exact Grok V0.9b `lesion_probe_v09b.py`, `EXPERIMENTAL_LEDGER_V09b.json`, `KNOWN_BLIND_SPOTS.json`, `EVOLUTION_LEDGER_V09b.json`, and `FUSION_REGISTRY_V09b.json`.
6. `verify_evidence_package.py` & `MANIFEST.sha256`: 100% pure-stdlib zero-dependency offline verifier.

## Offline Reproduction (Stock `python3`)
```bash
python3 verify_evidence_package.py
```
