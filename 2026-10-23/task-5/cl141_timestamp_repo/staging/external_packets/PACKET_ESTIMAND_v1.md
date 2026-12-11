# Request for an independent research opinion: which estimand should a sealed-split evaluation target?

We would like your candid, independent view on one decision in the study described below: what exactly the confirmation analysis should estimate. There is no expected answer; criticism and alternatives are welcome. Please answer the questions in section 4 directly. Where you rely on your own knowledge rather than on this document, say so.

## 1. The study in brief

- Trajectory prediction for autonomous driving on nuPlan. Public architectures are retrained and then frozen. Per evaluation window, a pre-registered policy that sees only decision-time information may delete one input agent, swap one input agent for an agent the model had dropped, or abstain. The loss is the Top-1 ADE of the logged ego vehicle over the first 3 s, in millimetres.
- Policies are fit on a development split (40 vehicle-days, 146 recordings), frozen, and evaluated once on a sealed confirmation split.
- Four parameters are reported, each a mean gain in mm in which every vehicle-day has equal weight (windows are averaged within a recording, recordings within a vehicle-day): net gain of a learned deletion policy over no action; selected deletion over uniformly random deletion; selected insertion over uniformly random insertion for the same deleted agent; selected insertion over leaving the freed slot empty. The random comparators are computed as exact averages over all eligible alternatives, so they add no sampling noise.

## 2. Facts about the confirmation split

- 243 vehicle-days, one recording each. Windows lie on a 15 s grid along the recording, at most 20 per recording; each window uses 2 s of history and is scored on the following 3 s, so the scored intervals of different windows do not overlap.
- Only 27 distinct vehicle-ID tokens and 86 calendar dates occur; 23 tokens recur on several days and 62 dates contain several vehicle-days. Linking vehicle-days that share a token or a date gives three connected components of sizes 150, 92 and 1. The tokens come from file names and are not verified to identify the same physical vehicle.
- The development split shares all of its 14 vehicle tokens and 29 of its dates with the confirmation split. The predictor's training split shares 26 tokens and 44 dates with it.
- No outcome of the new models has been looked at on either split. The frozen model and frozen policy make every window's gain a deterministic number once the data are fixed.

## 3. Three candidate targets

- **A. Realized average.** The vehicle-day-equal mean gain over these 243 recorded vehicle-days. Once computed it is a fixed number.
- **B. Conditional expectation given composition and shared effects.** The identities of the 243 vehicle-days (which token, which date, which city) and any vehicle-level and date-level effects are treated as fixed. What is random is each day's residual: which scenes happened to be recorded on that vehicle-day. The target is the average over the 243 days of each day's expected gain. The authors derived that, if the day residuals are independent with mean zero, the usual day-level sample variance of the mean is biased upward for the variance of this estimator (it also contains the spread of the days' expected gains), so day-level intervals are conservative under that assumption. This is an asymptotic statement and can fail with rare large gains.
- **C. Superpopulation.** The vehicle-days are regarded as draws from a larger population of vehicles and dates. Vehicle and date effects are then random, and inference must handle crossed dependence.

Current state of the registration: the written target matches B ("the conditional expected gain of the frozen policies given the registered vehicle–date composition of the confirmation split and its shared effects"); the realized average A is to be reported descriptively; no superpopulation claim is intended. The registered resampling method is a vehicle-day-level bootstrap. Formal inference is currently closed by protocol, and the authors plan a bounded simulation study on the real vehicle–date incidence structure (metadata only) before deciding whether to apply to open it.

## 4. Questions

Please answer each one. Brief is fine where you have little to say.

1. Which target (A, B, C, or another) should be primary, and why? What exactly would each allow the paper to state?
2. Is B a coherent estimand? What is random under it, which assumptions does it need (for example about interactions between vehicle and date effects, or about dependence between days' residuals), and which inference procedure matches it? With one recording per vehicle-day and at most 20 windows, can the within-day variation it relies on be estimated at all?
3. How will readers and reviewers interpret results reported under each target, and what wording keeps the text from implying more than the target supports?
4. If the authors keep one target as primary but also want a statement that generalises beyond these 243 vehicle-days, how should primary and secondary roles be organised, and what must be fixed in advance?
5. Is sharpening or changing the written target now, before any outcome has been seen, a problem? How should it be disclosed?
6. Anything else the authors should hear on this point.
