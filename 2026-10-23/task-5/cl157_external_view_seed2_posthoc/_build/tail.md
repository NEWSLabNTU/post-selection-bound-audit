
## 5. What exists but has not been analysed

- The per-action table (loss under three metrics, Top-1 mode, gain, G_del, G_fill for every action).
- For each window, history-only inputs of every in-set and truncated-out object (positions over the past 2 s, validity, type, size).
- Two more training seeds of the same architecture will be available within days; the same enumeration can be run on each.

## 6. Constraints the authors are under

- The registered definitions (section 2) cannot be changed in response to results. Additional analyses are possible but must be labelled as specified after seeing these numbers.
- The next planned stage is to fit decision-time policies on this development split (a uniform random swap, a constant-velocity closest-approach heuristic, a learned predictor of swap gain, and a deletion policy), with selection by vehicle-day-grouped cross-fitting, and report how much each recovers; then a single sealed confirmation. A policy may read only decision-time history and gets one forward pass of the predictor per window. The design of that stage is not yet frozen.

## 7. What this packet does not contain

The authors' own reading of these tables, and their current plans for the policy stage, are withheld on purpose.

## 8. Questions

1. What do these six analyses show, and what do they not show? Please give your own reading before considering any particular hypothesis.
2. Taken together with section 2, what is now the most plausible account of where the headroom and the worst loss come from? Which accounts do these tables weaken, and which can they not distinguish?
3. Is any of the six analyses, as defined, likely to mislead (through its definition, its support, or the way it aggregates)? Is any number here one you would not rely on?
4. What, if anything, do these results imply for how the policy stage should be designed and what it should report? Please be concrete about what you would do and what you would avoid.
5. Which further analyses of the existing table, if any, could still change the conclusions, as opposed to adding detail?
6. Given that these analyses are post hoc and from one seed, what could a paper responsibly say on their basis?
7. Anything else you think the authors are missing.
