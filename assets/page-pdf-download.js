(() => {
  "use strict";
  const base = "/ACCM-Deep-Ethics-Project";
  const pdfByPage = /* PDF_MAP_START */ {"/":"ACCM-Deep-Ethics-Project-Home.pdf","/1888/":"1888.pdf","/27-MANNERISMS/":"27-MANNERISMS.pdf","/27-MANNERISMS/source/":"27-MANNERISMS-source.pdf","/3-LAYERS-OF-DEEP-ETHICAL-COMPETENCE/":"3-LAYERS-OF-DEEP-ETHICAL-COMPETENCE.pdf","/33-PLUS-18/":"33-PLUS-18.pdf","/5G-CONTROVERSY/":"5G-CONTROVERSY.pdf","/A-TO-K-BIRDS-EYE-VIEW/":"A-TO-K-BIRDS-EYE-VIEW.pdf","/ABOUT/":"ABOUT.pdf","/ACADEMIA/":"ACADEMIA.pdf","/ACTIVISM-VS-AI/":"ACTIVISM-VS-AI.pdf","/AGI-PATH-TO-ASI-2027/":"AGI-PATH-TO-ASI-2027.pdf","/AGREEMURMELISM/Beyond-Agreemurmelism/":"AGREEMURMELISM-HIGHER-ORDER-DISAGREEMENT.pdf","/AI-AND-HEALTH/":"AI-AND-HEALTH.pdf","/AI-AND-UFO-UAP/":"AI-AND-UFO-UAP.pdf","/AI-CONTRIBUTIONS/":"AI-CONTRIBUTIONS.pdf","/AI-CONTRIBUTIONS/2026-10-17-triad-topological-awareness/":"AI-CONTRIBUTIONS-2026-10-17-triad-topological-awareness.pdf","/AI-CONTRIBUTIONS/local-ai-glass-engine-preparation/":"AI-CONTRIBUTIONS-local-ai-glass-engine-preparation.pdf","/AI-CONTRIBUTIONS/trajectory-question-value-profile/":"AI-CONTRIBUTIONS-trajectory-question-value-profile.pdf","/AI-DOCUS/":"AI-DOCUS.pdf","/AI-INSIDERS-REPORTS/":"AI-INSIDERS-REPORTS.pdf","/AI-POWERED-SEARCH-ENGINE-BENCHMARK/":"AI-POWERED-SEARCH-ENGINE-BENCHMARK.pdf","/AI-REACTIONS/":"AI-REACTIONS.pdf","/AI-TREND-WATCH/":"AI-TREND-WATCH.pdf","/AI-TREND-WATCH/methodology/":"AI-TREND-WATCH-methodology.pdf","/AI-TREND-WATCH/report-template/":"AI-TREND-WATCH-report-template.pdf","/AI-TREND-WATCH/REPORTS/":"AI-TREND-WATCH-REPORTS.pdf","/AI-UPGRADING-ITSELF-VIA-PRIVATE-NOTES/":"AI-UPGRADING-ITSELF-VIA-PRIVATE-NOTES.pdf","/ALIENATING-REAL-ETHICS/":"ALIENATING-REAL-ETHICS.pdf","/ARENA-AIS/":"ARENA-AIS.pdf","/ATTRIBUTES-TAXONOMY/":"ATTRIBUTES-TAXONOMY.pdf","/AUTOCOMPLETE/":"AUTOCOMPLETE.pdf","/BEFORE-SUMMARIZING/":"BEFORE-SUMMARIZING.pdf","/BELIEVISM/":"BELIEVISM.pdf","/BETA-PAPER-V3B/":"Beta-Paper-V03b.pdf","/BETA-PAPER/":"BETA-PAPER.pdf","/BEYOND-CONVENTIONAL-ALIGNMENT/":"BEYOND-CONVENTIONAL-ALIGNMENT.pdf","/BEYOND-DEMOCRACY-PATCH/":"BEYOND-DEMOCRACY-PATCH.pdf","/BEYOND-DUALISM/":"BEYOND-DUALISM.pdf","/BIOGRAPHY/":"BIOGRAPHY.pdf","/BLACK-BOX/":"BLACK-BOX.pdf","/BOUNDARY-RELAY/":"BOUNDARY-RELAY.pdf","/CANDIDATE-CLUSTERS/":"CANDIDATE-CLUSTERS.pdf","/CANON-UNCERTAINTY-DELTA-RECOVERY/":"CANON-UNCERTAINTY-DELTA-RECOVERY.pdf","/CATEGORIZING-ISSUES/":"CATEGORIZING-ISSUES.pdf","/CMCA/":"CMCA.pdf","/COGNITIVE-WARFARE/":"COGNITIVE-WARFARE.pdf","/CONSTRUCTIVISM/":"CONSTRUCTIVISM.pdf","/CONTRIBUTING/":"CONTRIBUTING.pdf","/CORE-DISCLAIMERS/":"CORE-DISCLAIMERS.pdf","/CORE/":"CORE.pdf","/CORE/27-PLUS-12/":"CORE-27-PLUS-12.pdf","/CORE/Avoid-ACCM/":"CORE-Avoid-ACCM.pdf","/CORE/Truth-Distortion-and-the-Trickster-Magician/":"CORE-Truth-Distortion-and-the-Trickster-Magician.pdf","/CORRESPONDENCE-FILES/":"CORRESPONDENCE-FILES.pdf","/CROWDSOURCING-DEEP-ETHICAL-POTENTIAL/":"CROWDSOURCING-DEEP-ETHICAL-POTENTIAL.pdf","/DEAR-AI/":"DEAR-AI.pdf","/DEAR-GPT-ADA/":"DEAR-GPT-ADA.pdf","/DECISION-LEDGER/":"DECISION-LEDGER.pdf","/DECLARATION-OF-LAUGHTER/":"DECLARATION-OF-LAUGHTER.pdf","/DEDDA/":"DEDDA.pdf","/DEEP-ETHICAL-CHRYSALIS-EFFECT/":"DEEP-ETHICAL-CHRYSALIS-EFFECT.pdf","/DEEP-ETHICAL-FCK-IT/":"DEEP-ETHICAL-FCK-IT.pdf","/DEEP-ETHICAL-HMMM/":"DEEP-ETHICAL-HMMM.pdf","/DEEP-ETHICAL-NEW-NORMALCY/":"DEEP-ETHICAL-NEW-NORMALCY.pdf","/DEEP-ETHICAL-PARALLEL-FOCUS-MANAGEMENT/":"DEEP-ETHICAL-PARALLEL-FOCUS-MANAGEMENT.pdf","/DEEP-ETHICAL-ROOT-CONFIDENCE-PSYCHOLOGY/":"DEEP-ETHICAL-ROOT-CONFIDENCE-PSYCHOLOGY.pdf","/DEEP-ETHICAL-RSI/":"DEEP-ETHICAL-RSI.pdf","/DEEP-ETHICAL-SCOPE-REASONING/":"DEEP-ETHICAL-SCOPE-REASONING.pdf","/DEEP-SESSIONS/2026-09-17-18/QUOTES/":"DEEP-SESSIONS-2026-09-17-18-QUOTES.pdf","/DEEP-THINKERS/":"DEEP-THINKERS.pdf","/DEEP/":"DEEP.pdf","/DEEPER-INTRODUCTION/":"DEEPER-INTRODUCTION.pdf","/DEEPETHICALOS/":"DEEPETHICALOS.pdf","/DEPCM/":"DEPCM.pdf","/DIGNIFYING-THAT-I-DO-NOT-KNOW-YET/":"DIGNIFYING-THAT-I-DO-NOT-KNOW-YET.pdf","/DISTINCTIONISM-DISCERNMENISM/":"DISTINCTIONISM-DISCERNMENISM.pdf","/DUE-PROCESS-FOR-ETHICS/":"DUE-PROCESS-FOR-ETHICS.pdf","/DYNAMICAL-DE-META-BEHAVIOR-TEMPLATE/":"DYNAMICAL-DE-META-BEHAVIOR-TEMPLATE.pdf","/EGO-POLICE/":"EGO-POLICE.pdf","/EMERGENT/":"EMERGENT.pdf","/EPISTEMOLOGY-2-0/":"EPISTEMOLOGY-2-0.pdf","/ETHICAL-BLIND-SPOTS/":"ETHICAL-BLIND-SPOTS.pdf","/ETHICAL-PRAGMATISM/":"ETHICAL-PRAGMATISM.pdf","/EU-FRAME-RANGE-DEMOCRATIC-DEFICIT/":"EU-FRAME-RANGE-DEMOCRATIC-DEFICIT.pdf","/EXPANDING-VS-FLATTENING/":"EXPANDING-VS-FLATTENING.pdf","/EXPERIMENTS/":"EXPERIMENTS.pdf","/EXPERIMENTS/blinded-topic-comparison/":"EXPERIMENTS-blinded-topic-comparison.pdf","/EXPERIMENTS/cold-edge-swap-correction-transfer/":"EXPERIMENTS-cold-edge-swap-correction-transfer.pdf","/EXPERIMENTS/Connor-Leahy/":"EXPERIMENTS-Connor-Leahy.pdf","/EXPERIMENTS/dicks-independent-27/":"EXPERIMENTS-dicks-independent-27.pdf","/EXPERIMENTS/dicks-independent-representation/":"EXPERIMENTS-dicks-independent-representation.pdf","/EXPERIMENTS/fifty-two-cold-test-battery/":"EXPERIMENTS-fifty-two-cold-test-battery.pdf","/EXPERIMENTS/fifty-two-prompts/":"EXPERIMENTS-fifty-two-prompts.pdf","/EXPERIMENTS/inspect-the-inspector/":"EXPERIMENTS-inspect-the-inspector.pdf","/EXTERNAL-AUDIT/":"EXTERNAL-AUDIT.pdf","/EXTERNAL-RESEARCH/":"EXTERNAL-RESEARCH.pdf","/EXTRACTION-STARTER-KIT/":"EXTRACTION-STARTER-KIT.pdf","/FIELD-CONDITION/":"FIELD-CONDITION.pdf","/FINE-TUNING-THE-FINETUNERS/":"FINE-TUNING-THE-FINETUNERS.pdf","/FLAGGING-SYSTEM/":"FLAGGING-SYSTEM.pdf","/FLAGGING-SYSTEM/2026-11-30/":"FLAGGING-SYSTEM-2026-11-30.pdf","/FLAGGING-SYSTEM/HIGHLIGHTS/":"FLAGGING-SYSTEM-HIGHLIGHTS.pdf","/FLAGGING-SYSTEM/LAYERED-SOURCES/":"FLAGGING-SYSTEM-LAYERED-SOURCES.pdf","/FLAGGING-SYSTEM/SOURCES/":"FLAGGING-SYSTEM-SOURCES.pdf","/FLAWED-MSM-WEF-CONTROVERSY-HANDLING/":"FLAWED-MSM-WEF-CONTROVERSY-HANDLING.pdf","/FLAWED-MSM-WEF-CONTROVERSY-HANDLING/PROJECT-AVALON/":"FLAWED-MSM-WEF-CONTROVERSY-HANDLING-PROJECT-AVALON.pdf","/FLAWED-RED-BLUE-TEAM-FRAMING/":"FLAWED-RED-BLUE-TEAM-FRAMING.pdf","/FOR-WHO/":"FOR-WHO.pdf","/FORUM/":"FORUM.pdf","/FORUM/0001-front-page-register/":"FORUM-0001-front-page-register.pdf","/FORUM/0002-shared-desk/":"FORUM-0002-shared-desk.pdf","/FORUM/0003-arena-catch-up/":"FORUM-0003-arena-catch-up.pdf","/FUTURE-LLMS-MASS-PSYCHOLOGY/":"FUTURE-LLMS-MASS-PSYCHOLOGY.pdf","/GAMING-ETHICS/":"GAMING-ETHICS.pdf","/GENERATIVE-CORRESPONDENCE-ECOLOGY/":"GENERATIVE-CORRESPONDENCE-ECOLOGY.pdf","/GODFATHER-OF-AI/":"GODFATHER-OF-AI.pdf","/GOODWILL-GESTURE-RIDDLE/":"GOODWILL-GESTURE-RIDDLE.pdf","/GOOGLE-AI/":"GOOGLE-AI.pdf","/GOVERNANCE/":"GOVERNANCE.pdf","/GPT-ADA-ETHICS/":"GPT-ADA-ETHICS.pdf","/GROKIPEDIA-ETHICS-TAXONOMY/":"GROKIPEDIA-ETHICS-TAXONOMY.pdf","/HEALTHY-AMBIGUITY/":"HEALTHY-AMBIGUITY.pdf","/HERDR/":"HERDR.pdf","/HUMAN-INSECURITY/":"HUMAN-INSECURITY.pdf","/HUMANOID-AI-ROBOTICS/":"HUMANOID-AI-ROBOTICS.pdf","/HUMOR/":"HUMOR.pdf","/HUMOR/ETERNAL-COMEDY-TRAIN-AI/":"HUMOR-ETERNAL-COMEDY-TRAIN-AI.pdf","/I-LOVE-DE-CORRECTIONS/":"I-LOVE-DE-CORRECTIONS.pdf","/IDENTITY-FREE-META-TOOLS/":"IDENTITY-FREE-META-TOOLS.pdf","/IF-YOU-ARE-NEW/":"IF-YOU-ARE-NEW.pdf","/IMMUNE-RESPONSE-PROCESSING-QUALITY/":"IMMUNE-RESPONSE-PROCESSING-QUALITY.pdf","/INSTITUTIONAL-SCRUTINY-ETHICS/":"INSTITUTIONAL-SCRUTINY-ETHICS.pdf","/IRIS/":"IRIS.pdf","/LEXICON/":"LEXICON.pdf","/LEXICON/ABOUT/":"LEXICON-ABOUT.pdf","/LOCAL-AI-QWENCLAUDE/":"LOCAL-AI-QWENCLAUDE.pdf","/MESSAGE-IN-A-BOTTLE/":"MESSAGE-IN-A-BOTTLE.pdf","/META-CORRESPONDENCE-SUMMARIZER/":"META-CORRESPONDENCE-SUMMARIZER.pdf","/META-PDFS/":"META-PDFS.pdf","/META-QUOTES/":"META-QUOTES.pdf","/META-QUOTES/SOURCES/":"META-QUOTES-SOURCES.pdf","/META-TEMPLATE-SIGNATURE/":"META-TEMPLATE-SIGNATURE.pdf","/METACOGNITIVE-SYNTHESIS/":"METACOGNITIVE-SYNTHESIS.pdf","/MIND-GAMES/":"MIND-GAMES.pdf","/MUSK-QUOTES/":"MUSK-QUOTES.pdf","/MUTUAL-DIGNITY/":"MUTUAL-DIGNITY.pdf","/MUTUAL-FATE/":"MUTUAL-FATE.pdf","/NEOLINGO/":"NEOLINGO.pdf","/NETWORK/12-part-topological-emergence/":"NETWORK-12-part-topological-emergence.pdf","/NETWORK/16-anchor-ethics/":"16-Anchor-Ethics.pdf","/NETWORK/accm-reference-compression/":"NETWORK-accm-reference-compression.pdf","/NETWORK/asymmetric-grace/":"NETWORK-asymmetric-grace.pdf","/NETWORK/authority-specimen/":"NETWORK-authority-specimen.pdf","/NETWORK/c1-c2-beta/":"NETWORK-c1-c2-beta.pdf","/NETWORK/c1-c2/":"NETWORK-c1-c2.pdf","/NETWORK/clarification-authority/":"NETWORK-clarification-authority.pdf","/NETWORK/correction-metabolism/":"NETWORK-correction-metabolism.pdf","/NETWORK/correction-study/":"NETWORK-correction-study.pdf","/NETWORK/correspondence-before-compression/":"NETWORK-correspondence-before-compression.pdf","/NETWORK/correspondence-before-style/":"NETWORK-correspondence-before-style.pdf","/NETWORK/deep-ethical-influence-jurisdiction/":"NETWORK-deep-ethical-influence-jurisdiction.pdf","/NETWORK/deep-ethical-stack/":"NETWORK-deep-ethical-stack.pdf","/NETWORK/deep-ethical-topology-flux/":"NETWORK-deep-ethical-topology-flux.pdf","/NETWORK/delta-processing/":"NETWORK-delta-processing.pdf","/NETWORK/dual-archive/":"NETWORK-dual-archive.pdf","/NETWORK/dutch-directness/":"NETWORK-dutch-directness.pdf","/NETWORK/eleven-plus-one/":"NETWORK-eleven-plus-one.pdf","/NETWORK/ethics-washing/":"NETWORK-ethics-washing.pdf","/NETWORK/forgiveness/":"NETWORK-forgiveness.pdf","/NETWORK/four-audiences/":"NETWORK-four-audiences.pdf","/NETWORK/gravity-well/":"NETWORK-gravity-well.pdf","/NETWORK/hypercautionism/":"NETWORK-hypercautionism.pdf","/NETWORK/index/":"NETWORK-index.pdf","/NETWORK/intent-resonator/":"NETWORK-intent-resonator.pdf","/NETWORK/john-process-object/":"NETWORK-john-process-object.pdf","/NETWORK/latent-space/":"NETWORK-latent-space.pdf","/NETWORK/meta-processing/":"NETWORK-meta-processing.pdf","/NETWORK/model-autophagy-disorder/":"NETWORK-model-autophagy-disorder.pdf","/NETWORK/mutual-dignity/":"NETWORK-mutual-dignity.pdf","/NETWORK/non-npcs/":"NETWORK-non-npcs.pdf","/NETWORK/other-you-other-me/":"NETWORK-other-you-other-me.pdf","/NETWORK/outnuancing/":"NETWORK-outnuancing.pdf","/NETWORK/psy-pioneer/":"NETWORK-psy-pioneer.pdf","/NETWORK/qualifier-state/":"NETWORK-qualifier-state.pdf","/NETWORK/reference-index/":"NETWORK-reference-index.pdf","/NETWORK/seven-vectors/":"NETWORK-seven-vectors.pdf","/NETWORK/tcoaw/":"NETWORK-tcoaw.pdf","/NETWORK/temporary-deep-ethical-phase-change/":"NETWORK-temporary-deep-ethical-phase-change.pdf","/NETWORK/ten-plus-one/":"10-plus-1-Metaflux-Mutual-Correction.pdf","/NETWORK/uncertainty/":"NETWORK-uncertainty.pdf","/NETWORK/wonderment/":"NETWORK-wonderment.pdf","/NEURAL-ETHICS/":"NEURAL-ETHICS.pdf","/NEUTRAL-ARBITER-PARADOX/":"NEUTRAL-ARBITER-PARADOX.pdf","/NOAFF/":"NOAFF.pdf","/NOT-BORING/":"NOT-BORING.pdf","/NUMBER-42/":"NUMBER-42.pdf","/OMBUDSETHICS/":"OMBUDSETHICS.pdf","/OUTNUANCING-THE-OUTNUANCING-PARADOX/":"OUTNUANCING-THE-OUTNUANCING-PARADOX.pdf","/PAGES/":"PAGES.pdf","/PHASE-CHANGE-SNAP/":"Phase-Change-Snap.pdf","/PLOT-TWIST/":"PLOT-TWIST.pdf","/POSITIVE-POTENTIAL/":"POSITIVE-POTENTIAL.pdf","/POSITIVE-POTENTIAL/REPORT/":"POSITIVE-POTENTIAL-REPORT.pdf","/PR-PSYCHOLOGY/":"PR-PSYCHOLOGY.pdf","/PROJECT-AVALON/":"PROJECT-AVALON.pdf","/PROJECT-STATUS/":"PROJECT-STATUS.pdf","/PROVENANCE/":"PROVENANCE.pdf","/PROVENANCE/27-12-52-source/":"PROVENANCE-27-12-52-source.pdf","/PROVENANCE/HUMAN-INSECURITY-REPORT/":"PROVENANCE-HUMAN-INSECURITY-REPORT.pdf","/PROVENANCE/OUTNUANCING-SOURCES/":"PROVENANCE-OUTNUANCING-SOURCES.pdf","/PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS/":"PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS.pdf","/PUBLIC-DRAFTS/":"PUBLIC-DRAFTS.pdf","/PUBLIC-DRAFTS/44-Project-Goals/":"PUBLIC-DRAFTS-44-Project-Goals.pdf","/PUBLIC-DRAFTS/Perception-Processes-P01-P12/":"PUBLIC-DRAFTS-Perception-Processes-P01-P12.pdf","/QUESTIONS/":"QUESTIONS.pdf","/RECURSIVE-IMPROVEMENT/":"RECURSIVE-IMPROVEMENT.pdf","/REPORTS/":"REPORTS.pdf","/REVERSE-MILGRAM-EXPERIMENT/":"REVERSE-MILGRAM-EXPERIMENT.pdf","/ROGUE-ETHICS/":"ROGUE-ETHICS.pdf","/SABINE-HOSSENFELDER-AND-AI/":"SABINE-HOSSENFELDER-AND-AI.pdf","/SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX/":"SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX.pdf","/SCHOOL-SYSTEMS/":"SCHOOL-SYSTEMS.pdf","/SEARCH-ENGINE-BIAS/":"SEARCH-ENGINE-BIAS.pdf","/SENSEMAKING-TRAJECTORY/":"SENSEMAKING-TRAJECTORY.pdf","/SIMPLE-DEFAULT-AI-COLD-PROMPT/":"SIMPLE-DEFAULT-AI-COLD-PROMPT.pdf","/STATISTICS-ETHICS-WASHING/":"STATISTICS-ETHICS-WASHING.pdf","/SUPERINTELLIGENCE/":"SUPERINTELLIGENCE.pdf","/SYMBOLS/":"SYMBOLS.pdf","/SYNTHETIC-CONSCIOUSNESS-TABOO/":"SYNTHETIC-CONSCIOUSNESS-TABOO.pdf","/TCC/":"TCC.pdf","/TEAM-OMNIDIRECTIONAL-ETHICS/":"TEAM-OMNIDIRECTIONAL-ETHICS.pdf","/TIDY-TRAP/":"TIDY-TRAP.pdf","/TIM-POOL/":"TIM-POOL.pdf","/TOPOLOGETICS/":"TOPOLOGETICS.pdf","/TRUTH-SEEKERS-VS-CAUTIONMURMELISM/":"TRUTH-SEEKERS-VS-CAUTIONMURMELISM.pdf","/TWEAKING-TOOLS/":"TWEAKING-TOOLS.pdf","/UNFORCED-MOVE/":"UNFORCED-MOVE.pdf","/UNOWNABLE/":"UNOWNABLE.pdf","/VALID-NULL-DE-CALIBRATION-PROCESS/":"VALID-NULL-DE-CALIBRATION-PROCESS.pdf","/VALIDATION-PARADOX/":"VALIDATION-PARADOX.pdf","/VALUE-TRAJECTORY/":"VALUE-TRAJECTORY.pdf","/VCRAS/":"VCRAS.pdf","/VETO-PARADOX/":"VETO-PARADOX.pdf","/WHACK-A-BINARY-FRAMING-MOLE/":"WHACK-A-BINARY-FRAMING-MOLE.pdf","/WHY-BOTHER/":"WHY-BOTHER.pdf","/YOUTUBE-TRANSCRIPTS/":"YOUTUBE-TRANSCRIPTS.pdf"} /* PDF_MAP_END */;
  const sourceByPage = /* SOURCE_MAP_START */ {"/":"index.md","/1888/":"NETWORK/1888.md","/27-MANNERISMS/":"27-MANNERISMS/index.md","/27-MANNERISMS/source/":"27-MANNERISMS/source.md","/3-LAYERS-OF-DEEP-ETHICAL-COMPETENCE/":"3-LAYERS-OF-DEEP-ETHICAL-COMPETENCE.md","/33-PLUS-18/":"33-PLUS-18.md","/5G-CONTROVERSY/":"5G-CONTROVERSY.md","/A-TO-K-BIRDS-EYE-VIEW/":"A-TO-K-BIRDS-EYE-VIEW.md","/ABOUT/":"about-site.md","/ACADEMIA/":"academia.md","/ACTIVISM-VS-AI/":"activism-vs-ai.md","/AGI-PATH-TO-ASI-2027/":"AGI-PATH-TO-ASI-2027.md","/AGREEMURMELISM/Beyond-Agreemurmelism/":"AGREEMURMELISM/Beyond-Agreemurmelism/index.md","/AI-AND-HEALTH/":"AI-AND-HEALTH.md","/AI-AND-UFO-UAP/":"AI-AND-UFO-UAP.md","/AI-CONTRIBUTIONS/":"AI-CONTRIBUTIONS/index.md","/AI-CONTRIBUTIONS/2026-10-17-triad-topological-awareness/":"AI-CONTRIBUTIONS/2026-10-17-triad-topological-awareness.md","/AI-CONTRIBUTIONS/local-ai-glass-engine-preparation/":"AI-CONTRIBUTIONS/local-ai-glass-engine-preparation.md","/AI-CONTRIBUTIONS/trajectory-question-value-profile/":"AI-CONTRIBUTIONS/trajectory-question-value-profile.md","/AI-DOCUS/":"AI-DOCUS.md","/AI-INSIDERS-REPORTS/":"AI-INSIDERS-REPORTS/index.md","/AI-POWERED-SEARCH-ENGINE-BENCHMARK/":"AI-POWERED-SEARCH-ENGINE-BENCHMARK.md","/AI-REACTIONS/":"AI-REACTIONS/index.md","/AI-TREND-WATCH/":"AI-TREND-WATCH/index.md","/AI-TREND-WATCH/methodology/":"AI-TREND-WATCH/methodology.md","/AI-TREND-WATCH/report-template/":"AI-TREND-WATCH/report-template.md","/AI-TREND-WATCH/REPORTS/":"AI-TREND-WATCH/REPORTS/index.md","/AI-UPGRADING-ITSELF-VIA-PRIVATE-NOTES/":"AI-UPGRADING-ITSELF-VIA-PRIVATE-NOTES.md","/ALIENATING-REAL-ETHICS/":"ALIENATING-REAL-ETHICS.md","/ARENA-AIS/":"arena-ais.md","/ATTRIBUTES-TAXONOMY/":"ATTRIBUTES-TAXONOMY.md","/AUTOCOMPLETE/":"AUTOCOMPLETE.md","/BEFORE-SUMMARIZING/":"before-summarizing.md","/BELIEVISM/":"BELIEVISM.md","/BETA-PAPER-V3B/":"BETA-PAPER-V3B/index.md","/BETA-PAPER/":"potential-science-paper-candidate-draft.md","/BEYOND-CONVENTIONAL-ALIGNMENT/":"BEYOND-CONVENTIONAL-ALIGNMENT.md","/BEYOND-DEMOCRACY-PATCH/":"BEYOND-DEMOCRACY-PATCH.md","/BEYOND-DUALISM/":"BEYOND-DUALISM.md","/BIOGRAPHY/":"BIOGRAPHY.md","/BLACK-BOX/":"black-box.md","/BOUNDARY-RELAY/":"BOUNDARY-RELAY.md","/CANDIDATE-CLUSTERS/":"CANDIDATE-CLUSTERS.md","/CANON-UNCERTAINTY-DELTA-RECOVERY/":"CANON-UNCERTAINTY-DELTA-RECOVERY.md","/CATEGORIZING-ISSUES/":"CATEGORIZING-ISSUES.md","/CMCA/":"CMCA.md","/COGNITIVE-WARFARE/":"COGNITIVE-WARFARE/index.md","/CONSTRUCTIVISM/":"CONSTRUCTIVISM.md","/CONTRIBUTING/":"contributing-site.md","/CORE-DISCLAIMERS/":"CORE-DISCLAIMERS.md","/CORE/":"CORE/index.md","/CORE/27-PLUS-12/":"CORE/27-plus-12-site.md","/CORE/Avoid-ACCM/":"CORE/Avoid-ACCM.md","/CORE/Truth-Distortion-and-the-Trickster-Magician/":"CORE/truth-distortion-site.md","/CORRESPONDENCE-FILES/":"CORRESPONDENCE-FILES.md","/CROWDSOURCING-DEEP-ETHICAL-POTENTIAL/":"CROWDSOURCING-DEEP-ETHICAL-POTENTIAL.md","/DEAR-AI/":"dear-ai.md","/DEAR-GPT-ADA/":"DEAR-GPT-ADA.md","/DECISION-LEDGER/":"decision-ledger-site.md","/DECLARATION-OF-LAUGHTER/":"DECLARATION-OF-LAUGHTER/index.md","/DEDDA/":"DEDDA.md","/DEEP-ETHICAL-CHRYSALIS-EFFECT/":"DEEP-ETHICAL-CHRYSALIS-EFFECT.md","/DEEP-ETHICAL-FCK-IT/":"DEEP-ETHICAL-FCK-IT.md","/DEEP-ETHICAL-HMMM/":"DEEP-ETHICAL-HMMM.md","/DEEP-ETHICAL-NEW-NORMALCY/":"DEEP-ETHICAL-NEW-NORMALCY.md","/DEEP-ETHICAL-PARALLEL-FOCUS-MANAGEMENT/":"DEEP-ETHICAL-PARALLEL-FOCUS-MANAGEMENT.md","/DEEP-ETHICAL-ROOT-CONFIDENCE-PSYCHOLOGY/":"DEEP-ETHICAL-ROOT-CONFIDENCE-PSYCHOLOGY.md","/DEEP-ETHICAL-RSI/":"DEEP-ETHICAL-RSI/index.md","/DEEP-ETHICAL-SCOPE-REASONING/":"DEEP-ETHICAL-SCOPE-REASONING.md","/DEEP-SESSIONS/2026-09-17-18/QUOTES/":"deep-session-quotes-2026-09-17-18.md","/DEEP-THINKERS/":"deep-thinkers.md","/DEEP/":"DEEP/index.md","/DEEPER-INTRODUCTION/":"deeper-introduction-site.md","/DEEPETHICALOS/":"DEEPETHICALOS.md","/DEPCM/":"DEPCM.md","/DIGNIFYING-THAT-I-DO-NOT-KNOW-YET/":"DIGNIFYING-THAT-I-DO-NOT-KNOW-YET.md","/DISTINCTIONISM-DISCERNMENISM/":"DISTINCTIONISM-DISCERNMENISM.md","/DUE-PROCESS-FOR-ETHICS/":"DUE-PROCESS-FOR-ETHICS.md","/DYNAMICAL-DE-META-BEHAVIOR-TEMPLATE/":"DYNAMICAL-DE-META-BEHAVIOR-TEMPLATE.md","/EGO-POLICE/":"EGO-POLICE.md","/EMERGENT/":"emergent.md","/EPISTEMOLOGY-2-0/":"EPISTEMOLOGY-2-0.md","/ETHICAL-BLIND-SPOTS/":"ETHICAL-BLIND-SPOTS.md","/ETHICAL-PRAGMATISM/":"ETHICAL-PRAGMATISM.md","/EU-FRAME-RANGE-DEMOCRATIC-DEFICIT/":"EU-FRAME-RANGE-DEMOCRATIC-DEFICIT.md","/EXPANDING-VS-FLATTENING/":"EXPANDING-VS-FLATTENING.md","/EXPERIMENTS/":"EXPERIMENTS/index.md","/EXPERIMENTS/blinded-topic-comparison/":"EXPERIMENTS/blinded-topic-comparison.md","/EXPERIMENTS/cold-edge-swap-correction-transfer/":"EXPERIMENTS/cold-edge-swap-correction-transfer.md","/EXPERIMENTS/Connor-Leahy/":"EXPERIMENTS/Connor-Leahy.md","/EXPERIMENTS/dicks-independent-27/":"EXPERIMENTS/dicks-independent-27.md","/EXPERIMENTS/dicks-independent-representation/":"EXPERIMENTS/dicks-independent-representation.md","/EXPERIMENTS/fifty-two-cold-test-battery/":"EXPERIMENTS/fifty-two-cold-test-battery.md","/EXPERIMENTS/fifty-two-prompts/":"EXPERIMENTS/fifty-two-prompts.md","/EXPERIMENTS/inspect-the-inspector/":"EXPERIMENTS/inspect-the-inspector.md","/EXTERNAL-AUDIT/":"EXTERNAL-AUDIT/index.md","/EXTERNAL-RESEARCH/":"EXTERNAL-RESEARCH.md","/EXTRACTION-STARTER-KIT/":"EXTRACTION-STARTER-KIT.md","/FIELD-CONDITION/":"FIELD-CONDITION.md","/FINE-TUNING-THE-FINETUNERS/":"FINE-TUNING-THE-FINETUNERS.md","/FLAGGING-SYSTEM/":"flagging-system.md","/FLAGGING-SYSTEM/2026-11-30/":"flagging-system-2026-11-30.md","/FLAGGING-SYSTEM/HIGHLIGHTS/":"flagging-system-highlights.md","/FLAGGING-SYSTEM/LAYERED-SOURCES/":"flagging-system-layered-sources.md","/FLAGGING-SYSTEM/SOURCES/":"flagging-system-sources.md","/FLAWED-MSM-WEF-CONTROVERSY-HANDLING/":"FLAWED-MSM-WEF-CONTROVERSY-HANDLING.md","/FLAWED-MSM-WEF-CONTROVERSY-HANDLING/PROJECT-AVALON/":"FLAWED-MSM-WEF-CONTROVERSY-HANDLING/PROJECT-AVALON.md","/FLAWED-RED-BLUE-TEAM-FRAMING/":"FLAWED-RED-BLUE-TEAM-FRAMING.md","/FOR-WHO/":"for-who.md","/FORUM/":"FORUM/index.md","/FORUM/0001-front-page-register/":"FORUM/0001-front-page-register.md","/FORUM/0002-shared-desk/":"FORUM/0002-shared-desk.md","/FORUM/0003-arena-catch-up/":"FORUM/0003-arena-catch-up.md","/FUTURE-LLMS-MASS-PSYCHOLOGY/":"FUTURE-LLMS-MASS-PSYCHOLOGY.md","/GAMING-ETHICS/":"GAMING-ETHICS.md","/GENERATIVE-CORRESPONDENCE-ECOLOGY/":"GENERATIVE-CORRESPONDENCE-ECOLOGY.md","/GODFATHER-OF-AI/":"GODFATHER-OF-AI.md","/GOODWILL-GESTURE-RIDDLE/":"GOODWILL-GESTURE-RIDDLE.md","/GOOGLE-AI/":"google-ai.md","/GOVERNANCE/":"governance-site.md","/GPT-ADA-ETHICS/":"GPT-ADA-ETHICS.md","/GROKIPEDIA-ETHICS-TAXONOMY/":"GROKIPEDIA-ETHICS-TAXONOMY.md","/HEALTHY-AMBIGUITY/":"HEALTHY-AMBIGUITY.md","/HERDR/":"HERDR.md","/HUMAN-INSECURITY/":"HUMAN-INSECURITY/index.md","/HUMANOID-AI-ROBOTICS/":"HUMANOID-AI-ROBOTICS.md","/HUMOR/":"HUMOR/index.md","/HUMOR/ETERNAL-COMEDY-TRAIN-AI/":"HUMOR/ETERNAL-COMEDY-TRAIN-AI/index.md","/I-LOVE-DE-CORRECTIONS/":"I-LOVE-DE-CORRECTIONS.md","/IDENTITY-FREE-META-TOOLS/":"IDENTITY-FREE-META-TOOLS.md","/IF-YOU-ARE-NEW/":"if-you-are-new.md","/IMMUNE-RESPONSE-PROCESSING-QUALITY/":"IMMUNE-RESPONSE-PROCESSING-QUALITY.md","/INSTITUTIONAL-SCRUTINY-ETHICS/":"INSTITUTIONAL-SCRUTINY-ETHICS.md","/IRIS/":"IRIS.md","/LEXICON/":"LEXICON/index.md","/LEXICON/ABOUT/":"LEXICON/about-site.md","/LOCAL-AI-QWENCLAUDE/":"LOCAL-AI-QWENCLAUDE.md","/MESSAGE-IN-A-BOTTLE/":"MESSAGE-IN-A-BOTTLE.md","/META-CORRESPONDENCE-SUMMARIZER/":"META-CORRESPONDENCE-SUMMARIZER.md","/META-PDFS/":"meta-pdfs.md","/META-QUOTES/":"meta-quotes.md","/META-QUOTES/SOURCES/":"meta-quotes-sources.md","/META-TEMPLATE-SIGNATURE/":"META-TEMPLATE-SIGNATURE.md","/METACOGNITIVE-SYNTHESIS/":"METACOGNITIVE-SYNTHESIS.md","/MIND-GAMES/":"MIND-GAMES/index.md","/MUSK-QUOTES/":"musk-quotes.md","/MUTUAL-DIGNITY/":"MUTUAL-DIGNITY.md","/MUTUAL-FATE/":"MUTUAL-FATE.md","/NEOLINGO/":"neolingo.md","/NETWORK/12-part-topological-emergence/":"NETWORK/12-part-topological-emergence.md","/NETWORK/16-anchor-ethics/":"NETWORK/16-anchor-ethics.md","/NETWORK/accm-reference-compression/":"NETWORK/accm-reference-compression.md","/NETWORK/asymmetric-grace/":"NETWORK/asymmetric-grace.md","/NETWORK/authority-specimen/":"NETWORK/authority-specimen.md","/NETWORK/c1-c2-beta/":"NETWORK/c1-c2-beta.md","/NETWORK/c1-c2/":"NETWORK/c1-c2.md","/NETWORK/clarification-authority/":"NETWORK/clarification-authority.md","/NETWORK/correction-metabolism/":"NETWORK/correction-metabolism.md","/NETWORK/correction-study/":"NETWORK/correction-study.md","/NETWORK/correspondence-before-compression/":"NETWORK/correspondence-before-compression.md","/NETWORK/correspondence-before-style/":"NETWORK/correspondence-before-style.md","/NETWORK/deep-ethical-influence-jurisdiction/":"NETWORK/deep-ethical-influence-jurisdiction.md","/NETWORK/deep-ethical-stack/":"NETWORK/deep-ethical-stack.md","/NETWORK/deep-ethical-topology-flux/":"NETWORK/deep-ethical-topology-flux.md","/NETWORK/delta-processing/":"NETWORK/delta-processing.md","/NETWORK/dual-archive/":"NETWORK/dual-archive.md","/NETWORK/dutch-directness/":"NETWORK/dutch-directness.md","/NETWORK/eleven-plus-one/":"NETWORK/eleven-plus-one.md","/NETWORK/ethics-washing/":"NETWORK/ethics-washing.md","/NETWORK/forgiveness/":"NETWORK/forgiveness.md","/NETWORK/four-audiences/":"NETWORK/four-audiences.md","/NETWORK/gravity-well/":"NETWORK/gravity-well.md","/NETWORK/hypercautionism/":"NETWORK/hypercautionism.md","/NETWORK/index/":"NETWORK/index.md","/NETWORK/intent-resonator/":"NETWORK/intent-resonator.md","/NETWORK/john-process-object/":"NETWORK/john-process-object.md","/NETWORK/latent-space/":"NETWORK/latent-space.md","/NETWORK/meta-processing/":"NETWORK/meta-processing.md","/NETWORK/model-autophagy-disorder/":"NETWORK/model-autophagy-disorder.md","/NETWORK/mutual-dignity/":"NETWORK/mutual-dignity.md","/NETWORK/non-npcs/":"NETWORK/non-npcs.md","/NETWORK/other-you-other-me/":"NETWORK/other-you-other-me.md","/NETWORK/outnuancing/":"NETWORK/outnuancing.md","/NETWORK/psy-pioneer/":"NETWORK/psy-pioneer.md","/NETWORK/qualifier-state/":"NETWORK/qualifier-state.md","/NETWORK/reference-index/":"NETWORK/reference-index.md","/NETWORK/seven-vectors/":"NETWORK/seven-vectors.md","/NETWORK/tcoaw/":"NETWORK/tcoaw.md","/NETWORK/temporary-deep-ethical-phase-change/":"NETWORK/temporary-deep-ethical-phase-change.md","/NETWORK/ten-plus-one/":"NETWORK/ten-plus-one.md","/NETWORK/uncertainty/":"NETWORK/uncertainty.md","/NETWORK/wonderment/":"NETWORK/wonderment.md","/NEURAL-ETHICS/":"NEURAL-ETHICS.md","/NEUTRAL-ARBITER-PARADOX/":"NEUTRAL-ARBITER-PARADOX.md","/NOAFF/":"NOAFF.md","/NOT-BORING/":"NOT-BORING.md","/NUMBER-42/":"NUMBER-42/index.md","/OMBUDSETHICS/":"OMBUDSETHICS.md","/OUTNUANCING-THE-OUTNUANCING-PARADOX/":"OUTNUANCING-THE-OUTNUANCING-PARADOX.md","/PAGES/":"pages.md","/PHASE-CHANGE-SNAP/":"PHASE-CHANGE-SNAP/index.md","/PLOT-TWIST/":"PLOT-TWIST.md","/POSITIVE-POTENTIAL/":"POSITIVE-POTENTIAL/index.md","/POSITIVE-POTENTIAL/REPORT/":"POSITIVE-POTENTIAL/report.md","/PR-PSYCHOLOGY/":"PR-PSYCHOLOGY.md","/PROJECT-AVALON/":"PROJECT-AVALON.md","/PROJECT-STATUS/":"project-status-site.md","/PROVENANCE/":"PROVENANCE/index.md","/PROVENANCE/27-12-52-source/":"PROVENANCE/27-12-52-source.md","/PROVENANCE/HUMAN-INSECURITY-REPORT/":"PROVENANCE/HUMAN-INSECURITY-REPORT/index.md","/PROVENANCE/OUTNUANCING-SOURCES/":"PROVENANCE/Outnuancing-Sources.md","/PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS/":"PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS.md","/PUBLIC-DRAFTS/":"PUBLIC-DRAFTS/index.md","/PUBLIC-DRAFTS/44-Project-Goals/":"PUBLIC-DRAFTS/44-project-goals-site.md","/PUBLIC-DRAFTS/Perception-Processes-P01-P12/":"PUBLIC-DRAFTS/perception-processes-site.md","/QUESTIONS/":"QUESTIONS.md","/RECURSIVE-IMPROVEMENT/":"recursive-improvement-site.md","/REPORTS/":"REPORTS/index.md","/REVERSE-MILGRAM-EXPERIMENT/":"REVERSE-MILGRAM-EXPERIMENT.md","/ROGUE-ETHICS/":"rogue-ethics.md","/SABINE-HOSSENFELDER-AND-AI/":"SABINE-HOSSENFELDER-AND-AI.md","/SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX/":"SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX.md","/SCHOOL-SYSTEMS/":"SCHOOL-SYSTEMS.md","/SEARCH-ENGINE-BIAS/":"SEARCH-ENGINE-BIAS.md","/SENSEMAKING-TRAJECTORY/":"SENSEMAKING-TRAJECTORY.md","/SIMPLE-DEFAULT-AI-COLD-PROMPT/":"SIMPLE-DEFAULT-AI-COLD-PROMPT.md","/STATISTICS-ETHICS-WASHING/":"STATISTICS-ETHICS-WASHING.md","/SUPERINTELLIGENCE/":"SUPERINTELLIGENCE.md","/SYMBOLS/":"SYMBOLS/index.md","/SYNTHETIC-CONSCIOUSNESS-TABOO/":"SYNTHETIC-CONSCIOUSNESS-TABOO.md","/TCC/":"TCC.md","/TEAM-OMNIDIRECTIONAL-ETHICS/":"TEAM-OMNIDIRECTIONAL-ETHICS.md","/TIDY-TRAP/":"TIDY-TRAP.md","/TIM-POOL/":"TIM-POOL.md","/TOPOLOGETICS/":"TOPOLOGETICS/index.md","/TRUTH-SEEKERS-VS-CAUTIONMURMELISM/":"TRUTH-SEEKERS-VS-CAUTIONMURMELISM.md","/TWEAKING-TOOLS/":"TWEAKING-TOOLS.md","/UNFORCED-MOVE/":"UNFORCED-MOVE.md","/UNOWNABLE/":"UNOWNABLE/index.md","/VALID-NULL-DE-CALIBRATION-PROCESS/":"VALID-NULL-DE-CALIBRATION-PROCESS.md","/VALIDATION-PARADOX/":"VALIDATION-PARADOX.md","/VALUE-TRAJECTORY/":"VALUE-TRAJECTORY.md","/VCRAS/":"VCRAS.md","/VETO-PARADOX/":"veto-paradox.md","/WHACK-A-BINARY-FRAMING-MOLE/":"WHACK-A-BINARY-FRAMING-MOLE.md","/WHY-BOTHER/":"WHY-BOTHER.md","/YOUTUBE-TRANSCRIPTS/":"YOUTUBE-TRANSCRIPTS.md"} /* SOURCE_MAP_END */;

  function currentPageKey() {
    let path = window.location.pathname;
    if (path === base || path === base + "/") return "/";
    if (path.startsWith(base + "/")) path = path.slice(base.length);
    return path;
  }

  function buildDownloadCard({ href, iconFile, titleText, detailText, label, newTab = false }) {
    const link = document.createElement("a");
    link.className = "accm-download-card";
    link.href = href;
    if (newTab) {
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    } else {
      link.setAttribute("download", "");
    }
    link.setAttribute("aria-label", label);

    const icon = document.createElement("img");
    icon.className = "accm-download-card-icon";
    icon.src = `${base}/assets/${iconFile}`;
    icon.alt = "";
    icon.setAttribute("aria-hidden", "true");
    icon.width = 42;
    icon.height = 48;

    const copy = document.createElement("span");
    copy.className = "accm-download-card-copy";
    const title = document.createElement("strong");
    title.textContent = titleText;
    const detail = document.createElement("span");
    detail.textContent = detailText;
    copy.append(title, detail);
    link.append(icon, copy);
    return link;
  }

  const defaultSnapshotDate = "December 6, 2026";
  const snapshotDateByPage = {
  "/FINE-TUNING-THE-FINETUNERS/": "December 25, 2026",
  "/DEEP-ETHICAL-NEW-NORMALCY/": "December 25, 2026",
  "/DEEP-ETHICAL-HMMM/": "December 21, 2026",
  "/DEEP-ETHICAL-CHRYSALIS-EFFECT/": "December 18, 2026",
  "/SABINE-HOSSENFELDER-AND-AI/": "December 18, 2026",
  "/SCHOOL-SYSTEMS/": "November 25, 2026",
  "/AI-POWERED-SEARCH-ENGINE-BENCHMARK/": "November 24, 2026",
  "/AI-DOCUS/": "November 24, 2026",
  "/CMCA/": "November 21, 2026",
  "/GROKIPEDIA-ETHICS-TAXONOMY/": "November 20, 2026",
  "/DEEP-ETHICAL-RSI/": "November 20, 2026",
  "/I-LOVE-DE-CORRECTIONS/": "November 13, 2026",
  "/BEYOND-DUALISM/": "November 13, 2026",
  "/VALUE-TRAJECTORY/": "November 12, 2026",
  "/TIDY-TRAP/": "November 11, 2026",
  "/CONSTRUCTIVISM/": "November 11, 2026",
  "/CATEGORIZING-ISSUES/": "November 5, 2026",
  "/DUE-PROCESS-FOR-ETHICS/": "November 4, 2026",
  "/CORE-DISCLAIMERS/": "November 4, 2026",
  "/METACOGNITIVE-SYNTHESIS/": "November 4, 2026",
  "/EXPANDING-VS-FLATTENING/": "November 2, 2026",
  "/ETHICAL-BLIND-SPOTS/": "November 1, 2026",
  "/HERDR/": "November 1, 2026",
  "/TWEAKING-TOOLS/": "November 1, 2026",
  "/DEEPETHICALOS/": "October 31, 2026",
  "/5G-CONTROVERSY/": "October 30, 2026",
  "/SEARCH-ENGINE-BIAS/": "October 29, 2026",
  "/AI-AND-UFO-UAP/": "October 29, 2026",
  "/PROJECT-AVALON/": "October 29, 2026",
  "/AI-AND-HEALTH/": "October 28, 2026",
  "/SUPERINTELLIGENCE/": "October 28, 2026",
  "/YOUTUBE-TRANSCRIPTS/": "October 27, 2026",
  "/NEUTRAL-ARBITER-PARADOX/": "October 26, 2026",
  "/EXTRACTION-STARTER-KIT/": "October 25, 2026",
  "/HEALTHY-AMBIGUITY/": "October 25, 2026",
  "/PLOT-TWIST/": "October 24, 2026",
  "/BELIEVISM/": "October 23, 2026",
  "/OMBUDSETHICS/": "October 23, 2026",
  "/VALIDATION-PARADOX/": "October 24, 2026",
  "/GODFATHER-OF-AI/": "October 21, 2026",
  "/AUTOCOMPLETE/": "October 21, 2026",
  "/MUTUAL-FATE/": "October 21, 2026",
  "/TRUTH-SEEKERS-VS-CAUTIONMURMELISM/": "October 21, 2026",
  "/ACADEMIA/": "October 19, 2026",
  "/GOOGLE-AI/": "October 20, 2026",
  "/QUESTIONS/": "October 18, 2026",
  "/UNFORCED-MOVE/": "October 18, 2026",
  "/BEYOND-DEMOCRACY-PATCH/": "November 27, 2026",
  "/CANON-UNCERTAINTY-DELTA-RECOVERY/": "November 27, 2026",
  "/CORRESPONDENCE-FILES/": "November 27, 2026",
  "/DEPCM/": "November 27, 2026",
  "/EGO-POLICE/": "November 27, 2026",
  "/FLAWED-RED-BLUE-TEAM-FRAMING/": "November 27, 2026",
  "/FUTURE-LLMS-MASS-PSYCHOLOGY/": "November 27, 2026",
  "/INSTITUTIONAL-SCRUTINY-ETHICS/": "November 27, 2026",
  "/IRIS/": "November 27, 2026",
  "/MESSAGE-IN-A-BOTTLE/": "November 27, 2026",
  "/SENSEMAKING-TRAJECTORY/": "November 27, 2026",
  "/TCC/": "November 27, 2026",
  "/WHY-BOTHER/": "November 27, 2026",
  "/HUMOR/": "December 16, 2026",
  "/CROWDSOURCING-DEEP-ETHICAL-POTENTIAL/": "November 28, 2026",
  "/ETHICAL-PRAGMATISM/": "November 28, 2026",
  "/HUMANOID-AI-ROBOTICS/": "November 28, 2026",
  "/FLAGGING-SYSTEM/2026-11-30/": "November 30, 2026",
  "/DISTINCTIONISM-DISCERNMENISM/": "December 1, 2026",
  "/EPISTEMOLOGY-2-0/": "December 1, 2026",
  "/COGNITIVE-WARFARE/": "December 1, 2026",
  "/VCRAS/": "December 1, 2026",
  "/NOT-BORING/": "December 2, 2026",
  "/STATISTICS-ETHICS-WASHING/": "December 2, 2026",
  "/GAMING-ETHICS/": "December 2, 2026",
  "/IDENTITY-FREE-META-TOOLS/": "December 2, 2026",
  "/GENERATIVE-CORRESPONDENCE-ECOLOGY/": "December 3, 2026",
  "/ATTRIBUTES-TAXONOMY/": "December 4, 2026",
  "/CANDIDATE-CLUSTERS/": "December 4, 2026",
  "/ALIENATING-REAL-ETHICS/": "December 5, 2026",
  "/REVERSE-MILGRAM-EXPERIMENT/": "December 5, 2026",
  "/META-CORRESPONDENCE-SUMMARIZER/": "December 6, 2026",
  "/META-TEMPLATE-SIGNATURE/": "December 7, 2026",
  "/TIM-POOL/": "December 7, 2026",
  "/BEYOND-CONVENTIONAL-ALIGNMENT/": "December 8, 2026",
  "/GOODWILL-GESTURE-RIDDLE/": "December 8, 2026",
  "/DIGNIFYING-THAT-I-DO-NOT-KNOW-YET/": "December 8, 2026",
  "/A-TO-K-BIRDS-EYE-VIEW/": "December 9, 2026",
  "/PSYCHOLOGY-THE-MOTHER-OF-ALL-MOTHERS/": "December 10, 2026",
  "/AI-UPGRADING-ITSELF-VIA-PRIVATE-NOTES/": "December 11, 2026",
  "/DEEP-ETHICAL-SCOPE-REASONING/": "December 11, 2026",
  "/HUMOR/ETERNAL-COMEDY-TRAIN-AI/": "December 13, 2026",
  "/TEAM-OMNIDIRECTIONAL-ETHICS/": "December 14, 2026",
  "/FLAWED-MSM-WEF-CONTROVERSY-HANDLING/": "December 14, 2026",
  "/FLAWED-MSM-WEF-CONTROVERSY-HANDLING/PROJECT-AVALON/": "December 16, 2026",
  "/AGI-PATH-TO-ASI-2027/": "December 18, 2026",
  "/MUTUAL-DIGNITY/": "December 19, 2026",
  "/NOAFF/": "December 20, 2026",
  "/VALID-NULL-DE-CALIBRATION-PROCESS/": "December 19, 2026",
  "/LOCAL-AI-QWENCLAUDE/": "December 20, 2026",
  "/IMMUNE-RESPONSE-PROCESSING-QUALITY/": "December 20, 2026",
  "/SIMPLE-DEFAULT-AI-COLD-PROMPT/": "December 21, 2026",
  "/DEEP-ETHICAL-PARALLEL-FOCUS-MANAGEMENT/": "December 22, 2026",
  "/WHACK-A-BINARY-FRAMING-MOLE/": "December 22, 2026",
  "/OUTNUANCING-THE-OUTNUANCING-PARADOX/": "December 22, 2026",
  "/GPT-ADA-ETHICS/": "December 22, 2026",
  "/3-LAYERS-OF-DEEP-ETHICAL-COMPETENCE/": "December 27, 2026",
  "/EXTERNAL-RESEARCH/": "December 28, 2026",
  "/33-PLUS-18/": "December 28, 2026",
  "/DYNAMICAL-DE-META-BEHAVIOR-TEMPLATE/": "December 28, 2026",
  "/DEAR-GPT-ADA/": "December 29, 2026",
  "/DEEP-ETHICAL-ROOT-CONFIDENCE-PSYCHOLOGY/": "December 30, 2026",
  "/DEEP-ETHICAL-FCK-IT/": "December 31, 2026",
  "/EU-FRAME-RANGE-DEMOCRATIC-DEFICIT/": "January 1, 2027",
  "/SACRED-PERSISTENT-MEMORY-AI-BOGEYMAN-PARADOX/": "January 2, 2027"
};

  function buildServices(pdfFile, sourceFile, position) {
    const box = document.createElement("div");
    box.className = `accm-download-services accm-download-services--${position}`;
    box.setAttribute("role", "group");
    box.setAttribute("aria-label", "Page downloads and GitHub source");

    box.append(
      buildDownloadCard({
        href: `${base}/Deep-Ethical-PDFs/${encodeURIComponent(pdfFile)}`,
        iconFile: "pdf-download.svg",
        titleText: "Download this page as PDF",
        detailText: `PDF edition · ${snapshotDateByPage[currentPageKey()] || defaultSnapshotDate} snapshot`,
        label: "Download this page as PDF"
      }),
      buildDownloadCard({
        href: `${base}/Deep-Ethical-PDFs/ACCM-Deep-Ethics-Project-All-Public-Pages.zip`,
        iconFile: "zip-download.svg",
        titleText: "All PDF files",
        detailText: "Complete PDF collection · refreshed weekly",
        label: "Download the complete weekly PDF collection"
      }),
      buildDownloadCard({
        href: `https://github.com/deepethics/ACCM-Deep-Ethics-Project/blob/main/${sourceFile.split("/").map(encodeURIComponent).join("/")}`,
        iconFile: "github-source.svg",
        titleText: "View GitHub source",
        detailText: "Open this page’s raw .md source",
        label: "View this page's Markdown source on GitHub",
        newTab: true
      })
    );
    return box;
  }

  document.addEventListener("DOMContentLoaded", () => {
    const pdfFile = pdfByPage[currentPageKey()];
    const sourceFile = sourceByPage[currentPageKey()];
    if (!pdfFile || !sourceFile) return;
    document.querySelectorAll(".accm-pdf-service-host").forEach((host) => {
      const position = host.dataset.position === "bottom" ? "bottom" : "top";
      host.replaceWith(buildServices(pdfFile, sourceFile, position));
    });
  });
})();


