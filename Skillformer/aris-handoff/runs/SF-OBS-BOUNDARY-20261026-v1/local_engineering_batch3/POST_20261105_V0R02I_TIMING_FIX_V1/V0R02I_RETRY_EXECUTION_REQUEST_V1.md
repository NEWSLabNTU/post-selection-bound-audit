# V0R02I timing-fixed preserved-failure retry execution request V1

Status: `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`

## Scope

- contract / role / parent: `SF-OBS-BOUNDARY-20261026-v1` / `V0` / `2021.07.23.00.10.00_veh-47`
- batch/attempt: `v0r02i` / `v0r02i-2021.07.23.00.10.00_veh-47`
- pre-run state: `FAILED_PRESERVED` in ledger revision 268, SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`
- all earlier failed/unknown-partial attempts remain preserved; `v0r02g` and `v0r02h` were local-only BLOCK packages and were never initialized or executed
- canonical retry sidecar SHA: `8704c9ce92acdb1f818cd06f8db88d34168f7dfe125ad2f8f27658dd3de5b8bc`
- user decision: `保持 20:00 cutoff，将下一主线改为不早于 21:15，修好后马上送审`

This request authorizes no policy mutation or server action. `v0r02f-hold` is released; `v0r02g-clock-hold` remains active until explicitly replaced or released. Final execution approval must name the exact hold.

## Fixed bundle

- plan: `136dfd3e2458dca3d1ab80b181b0de039db29f1342311543934fe0cb50bd4513`
- control script / manifest / upload list: `2366f7181460725efac47baf71baa0a1bbfb005c855922836312ea2ba6bcd0cf` / `8dfb4c5d2b2555574332f6f0760f40329c3ff0e30266524ff035cd085f269253` / `410f13b5fa6a10af294f7fc68bbec0c0a2540e5a138d8881d38e7e52ef92084b`
- worker / extraction / control policy: `648b2097187f89f2a40c831c43d0b0f6a5081f40a5a6f8accb91f6f755196500` / `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d` / `7f999210df3ff047d826b0c327ed99f1ca44c9c4c7a3bcc98661dd1961f9f67d`
- strict validation result: `b0d155691e33f780bdad685a564d3691c698715fef62e916fbc2e9496d1fab71`
- fixed gate/runner/driver/preparer/validator SHAs: `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f` / `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58` / `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b` / `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee` / `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`

Validation establishes one V0 FAILED_PRESERVED parent, longest path 234 `<240`, script 21,803 B `<1 MiB`, and exactly one empty `CUDA_VISIBLE_DEVICES=`.

## Time and resources

- clock SHA / offset / RTT: `6318b7466361552f9e0533c354f2abc71bddf859e25ed5c4e2f0d89eede6dccf` / `-159 s` / `0.8909999999996217 s`
- cutoff / deadline / expiry / next mainline: `20:00 / 20:05 / 20:50 / 21:15` on 2026-11-05 UTC+08:00
- deadline worst-case end: `20:05 + 18 min = 20:23`
- protected boundary: `21:15 - 48 min = 20:27`; margin after worst-case end: 4 minutes
- unchanged caps: read `6,855,798,784 B`; rchar `37,999,635,661 B`; output `261,095,424 B`; AS 8 GiB; fsize `186,646,528 B`
- unchanged hard gates: load1 `<=24`, MemAvailable `>=8 GiB`, I/O PSI some/full `<=10/5`, wait `<=1,800 s`; start gates `<=2/1` for two consecutive samples; timeout 1,080 s
- CPU only; no GPU

Any clock, cutoff or gate refusal stops; no threshold relaxation or deadline extension.

## Final approval and exact commands

Final approval must bind an unreleased hold, VPN/awake, quiet window through at least 21:15, `running=false` with five null coexistence fields, this request SHA, sidecar SHA, attempt id and fresh PASS SHA.

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02i control-upload
```

Only after close, control engineering PASS and record-result PASS:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02i batch-extract
```

Each runner runs at most once. Return/denial is followed by close before reading evidence. No retry, cleanup or automatic reconnect. Any failure/unknown state preserves the hold; arrays and loader remain untouched.
