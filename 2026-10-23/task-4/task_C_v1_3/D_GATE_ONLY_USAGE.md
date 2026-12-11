# D gate-only recovery usage

This package performs no recovery itself. D may use the shared module in its
new, separately approved recovery entry.

Python API:

```python
from reservation_semantics_v1 import reservation_for_logical_limit

sizing = reservation_for_logical_limit(logical_limit_bytes=1_073_741_824)
reservation_bytes = sizing.reservation_bytes       # ledger reserve only
logical_limit_bytes = sizing.logical_limit_bytes   # writer before_chunk only
```

Production-entry reservation interface:

```text
python production_entry.py --config <v1.3-config> reserve-logical \
  --task-id <new-gate-task-id> \
  --stage autobot_h5 \
  --component <new-versioned-component> \
  --output-root <new-unique-output-root> \
  --logical-limit-bytes 1073741824
```

Pass `result.sizing.logical_limit_bytes`, not `result.reserved_bytes` and not
`result.sizing.reservation_bytes`, to the H5 writer's `before_chunk` call.

Before batch 2, D must deploy the v1.3 controller at a batch boundary and bind
the new controller code hash and machine-plan hash. An already running v1.2
process cannot acquire this patch without replacement. This document does not
authorize stopping it, closing HELD, writing the production ledger, or running
the recovery gate.
