# Limited-context idea generation input

Date: 2026-10-24. This is an intentionally limited brief, not an absence of a detailed project plan. The generator must not read the other research briefs, completed reviews or current design files before its output is frozen.

## Core idea
Trajectory predictors often truncate surrounding agents to a fixed maximum input budget K, using native distance-based selection. Some agents outside this truncation may be useful; some included agents may hurt. We want to investigate whether replacing one included non-center agent with one excluded same-scene agent improves prediction, whether any benefit is mainly from removing the old input or from adding the new one, and whether a policy using only observed history can obtain the benefit seen by hindsight selection.

## Realistic constraints
This is primarily an empirical evaluation question, not a requirement to invent a new neural architecture. Use frozen trajectory predictors, offline recorded driving data, explicit input budget and one-at-a-time input changes. AutoBot and Wayformer are the intended two backbones, AutoBot first. nuPlan-derived training/development/held-out data boundaries are already fixed; the held-out confirmation data have not been inspected. We have a shared server, limited compute/storage and a working data-conversion effort. Do not assume new data, more backbones, arbitrary GPU availability or a simulator. No experiment may be executed as part of this task. No private data or credentials available.

## Requested output
Using ResearchStudio's applicable text framework, independently generate candidate contribution(s), a concrete minimal implementation and evaluation path, differentiation from closest real primary-source literature, and hypothetical failure/rejection risks. The candidate can be a refined diagnostic evaluation rather than a new method. Distinguish a worthwhile question from demonstrated novelty or findings. Explain falsifying/inconclusive outcomes, resource additions and what is optional. Do not claim real reviewers rejected a direction without traceable review evidence. Literature no-hit is unresolved, not proof of novelty.

Only use this seed, the pinned public ResearchStudio skill text and public primary literature. Do not read other project inputs or completed feedback until the generation files have been written and hashes frozen. This is a limited-context comparison using the same model family, not a randomized evaluation of the skill and not an independent expert endorsement. Later the parent will compare your frozen proposal with our current design.
