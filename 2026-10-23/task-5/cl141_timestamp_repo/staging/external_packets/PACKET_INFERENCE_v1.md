# Request for an independent research opinion: statistical inference under crossed vehicle/date dependence

We would like your candid, independent view on how to handle statistical inference in the study described below. There is no expected answer; criticism and alternatives are welcome. Where you rely on your own knowledge rather than on this document, say so.

## 1. The study in brief

- Multi-agent trajectory prediction for autonomous driving on nuPlan. Public architectures (AutoBot first, Wayformer later) are retrained and then frozen. Each model natively keeps the K agents nearest to the prediction target and drops the rest.
- Per evaluation window, the input set can be modified by deleting one kept agent or by swapping one kept agent for one that was dropped. The loss is the Top-1 ADE of the logged ego vehicle over the first 3 s, in millimetres.
- Pre-registered policies that see only decision-time information choose at most one action per window or abstain. They are fit on a development split, frozen, and evaluated once on a sealed confirmation split.

## 2. Estimands

Four parameters per model, each a mean gain in mm with every vehicle-day weighted equally (windows are averaged within a recording, recordings within a vehicle-day):

1. net gain of a learned deletion policy over taking no action;
2. gain of the selected deletion over a uniformly random deletion under the same gate;
3. gain of the selected insertion over a uniformly random insertion for the same deleted agent;
4. gain of the selected insertion over leaving the freed slot empty.

The stated target of inference is conditional: the expected gain of the frozen policies given the registered vehicle–date composition of the confirmation split. No superpopulation claim is intended. A practical margin Δ is defined as 1% of the mean baseline loss on the development split.

## 3. Data structure relevant for inference

- **Development split:** 40 vehicle-days, 146 recordings, about 2,900 windows; 14 distinct vehicle-ID tokens and 34 calendar dates. City groups (vehicle-days / vehicle tokens / dates): 23/7/19, 6/3/6, 4/1/4, 3/2/3, plus 4/3/3 with unverified city.
- **Confirmation split (sealed):** 243 vehicle-days, one recording each. Only 27 distinct vehicle-ID tokens and 86 calendar dates; 23 tokens recur on several days and 62 dates contain several vehicle-days. Linking vehicle-days that share a token or a date gives three connected components of sizes 150, 92 and 1.
- Vehicle-ID tokens come from file names. They are not verified to identify the same physical vehicle across days.
- The development and confirmation splits share all 14 development vehicle tokens and 29 dates. The predictor's training split shares 26 tokens and 44 dates with the confirmation split.

## 4. The registered method and what is known about it

- Registered design: city-stratified, vehicle-day-level paired studentized bootstrap, 10,000 replicates, four 98.75% intervals (Bonferroni), judged against 0 and Δ.
- Synthetic validation of the implementation (2,000 simulated data sets per scenario), family-wise non-coverage with a nominal 5% target: independent normal 0.0305; heavy-tailed 0.023; skewed 0.034; sparse actions 0.0375; an injected crossed vehicle-by-date dependence stress scenario 0.512. The stress scenario was designed as a failure test and is not an estimate of the dependence in the real data.
- An earlier exploratory screen on an artificial 243 × 27 × 86 layout with strong crossed dependence gave simultaneous coverage of 15/50 for day-level i.i.d. resampling and 46/50 for a two-way ("pigeonhole") cluster bootstrap candidate. The candidate has not been validated beyond that.
- A descriptive sensitivity analysis is already specified: unstratified whole-cluster bootstraps by vehicle token and by date, reported as variance ratios against a day-level reference, and leave-one-cluster-out influence ranges. It produces no confidence intervals.
- A development-side dependence diagnostic with the same implementation will be run after training and before the confirmation split is opened. By rule, "no dependence detected" does not by itself license formal inference.

## 5. Governance facts

- In the protocol, "formal population inference" is closed by default.
- A rule set on 1 November required that any route to open it (method specification and validation plan) be frozen before predictor training started. Training started on 8 November without such a route. Under that rule, formal inference therefore stays closed.
- A later rule requires the methods of the descriptive sensitivity analysis and of the dependence diagnostic to be frozen before the first look at any development-split model result.
- The protocol leaves open the possibility of approving a route to formal inference later, provided it is specified and validated before the confirmation split is unsealed and before any result is seen. Approval is not guaranteed.
- Current state: one predictor seed has finished training and two more are finishing; no outcome labels of the new models have been looked at on the development split; the confirmation split is sealed. The lead author has roughly six to seven weeks of full-time work left on site.

## 6. Questions

Please answer each one. Brief is fine where you have little to say.

1. With formal inference closed, what can the paper legitimately claim from the confirmation split, and how should the estimates and intervals be presented?
2. Should the authors try to open formal inference before unsealing? What would a credible method and validation look like for this dependence structure (crossed, few vehicle tokens, unverified identity, three components)? List the options you would consider, with their costs and risks.
3. Does it matter in substance that the pre-training deadline was missed, if the method is fixed before any development or confirmation outcome is seen? How should this be disclosed?
4. How are reviewers at robotics / machine-learning venues (including IEEE journals and conferences) likely to view each choice: closed with descriptive intervals, versus opened with a method validated after training started but before unsealing?
5. What should be pre-specified now, before the first development look and before unsealing, to make the eventual claims as defensible as possible?
6. Anything else the authors should hear on this point.
