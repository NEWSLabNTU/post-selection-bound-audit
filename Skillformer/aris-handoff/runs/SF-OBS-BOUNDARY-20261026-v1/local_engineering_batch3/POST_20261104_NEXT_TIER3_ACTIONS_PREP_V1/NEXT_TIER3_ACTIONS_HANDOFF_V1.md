# Next tier-3 actions handoff V1

Status: local preparation only. Nothing in this document authorizes policy writes, server access, real-data reads, retries, K freeze, A4, GPU use, or training.

## Action 1 — first historical D0 read-only metadata receipt

Parent: `2021.05.14.00.01.18_veh-30`.

Reviewed fixed bindings:

- request V5 SHA-256: `1df92be5dd7a0546b4221e1acdf6fea3756eb397de3aef0dab6e1be8e6a9c2f8`;
- gate v3 SHA-256: `487d99f68c9b0f348d88319f71ca7fef5044c4fc9cfeec66179d01d4b09384c5`;
- runner v4 SHA-256: `48525288dc93d1197ee82c91fb4d88087f280e4bf1c240d3f7b988f4b6409714`;
- init V4 draft SHA-256: `ce61a5162acc3eaaceb65a79ffc5b16ff6743e1921a4d8eb4c8470ab2bd2dc43`;
- fresh Opus 5.5 evidence-rereview PASS SHA-256: `3e7b4c0a23487dde16e147232ff0b5770acc5252e7dd6831a958168c0590169d`;
- current real policy SHA-256 at preparation: `66e30d76b371ffc5722dff6edb21e879d085d9e824180c76e7ce1a804ba0dec7`.

Only future runner command:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\first_d0_metadata_receipt_runner_v4.py metadata-receipt
```

The read boundary remains fixed: read the approved JSON/text engineering evidence and lstat referenced arrays without opening array contents; no DB, map, loader, model, GPU, error calculation, or scientific analysis. The four resource gates wait at most 1,800 seconds; remote and local outer limits remain 2,520 and 2,580 seconds. One runner start only; no retry, cleanup, or automatic reconnect; close before evidence interpretation.

Still required from the user immediately before execution:

1. explicit approval of the local policy init/open and the one runner command;
2. current fact that no other-mainline server action is running, or a separately reviewed coexistence decision;
3. confirmation that the next other-mainline preflight/launch is at least 20 minutes away;
4. a new occupancy window ID and an unreleased user-guaranteed hold;
5. VPN connected and local machine awake;
6. the full approval wording to persist verbatim.

`FIRST_D0_METADATA_APPROVAL_TEMPLATE_REVIEWED_V1.json` deliberately leaves these runtime facts false/null and is therefore fail-closed and non-executable.

## Action 2 — two V0 preserved-failure retries

Latest authenticated local V0 ledger at preparation: revision 266, SHA-256 `309e9c4cc5652f9d949b9b7c65dbd4462b82d5bb8cac545ffea3977db19855d4`.

Both targets remain `FAILED_PRESERVED`, have one historical attempt, and have no active attempt:

- `2021.07.22.17.54.22_veh-17`;
- `2021.07.23.00.10.00_veh-47`.

Reviewed tool bindings:

- gate v11 `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`;
- driver v16 `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`;
- runner v7 `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`;
- retry preparer v2 `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`;
- retry validator v2 `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`;
- fresh Opus 5.5 evidence-rereview PASS `518e8e4c3ba0e3d8b8ad73f420ec9fbee75071721ec7f0c19a819efaf2546277`.

No real retry bundle is generated yet. It still needs a current server window, a valid clock record for that window, explicit per-parent retry authorization records, a fixed reviewed real bundle/request, real-policy initialization, and separate approval for control upload and extraction. The old failed attempts and evidence remain preserved.

## Ordering

Complete and accept Action 1 and both retries before refreshing the read2 catalog. K remains unfrozen and A4 remains locked throughout.
