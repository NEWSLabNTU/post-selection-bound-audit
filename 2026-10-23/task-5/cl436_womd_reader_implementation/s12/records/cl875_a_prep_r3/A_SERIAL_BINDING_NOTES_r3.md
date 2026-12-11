# CL436 A serial preparation · r3 binding changes

Use the existing r2 serial design for resource accounting, capacity, order, host scope and scientific reporting. This overlay changes the source inventory and the refusal-classification contract.

## Stage the source leaves before the adapter exists

The signed source plan for `extract_a_s0.py` contains six groups with genuine input leaves: the original cache index, stage-0 rows, native exceptions and the three original ledger groups. Each original group supplies its header, index, action identities and exact NPZ shards. The extractor uses the source inventory for both writing and verifying an extract. The inventory continues to require canonical positive roots, protected-location separation, unique leaves and the requested group and digest. The extractor checks the opened bytes and existing S0 identity rules.

The final release builder continues to use its full inventory and all prior release-evidence, adapter, environment, launcher and artifact checks. The later staging operator first verifies the source-to-extract receipt, then makes and checks the adapter, then binds the eligible outputs and evidence in the separately authorized full release plan.

## Bind each refusal to its own child

Before the child runs, the fixed controller captures the designated root, registered phase, signed mode and root snapshot. Under the existing registry lock it resolves prior claim status for the evaluation identity across roots, excluding the reservation for the current invocation. Pass `True` for a known prior claim, `False` only for a successful known-empty result and `None` for unknown. The controller obtains the actual PID and exit code from its child reap receipt.

```python
invocation = ChildInvocation(
    root=bound_run_root,
    phase=phase,
    mode=bound_mode,
    pid=child_receipt["pid"],
    exit_code=child_receipt["exit_code"],
)
disposition = consume_refusal(
    invocation, before, child_history_path, prior_identity_claim, durable_record
)
```

The classifier checks the root snapshots, then uses confirmed access or occupancy evidence where present. A standalone clean refusal requires the registry's known-empty result and agreement between the history and the independent arguments, including root, phase and seed, mode, PID and exit code. A mismatched or unbound history on an otherwise empty root yields uncertainty. Record the disposition under the current stop policy. The classification grants no retry, changed-root recovery or joint restart.
