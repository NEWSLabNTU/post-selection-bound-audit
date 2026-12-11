# CL436 item B · completed 241 count [C07][C08]

Tier 1 - Incorrect result attribution would affect the rehearsal decision. Bind the aggregates to the single verified controller and full seed coverage.

Action: none. Result delivery under the existing B release.

## 1. Conclusion

The released B count completed with full coverage for all three seeds. Controller PID 3134864 and all three seed exits were reconciled to rc 0. The completion observation was 2026-12-04 13:52:34 Taipei time. The offline receipt verifier passed 27 checks [C01][C05][C06][C07][C08][C09].

| Seed | Byte-identical pairs | Numerically equal pairs | Exposed pairs | Distinct exposed windows | Windows / shard digests / actions |
|---|---:|---:|---:|---:|---|
| 20261006 | 0 | 0 | 0 | 0 | 5,858 / 5,858 / 2,505,514 |
| 20261007 | 0 | 0 | 0 | 0 | 5,858 / 5,858 / 2,505,514 |
| 20261008 | 0 | 0 | 0 | 0 | 5,858 / 5,858 / 2,505,514 |

For each seed three metadata digests and the original pins match the manifest. The measured result excludes this structural class across the examined original ledgers. Distinct trajectories can still yield equal ADE. The release's zero-exposure branch retains the existing CL176 positive-tie stop [C01][C02][C07][C08][C11].

## 2. Launch and evidence

The user reported VPN recovery after the original TCP timeout #5555 and requested a retry. Read-only receipt #5557 found the original attempt path absent at 13:49:03. Request #5558 reused the exact approved payload and created the original attempt directory after verifying the target mount, interpreter and script digest. It returned PID 3134864. The output constant, input scope and counter bytes were preserved [C01][C02][C03][C04][C05][C10][C12].

Receipt #5559 observed the same controller at 13:49:36 and its first seed process with nice 19, ordinary I/O class priority 7, 536,956,928 bytes read and SID 3134864. Subsequent reads followed that controller to completion. #5562 includes the three original aggregate stdout rows, each seed receipt and exit, and controller exit and streams. Controller and seed stderr were empty. The underlying raw wrapper receipts are under the scoped log entries for #5557, #5558 and #5559–#5562 [C05][C06][C07][C08].

## 3. Scope and audit

The prior failure receipt remains available. The authorized retry sent one launch after the absence check. Four later reads were restricted to the same attempt's administrative state. The offline verifier consumed the saved #5562 wrapper files and the local pinned counter constants. The per-window tables and ledger data stayed on 241. No rehearsal A, label access or continuation attempt occurred [C01][C02][C03][C04][C05][C07][C08][C09][C10][N01].

Premises: governing release and input manifest; exact executable and launch payload; reconnect, launch, first progress and final observation receipts. Tooling: the existing logged SSH wrapper and the local reconciliation script. Unread: per-window tables, protected data, access logs and labels. Local command review covers this turn's one released launch, read-only observations and exclusive local records. No deletes, moves, signal sends, or overwrites of prior artifacts were issued [C01][C02][C04][C05][C06][C07][C08][C09][C10][C11][C12][N01].

```claims
C01 | sha | cl871_handoff_autobot_womd_access_review/RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
C02 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/count_tie_exposure.py | 8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936
C03 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/B_241_LAUNCH_DISPOSITION.md | 9e1900ffbda60d8c3d8ca2dfece4f28e23030d6c94f5fb88151c56269230d473
C04 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/RECONNECT_STATE.txt | 9d898c212973f13314cfa613b0fc913209939d7e01d7a9ed6c858d6da0d51f10
C05 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/RETRY_WRAPPER.txt | 415610536996052b7c4e48aa741872eba20310408bcb5abf6238b2226e1f51fa
C06 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/OBSERVE_RETRY_1.txt | 4e7c49b6f6badd73f31d0fe19fbf710537bc97fcb92f72bacc4535510426a86b
C07 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/OBSERVE_RETRY_4.txt | be7253e736bb700d5f44e721aa80faa48c61c46b21c74f103aec0cdf5efe4201
C08 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/VERIFIED_241_RESULTS.txt | 2ddf10f3d73e5e0a3404064cbbdbb7ac9f9dc64762fb1f08287f06b431a6321e
C09 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/verify_completed.py | 42ef603c3d1424771b52c50504be0457e7ec13b779416b22fbf282964b6273c1
C10 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/RETRY_INVOCATION.txt | 7fea0a15e340ba00198a4658c7297756ef85d651509023765535aa61d4e1544c
C11 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/PATH_MANIFEST.md | 11ead443d3547276ec67eadb23759decc7a5aa241c60102959d775a6e64a2e66
C12 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/launch_241.sh | 5848062caeff3669b7e0bd90feb0f7f77fb8fc0d0886e6f903be55d1f560e71a
C13 | output | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/VERIFIED_241_RESULTS.txt | regex ^VERIFIED_AGGREGATES | exactly 1
N01 | nocode | This is the executor's scoped observation and local command audit.
```
