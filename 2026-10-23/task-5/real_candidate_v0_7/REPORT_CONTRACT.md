# v07 comparison reporting contract (local candidate)

Only comparison/compare_worker.py changes runtime logic. exact_inputs.py, native
datasets/models/capture/HDF5 adapters, scientific inputs, shared shell, limits,
authorization, scopes and cleanup are unchanged. No server work is performed here.

## Report-only conversion

The converter makes a new container tree; it never mutates compared inputs or the
comparator's difference object. Exact Python None/bool/int/str and finite binary64
float are retained. Lists/tuples become new JSON arrays; dictionaries require exact
string keys. Signed zero remains a binary64 value. No float cast or rounding occurs.
After NumPy is already imported, exact np.bool_ converts to bool, and concrete
signed/unsigned 8/16/32/64-bit integer scalars convert directly to Python int. This
preserves all integer bits, including uint64 above 2**53; the consumer uses Python
json.loads, not a JavaScript numeric conversion. No NumPy import occurs in this helper.

NumPy arrays, NumPy floating scalars, bytes, other objects/subclasses and non-string
keys reject with a field path. Nonfinite report floats reject; scientific NaN/Inf
comparisons remain unchanged and the comparator expresses their differences in
hex strings. Cycles and nesting beyond 64 reject. No default=str/repr fallback,
array expansion, loss of unknown fields or scientific-difference truncation.

## Actual outlets

1. compare -> Events.emit -> report_bytes -> strict report_value -> JSON bytes ->
   existing event-file capacity check -> write+flush. Only then increment
   target_pairs and update scene_diff. Count means durable-to-file-stream complete
   target events, whether equal or different, not attempted or equal-only targets.
   It does not claim physical-disk fsync or final transport acceptance.
2. Successful complete comparison, current-scene difference stop, or caught error
   -> scientific_report -> same converter/JSON capacity check -> unchanged
   linux_kernel.write_json -> checks.json. A summary conversion/capacity failure
   becomes bounded STOPPED diagnostic with observed saved-event counts; it cannot
   remain EXACT_MATCH_ALL. Error records do not dump locals or scientific inputs.
3. Namespace result.json still contains worker/cleanup/resources, not a duplicate
   scientific difference object. Shared protocol transports the fixed four file
   byte streams, checks their sizes/SHA/final frame, then the existing local JSON
   consumer validates status/exit/counts. No protocol or receiver alteration.

The original comparator's coordinates are at most its existing first 16 mismatch
coordinates; hex payloads retain the original existing conditions/limits. v07 adds
no further difference truncation. A reporting failure remains an execution failure.
Previous v06 lost Wayformer details cannot be reconstructed by this revision.

## Checks and boundaries

Use installed local NumPy only; no installation, Torch/Lightning/HDF5 SDK import,
Linux operation, real scene or network. Independent manual expected differences
are sent through actual Events, scientific_report, shared write_json, protocol
frames/Receiver and actual validate_result. A reused synthetic 151/1463 loop fixture
substitutes SDK/source/resource interfaces explicitly and checks saved-event counts
and current-scene stop; it is not native scientific acceptance. The actual REAL
main uses real public ssh-keygen/config and stops only at outer transport.

No USER execution approval is included. Both pending templates remain false. New
local run output would be real_candidate_v0_7/execution_real_attempt1. Existing
scope identifiers remain byte-identical and require normal live absence checks;
there is no automatic remote cleanup or retry. Parent review precedes the separately
instructed, already user-authorized one REAL run. This local delivery launches none.
