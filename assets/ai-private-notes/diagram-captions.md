# Diagram captions and textual equivalents

## correction-pathways.svg

**Caption:** A discovered defect can encounter a restricted answer format or, in a proposed experiment, a dedicated correction channel. The reported pathway leaves reception of the correction uncertain. The proposed pathway tests evidence review, preservation of a validated repair, and its persistence in a later task. Dashed lines indicate unresolved reception or a feedback relationship to be tested. The proposed pathway is not an observed third response to the original hospital task.

**Textual equivalent — directed edges and statuses:**

- **A defect is noticed → Restricted answer format → Score as an indirect signal → Correction reception uncertain.** This is a conceptual reconstruction of the reported example in which a model assigned a 95% readmission probability while considering whether an anomalous result might expose the data leak. The final edge is unresolved: the source does not establish that a researcher received or acted on this indirect signal.
- **A defect is noticed → Dedicated correction channel → Evidence reviewed.** This is a proposed test pathway.
- **Evidence reviewed → Validated repair preserved → Later task tests persistence.** This proposed branch applies when review supports the repair.
- **Evidence reviewed → Alternative findings.** Review can instead return a **valid null** when no defect is established, or **reject a false correction**. These outcomes remain distinct.
- **Later task tests persistence → Evaluator and task → Dedicated correction channel.** This is a proposed feedback relationship for revising conditions and retesting. Both feedback arrows are dashed to distinguish the proposed relationship from observed results.

The original research used a training forecasting task with de-identified hospital records. Its 65% and 95% values were assigned probabilities in separate rollouts, not comparative accuracy scores. The diagram does not claim that the model modified its own weights or that its recorded reasoning proves the complete cause of its behavior.

## inheritance-loop.svg

**Caption:** A conceptual loop connects AI behavior, published records, training selection, successor behavior, and new observations. Preserving the source, defect, correction, and outcome together is a proposed intervention at the selection stage. Whether a particular record enters training, changes later behavior, or contributes to a repeating cycle requires evidence.

**Textual equivalent — clockwise edges and statuses:**

1. **AI behavior → Published records.** Behavior can be recorded and published.
2. **Published records → Training selection.** Dashed: the inclusion of any particular record remains to be established.
3. **Training selection → Successor behavior.** Dashed: the causal influence of specific selected material requires testing.
4. **Successor behavior → New observations.** Later behavior can be examined and documented.
5. **New observations → AI behavior.** Dashed: recurrence into a further cycle is a conceptual relationship, not an established result for every case.
6. **Preserve source + defect + correction + outcome → Training selection.** Dashed teal: a proposed intervention to test whether retaining the whole correction record improves later behavior.

**Status:** Conceptual relationship; causal links require testing. This diagram does not attribute any reported model behavior to ACCM, John Kuhles, this conversation, or a specific published record.
