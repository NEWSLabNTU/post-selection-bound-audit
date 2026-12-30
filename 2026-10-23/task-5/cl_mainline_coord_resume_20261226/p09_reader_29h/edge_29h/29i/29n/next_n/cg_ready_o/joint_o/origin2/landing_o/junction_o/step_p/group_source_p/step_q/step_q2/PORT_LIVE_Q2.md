# P09 trusted deployment supplement for CL812

The four independent modules are local29p.py, bounded_q.py, linux_q.py and live_q2.py. MODULES_Q2.sha256 pins the combined 20-module flat set, including the 14 PORT_JUNCTION entries, native_dev_p.py and native_dev_q.py. Keep access2/holder_o.py as the sole holder_o.py. Use one copy of each module in a single protected installation. The 142 original-domain package may carry this same set. In that case use only the verification command. Do not install two copies. Keep the engine, trusted loader, interpreter, dependency pins and site-specific services under their original separate approvals.

## Software-only commands for the original installer

These commands have not run. Under a separate deployment order the independent installer supplies STAGE as an authenticated absolute flat directory and NEW as a fresh absolute destination outside STAGE in the approved immutable software area. The destination and parents must already have protected ancestry and authorized creation defaults. No path from a worker or from an unverified archive. Require the approved interpreter identity first. The interpreter path below comes from the prior environment record. There is no new environment observation.

```sh
set -eu
: "${STAGE:?approved flat software stage required}"
: "${NEW:?approved new module directory required}"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
printf '%s  %s\n' 'a66566fbd7142f1c3d1874293b1a83d44c35efa11565bf978121adde4c17c122' "$STAGE/software_q2.py" | sha256sum --check --strict -
printf '%s  %s\n' '09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f' "$STAGE/MODULES_Q2.sha256" | sha256sum --check --strict -
"$PY" -IBS "$STAGE/software_q2.py" install "$STAGE" "$NEW"
"$PY" -IBS "$STAGE/software_q2.py" verify "$NEW"
```

If the authorized 142 installer has already placed the set, NEW is that installed directory. Retain both software checksums and omit only the install line. An unexpected failure in either route stops the installation. Preserve the first partial target, do not retry using verify. This helper verifies only the named software bytes. It never traverses the installation, changes permissions, loads target modules, launches workers, accesses the development root or writes any operational record. The external installer still verifies isolation, actual imports and any extra software in the environment. Do not install this helper, the manifest, prior scorer, generator, test or audit modules as runtime imports.

## Calls inside the original trusted domains

Use the original pinned isolated -IB loader with protected paths and fresh per-process channel objects. Retain PORT_Q.txt prerequisites including the bounded worker and transfer timers. Do not run this text as an entry, it documents the existing launcher calls. Authority remains with the original providers. No completed receipt for the current member is needed at admission.

1. After the separate source holds Batch.prepare output, use junction_o.review(plan,prepared=prepared,prior=prior) and junction_o.accept_at_source(batch,plan,reviewed=reviewed) exactly once in the respective original domains. The approved original observation supplies accepted(batch). Parent and child separately create live_q2.channels(operator=operator,supervisor=supervisor,peers=peers,sockets=sockets) from their original protected credentials and preconnected control, vault and observer peers. The peer records and Linux socket checks are unchanged.
2. In the protected parent call the following function once per live authorization. loader is the importable top-level function of the approved child provisioning module. No closure, secret, socket, Batch, snapshot, release body, terminal record or development capability is an argument to spawn. The original installation must independently authenticate the callable and disallow extra inherited capabilities.

```python
result = live_q2.parent(plan, seed, loader=loader, watch=watch,
    lifetime=worker_seconds, grace=cleanup_seconds, prepared=prepared,
    prior=prior, accepted=accepted, original_code=original_code,
    review_bytes=review_bytes, channels=parent_channels)
```

3. The sole child bootstrap invokes loader(seed) inside the fresh member. It returns a dict with exactly the arguments below. The child uses the existing native_dev_q.Development with original.admit, acquire and groups. The external holder must establish the actual same-generation approval, independent exclusion and delivery before enabling those methods. There is no second resolver, group table lookup or source scan. The independently trusted journal remains separate from proof.

```python
dict(plan=plan, binding_bytes=binding_bytes, proof=proof, original=original,
     journal=journal, authority=authority, engine=engine,
     original_code=original_code, review_bytes=review_bytes,
     channels=child_channels, receive_seconds=receive_seconds, take=take)
```

4. Only after one_transfer and the authenticated live target event, inside the original Batch process, call the following. publish(raw) must send the exact ready bytes once on the protected existing control path and return True only on successful publication. The ready bytes bind the canonical target, active entry, source PID and both summary and proof hashes. They carry no authority. The source must obtain its summary from the original custodian commitment. Its witness independently matches the sender to the held Batch and exact reservation.

```python
live_q2.source(batch, plan, seed, pid=pid, binding_bytes=binding_bytes,
    proof=proof, entry=entry, summary=summary, token=token, key=key,
    root=source_root, child_ids=child_ids, seconds=send_seconds, publish=publish)
```

5. In the worker, take(address,entry) authenticates the publisher, consumes that exact ready message once and returns (ready_bytes,pins). The original independent service supplies pins with address, entry, summary, source_pid, token, key, root, source_ids and attestor as in PORT_Q.txt. Never derive pins from the ready message or pass a key through the parent. The original endpoint carries all 14 frames and EOF. The independent consume and received services, trusted snapshot and one dev stream remain mandatory. Never call child_exit in parallel. No automatic retry.
6. The vault service verifies the authenticated peer and fresh nonce before dispatch. Its original operation handler calls live_q2.vault(plan,seed,raw=raw,peer_pid=peer_pid,operation=operation,**evidence) with the original canonical custody2._Link.call bytes. For withdraw_first use independent, entry, vault from the current closed writer events and custody roots. For archive_once use archive_root, control, observer, observed, first, confirmation as specified in PORT_Q.txt after actual exit. Only the local digest is returned. The original service independently proves denial, durability and the actual outcome before returning its existing request-bound response. Observer and control receipts cannot be constructed from the caller's assertions.
7. The unchanged parent performs the bounded wait, records the actual status, requires zero and validates the sealed evidence, withdrawal, independent accounts, archive confirmation, commit and closed. Only after ACCOUNTED does finish read the protected watch receipt and administrative records for this member, cross-check PID, entry, pre-exit and post-exit digests, independent account events and final archive. On failure preserve original records and stop the batch even if an earlier closed marker exists. Never give this local return alone the force of authorization for another member.

## Still external

The authorized installer must supply the real software location, active build and trusted interpreter evidence, dependency and engine installation, immutable module origins and exact loader. The original parties must supply authenticated source readiness and credential delivery, the independently bound active plan, role separation, private and administrative roots, timers and outer containment. Actual PID, delivery, read counts, withdrawal, durable archive and independent closure arise only during or after execution. None has been observed in this local supplement.
