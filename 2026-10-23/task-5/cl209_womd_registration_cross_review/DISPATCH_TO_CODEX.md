# Review request (please answer in English)

Read `BACKGROUND.md` first, then `REGISTRATION_v0_2_for_review.md`; consult the four definition files listed in BACKGROUND.md as needed. Do not open `WOMD_TRAINING_REGISTRATION_v0_2_DRAFT.md` (an internal copy) or any file outside this folder; do not run code; do not search the web.

You are reviewing a pre-registration that will be frozen and timestamped **before** any WOMD model is trained. Your job is to find problems that would make the WOMD results uninterpretable, misleading, or open to a valid reviewer objection — problems that are cheap to fix now and impossible to fix later.

Give your own judgement. We are not asking you to agree with any choice in the document, and we have not told you which choices we are unsure about.

## What to look at

1. Comparability with the nuPlan study: anything in the data, sample construction, training configuration or evaluation that would make a WOMD-vs-nuPlan side-by-side misleading, and how the paper should state it.
2. Separation between the probe and the formal WOMD study: any route by which probe results could leak into the formal results or their interpretation.
3. Decisions made after the probe was seen (registration §4.8, seed count): is the disclosure adequate; is anything else in the document effectively post-hoc but not labelled as such.
4. The native-preprocessing skip rule (§2.1) and the evaluation-window exclusion rule (§2.2): could either bias the estimands.
5. The analysis list (§4): anything missing that a referee would certainly ask for, or anything included that cannot support a claim and should be dropped.
6. Anything else you consider important.

## Rules for your answer

- At most 10 findings, most important first. For each: (a) the problem in one or two sentences, quoting the registration section; (b) the concrete consequence if left unfixed; (c) the minimal fix (a sentence of registration text or a decision), not a new experiment, unless the experiment is the only fix.
- Label each finding **MUST-FIX before freeze** or **OPTIONAL**. Use MUST-FIX only if leaving it would change what a conclusion can claim.
- Do not propose extra robustness tests, sensitivity analyses or checks unless a specific claim would otherwise be unsupported; say which claim.
- No code. No restating the document. If you find nothing important under a heading, say so in one line.
- End with one line: would you freeze this registration after your MUST-FIX items are addressed (yes / no, and why in one sentence)?
