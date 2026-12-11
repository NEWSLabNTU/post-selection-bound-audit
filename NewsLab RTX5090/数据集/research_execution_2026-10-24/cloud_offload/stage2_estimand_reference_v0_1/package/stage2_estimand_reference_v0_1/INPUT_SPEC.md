# Input and estimand contract / 输入规格

## Status and scope

This is a **dev-before-analysis synthetic formula reference**, not an approved
analysis protocol, production evaluation, statistical registration, confirmatory
family, scientific effect/equivalence boundary, new policy, or power/coverage study.
Only synthetic inputs are included. No user's PC/server, credentials, real data,
model service, optimizer, or external network is needed or used by these scripts.
Caller-supplied legality, historical selections and gains are taken as input;
the reference does not validate their scientific provenance or estimate them.

## File shape

`fixtures/handcomputed.json` has `windows`, an explicitly supplied common `weights`
vector, and independently transcribed `expected` results. `RUN_CONFIG.json` fixes
the seed and number of small synthetic property-test ledgers. `INPUT_MANIFEST.json`
records SHA-256 and byte size for all input/specification assets. The archive-wide
`SHA256SUMS.txt` additionally hashes the code, tests, reports and generated results.

Every window is an object with exactly the following fields (only
`joint_probabilities` is optional):

| Field | Contract |
|---|---|
| `id` | Nonempty string; unique within an aggregate. |
| `unit` | Exactly `m` or `abstract_utility`; all aggregated windows must match. |
| `gate` | Historical integer 0 or 1; not bool/float. Effective gate is forced to 0 on an empty legal set. |
| `deletions` | List of `{outgoing, gain}`; outgoing identifiers unique. Includes every legal-swap outgoing; deletion-only outgoings are permitted but excluded from the swap-projection deletion oracle. |
| `swaps` | List of `{outgoing, incoming, gain}` describing exactly the caller-supplied finite legal swap set. Pair identifiers are unique. Gains are Gswap. |
| `selected` | `{outgoing, incoming}` or null. Gate 1 on a nonempty set requires a legal selection. Any non-null selection must be legal even when historical gate=0. |
| `joint_probabilities` | Optional list of `{outgoing, incoming, probability}` with exactly the same pair keys as `swaps`, once each. Nonnegative, exact sum 1 for nonempty legal sets. No clipping or silent normalization. For an empty set use no field or empty `[]`, meaning no distribution/action, not a probability vector summing to 1. |

Gain, weight, and probability scalars accept integers, finite floats, decimal
strings, rational strings (`"1/3"`), or `Fraction` values in Python. Booleans, NaN,
infinities, zero denominators and nonnumeric inputs are rejected. Decimal strings
and fractions are recommended. A float is interpreted from its decimal string
representation. Thus `[0.1, 0.2, 0.7]` is accepted, but a rounded floating sum is
**not** automatically repaired; exact equality to 1 is required.

Exact rational arithmetic is deliberately used for small reference cases. This
does not establish throughput, memory scaling, numerical engineering tolerances,
or readiness for a floating-point production evaluator. No numerical acceptance
tolerance or practical scientific equivalence threshold is selected here.

## One internally consistent random mechanism

For a legal pair a=(o,i), define F(a)=Gswap(a)-Gdel(o).
The default joint probability is `p(a)=1/|A|` over **legal pairs**.
Then `p(o)=n_o/|A|`, and conditional incoming is uniform over its row.
This is generally not uniform outgoing followed by uniform incoming.
An explicit joint distribution is supported solely for consistency demonstrations;
all marginals, conditional fill means and baselines derive from that same joint.
Never mix mechanisms within a decomposition.

For an explicit joint distribution, some pair probabilities may be zero. A row
with marginal zero has no defined `E[i|o]`; its `row_mean_fill` is `None`. If the
historical or forced policy activates a selected outgoing with zero marginal,
`UndefinedConditionalError` is raised rather than inventing a conditional law.
A zero-probability selected *pair* is permitted if its outgoing row has positive
marginal. With gate=0 all policy contributions stay exactly zero, without needing
the selected-row conditional. The exact-expectation random policy uses only
supported rows and is defined even when unsupported rows exist.

Let `R=E_joint[Gswap]`, `ED=E_o[Gdel]`, `EF=E_joint[F]`, and
`rowF(o)=E_i|o[F(o,i)]`. For a historical active selected pair a*:

```
U = g * Gswap(a*)
deletion = g * Gdel(o*)
fill = g * F(a*)
matched_random = g * R
D = U - g * R
deletion_selection = g * (Gdel(o*) - ED)
outgoing_fill_selection = g * (rowF(o*) - EF)
Fexcess = g * (F(a*) - rowF(o*))
D = deletion_selection + outgoing_fill_selection + Fexcess
U = deletion + fill
```

In code the three effect-component names are `deletion_selection`,
`outgoing_fill_selection`, `fill_excess`; D is `excess`.
When g=0 the code directly returns zeros rather than requiring a*/o* to exist.
`random_reference` is the ungated R diagnostic; it can remain nonzero on an
abstention window. It is **not** the historical contribution `matched_random`.

## Policy modes, not newly optimized strategies

- `historical`: uses exactly supplied gate and selected legal action, subject to
  empty-set forced g=0.
- `forced`: opens the gate at each nonempty legal window on its **already supplied
  selected action**. Missing selection is an error. No best-gain search, rank
  change or dev-set action selection occurs. A selected action may have negative
  value even when another legal action is better.
- `random`: the R_swap reference acts on every nonempty legal window, so g=1
  there, with **exact conditional expected** utility R, deletion ED and fill EF.
  It does not draw a single random action or reuse the historical selected gain.
  Expected matched-reference excess and the three expected selection components
  are all zero. Empty legal windows contribute zero and have gate=0.
  The output `selected` field is retained only as input audit metadata in this
  mode; it does not denote a realized random action.

## Distinct oracle domains

```
Hswap = max(0, max_a_in_A Gswap(a)); empty A -> 0
row_fill_oracle = g * max_i_legal_in_actual_selected_row F(o*, i)
fixed_gate_deletion_oracle = g * max_o_in_projection(A) Gdel(o)
```

The row-fill oracle holds the actual gate/outgoing fixed, includes no extra no-op,
and may be negative. The deletion oracle holds the actual gate fixed, is restricted
to outgoing values with legal swaps, and may be negative. The swap oracle alone
has the explicit 0/no-op option. U<=Hswap; fill<=row-fill oracle;
deletion<=fixed-gate deletion oracle. **Do not add component oracles and label that
sum a swap oracle.** In random mode the row-fill oracle is averaged over the
random outgoing marginal; the deletion oracle uses the random mode's fixed gate.

## Aggregation and action-conditional denominator

`aggregate(windows, weights, policy)` requires exactly one explicit, finite,
nonnegative external window weight per window and a strictly positive sum.
The normalized vector `a_w = weight_w / sum(weight)` is shared by **all** terms:

```
zero_extended[k] = sum_w a_w * contribution_w[k]
action_rate = sum_w a_w * effective_gate_w
action_conditional[k] = zero_extended[k] / action_rate  if action_rate > 0
                       None                          if action_rate == 0
```

No windows are dropped per channel and no metric-specific denominator is used.
`matched_random` aggregates `E[gR]`, never `E[g]E[R]`.
Do not replace a ratio of weighted means with a weighted mean of ratios.
`None` serializes to JSON `null`, never NaN or an artificial conditional mean 0.
Oracles use the same common window weights, but Hswap is an unrestricted comparator
and is not zeroed merely because the historical policy abstained. Oracle means
are not labeled historical action-conditional means. There is no automatic
inference of weights from day, recording, vehicle or row counts.

The study's day-equal convention does not specify the within-day
recording/window/vehicle hierarchy here. The separately named
`day_equal_window_equal(day_labels)` helper is a **toy demonstration only**:
explicit day labels -> equal day mass -> equal window mass within each day.
It is not the frozen production weighting rule. The hand calculation proves
that another within-day hierarchy can change the answer while retaining equal
calendar-day mass. Vehicle-day equality must not be called calendar-day equality.

## Units and output

All supplied gains within an aggregate share the declared unit. The bundled
fixtures are `abstract_utility`. If a caller explicitly supplies meters, displaying
a dimensional result in millimeters means multiplying by 1000. Dimensionless
weights, probabilities and action rates are not scaled. Abstract utility is not
automatically converted to mm. No blanket `1e-6 mm` threshold is introduced.

Python outputs contain `Fraction` objects. `jsonable` makes exact rational values
fraction strings and undefined conditionals JSON null. Pair-keyed diagnostic maps
use Python tuple-string keys in JSON (e.g. `"('A', 'x')"`); these are display/audit
keys, not the input schema. `selected` is serialized as an ordered [outgoing,
incoming] list. `RESULT.json` is a reproducible result record, not registration.
The result also binds source-file hashes, the input manifest hash and the stable
test-log hash. Packaging refuses changed source/input/log assets until rerun.
