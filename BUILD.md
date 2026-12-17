# Build notes

Brief (from kit competition.yaml): one reusable fill-in subject-line formula
plus one filled example, under 40 words total; gate is UTF-8 text of
1-280 characters at /output/entry.txt. Pairwise judge, in order: on-subject,
practicality (busy stranger opens it, glanceable, no spam gimmicks),
specificity (concrete recipient/offer details), reusability (few obvious
slots), craft (example follows the formula exactly). Tie-break after win
rate: playoff head-to-head, then smaller text (fewer bytes), then earlier
receipt — so compactness helps but only after quality.

## Variants trialled (local rubric in ../work/variants.py)
1. trigger-fix (chosen, 9.63): [Name], [Company] [recent trigger]: [number]
   fixes for [costly pain]? — example fills every slot; personal + company +
   current hiring trigger + small numbered promise + caused pain; no spam
   markers; 10-word subject.
2. metric-teardown (9.49): [Company]'s [metric] at [number] — worth a
   [minutes]-minute teardown? Strong specificity, but needs a metric the
   sender may not know and reads slightly more like a pitch.
3. mutual (7.82): [Mutual] flagged [Company]'s [pain] — [number] fixes?
   Openable, but relies on a mutual contact and risks sounding invented.
4. question-pain (6.80), saw-ways (5.78), name-ways (5.74): clear but longer
   subjects or vaguer slots.
5. quick-idea (3.13) and losing-leak (2.66): rejected — generic/spammy
   ("quick idea", unverified loss claim) reads as delete-bait.

Chosen entry (21 words, 141 chars/bytes):
Formula: [Name], [Company] [recent trigger]: [number] fixes for [costly pain]?
Example: Maya, Loopwork hiring 12 reps: 3 fixes for ramp time?

"Loopwork" over "Acme" so the example reads like a real company, not a
placeholder. Deterministic Python stdlib only; no model call, no secret.
