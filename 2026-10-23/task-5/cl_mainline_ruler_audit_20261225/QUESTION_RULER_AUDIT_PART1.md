# Audit request: are the compared quantities measured with the same ruler?

You are an independent reviewer from a different model family. Materials A–F follow this request verbatim. A is an internal results board for a research paper on auditing hindsight agent selection in trajectory prediction; B is a one-page statement of the research logic; C, D, E are frozen analysis contracts/registrations that define the quantities; F is an internal note on one comparability gap that is already known.

## Why we ask

The project owner suspects a recurring design flaw: quantities that the board places side by side, or divides by one another, may not share the same baseline, action set, window population, weighting or tuning. One instance is known and documented in F: the hindsight bound H is taken from the native prediction over the raw replacement menu, while the realised gains W1, W2 and W4 are measured from the calibrated prediction C. Do not spend effort re-deriving that instance. We need to know where else this happens and what it does to the readings.

## What to do

1. List every quantitative comparison, ratio, ranking or juxtaposition that A makes or invites: across models, across datasets, across arms within a model, and between a bound and a realised gain. Include table rows that put models in adjacent columns, the five conclusions, the "can write / cannot write" table and the proposed abstract sentence.
2. For each, determine from C, D, E (cite material and line or table row) whether the two sides agree on each of these dimensions. Mark each as same, different, or cannot be determined from the materials:
   - origin or baseline the gain is measured from;
   - action set (what may be chosen or applied; whether abstention, deletion or continuous corrections are included; number of actions per window);
   - window population and denominator, including what value the quantity takes on windows with no legal replacement;
   - weighting (scene-equal, day-equal or other);
   - information and feature view, and what each arm is free to tune;
   - whether thresholds and gates are absolute or relative to the model's own error scale;
   - seed aggregation and which seeds count;
   - uncertainty method and level;
   - anything else you find that makes the two sides non-comparable.
3. For each comparison give: whether the board's reading is unaffected, needs restating, or is not supported; the smallest additional number or conversion that would restore comparability; and whether that number can be obtained without reading labels again, given what the materials say is stored.
4. List the definitions you could not determine. The AutoBot and Wayformer WOMD analyses follow an earlier addendum (called A04 in C) that is not attached; say where your judgement depends on it.
5. For each of the board's five conclusions and for the abstract sentence, say whether it survives this audit as written, and if not, give a rewording that stays within the evidence.
6. Add any comparability problem or check that you think we have not considered.

## How to answer

- Be concrete and cite lines. Separate what the materials establish from what you infer.
- Do not assume the board is right, and do not assume it is wrong.
- State your confidence for each verdict.
- Numbers from one model (DenseTNT) are internal and must not be repeated outside this answer.
