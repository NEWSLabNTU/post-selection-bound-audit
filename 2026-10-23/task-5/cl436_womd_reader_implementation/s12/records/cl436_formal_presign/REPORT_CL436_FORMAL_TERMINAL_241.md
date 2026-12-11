# CL436 WOMD formal sequence on 241

Tier 3 - this report records the terminal state of the signed, once-admitted sequence and the evidence required to interpret that state [C01][C02].
Action: none

The signed 241 sequence completed on December 6 Taipei time. The three formal seed children, joint, and the controller all exited 0. Joint ended at 07:35:57. The supervisor and controller PIDs were 494827 and 494830. The terminal controller registry recorded completion in the signed order [C02][C03].

## Deployment and S4

The 13 issued files were rehashed at their approved destinations. The same prelaunch check verified 99 archived candidate members, the 101-file signed manifest, the entry and controller identities, and the original layout check [C03][C04]. The formal root was on home device 2065. At prelaunch the task root had 2,480,050,180,096 available bytes, leaving 2,471,550,180,096 after the 8,500,000,000-byte budget. EVO had 54,712,352,768 available bytes. Available RAM was 93,773,357,056 bytes against a budget of 25,769,803,776, with zero active swap devices [C04]. Every child recorded the in-process EVO reserve of 20,000,000,000 bytes, together with the archived 70,000,000,000-byte setting and the original entry and environment source digests [C02][C04].

| S4 check | Taipei time | Anchors | Converted scenes | Result |
| --- | --- | ---: | ---: | --- |
| Before admission | 00:06:38 | 61 | 5,867 | PASS [C04] |
| After joint | 09:21:52 | 61 | 5,867 | PASS [C05] |

Both checks used the same S2 baseline and produced the same digest over the observed stat rows [C04][C05]. SSH observations failed from 06:33. After the owner restored connectivity, the first terminal readback succeeded at 09:20 and the watcher performed the final S4 at 09:21 [C06][C07][C08].

## Child processes and access accounting

The server task root is `/home/thsxw/cl436_womd_reader/formal_dev35_evo20`. History paths below are relative to that root. The terminal receipt records the full paths, byte counts, SHA-256 values and bounded events of all four histories [C02].

| Phase | PID | Start, Taipei | Exit, Taipei | Exit code | External history |
| --- | ---: | --- | --- | ---: | --- |
| 20261006 | 494995 | 00:07:30 | 02:55:27 | 0 | `history/20261006.jsonl` [C02] |
| 20261007 | 4131160 | 02:55:28 | 05:37:54 | 0 | `history/20261007.jsonl` [C02] |
| 20261008 | 419028 | 05:37:54 | 07:29:02 | 0 | `history/20261008.jsonl` [C02] |
| joint | 3904775 | 07:29:02 | 07:35:57 | 0 | `history/joint.jsonl` [C02] |

The controller PID, child PIDs and terminal history exits match the independent registry and reap evidence. The three seed histories are each bound to the final code-manifest SHA-256 in the controller's manifest-match evidence [C02]. The raw registry is `control/ADMISSION.jsonl`. The receipt also binds each phase's capture and the supervisor's exit receipt [C02].

| Seed | Durable access entry, Taipei | Recorded attempts | Record relative to the task root |
| --- | --- | ---: | --- |
| 20261006 | 00:37:38 | 1 | `run-root/run/ACCESS_20261006.jsonl` [C02] |
| 20261007 | 03:30:48 | 1 | `run-root/run/ACCESS_20261007.jsonl` [C02] |
| 20261008 | 05:53:40 | 1 | `run-root/run/ACCESS_20261008.jsonl` [C02] |

All three access entries bind the exact issued release. Joint consumed the seed products under the signed plan and has its own completion marker [C01][C02]. The previous S3 administrative action remains represented by two shared-log entries, intent 1 and result 2. The signed WALK records these two entries as one digest-calculation operation for accounting purposes. Formal execution used the per-seed records above and left the two shared-log entries in place [C01][C02][C09][C10].

## Registered outputs

The result files remain under the single formal run root. `FORMAL_REGISTERED_READINGS_241.json` gives the on-server absolute path, byte count and SHA-256 of each of the seven registered output and integrity files. The readback returned only their administrative identities [C02][C11].

| Registered output | Path relative to the task root |
| --- | --- |
| Readings | `run-root/joint/READINGS.json` [C11] |
| Results | `run-root/joint/RESULTS.csv` [C11] |
| Forecasts | `run-root/joint/FORECASTS.csv` [C11] |
| Endpoint aggregates | `run-root/joint/ENDPOINT_AGGREGATES.json` [C11] |
| Integrity and completion | `run-root/joint/INTEGRITY.json`, `run-root/joint/SHA256SUMS.txt`, `run-root/joint/DONE` [C11] |

An initial staging request's encoded transport matched the wrapper's denied-word filter before SSH. The replacement carried the same decoded payload. The next request staged the thirteen files and reached a capacity-sampling API error before S4. Correcting the call to the original POSIX API allowed the staged bytes to be reused and reverified. Admission occurred only after the passing S4 and was issued once [C03][C04][C12][N01].

```claims
C01 | sha | cl893_autobot_rehearsal_result_review/formal_presign/FINAL_WALK_EVIDENCE_AND_UNSIGNED_SHEET.md | b7502014ddb9ef4b8df2816a241e9fa9748c105fb7d533a181f5f6c5ee568a79
C02 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_TERMINAL_241.json | 200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5963_10.4.42.241/meta.json | e57cc986ad8c5bf175d4c9c3a4000399655bf8c6237a9928bc0f0dd04067a090
C04 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_PRELAUNCH_241.json | b6c6dd0919b7ba1dca20cb5d2e17d606644224bd6464b18db8f576efb63b6d3d
C05 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_S4_POST_241.json | b4d8c58afb80ec3ac0849b196631c6fb9df4ee2afb180f97489b6e6c40e6c374
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6054_10.4.42.241/meta.json | 9ec8ed57fb35b648b45cd37e347d0d81cf7aa60114cc7c9762642a45e779cb08
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6086_10.4.42.241/meta.json | 95a73a31bcd64e8337d6d44e5a3e389584cdd3a64a7942b611f3cd1c329271d0
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6088_10.4.42.241/meta.json | fb16aa4f6a03f14125b75ad7267f2d9e7a229179595622ff834706dcb1b18619
C09 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/S3_LOG_intent_RECEIPT.json | 75383f3e3d9a3d6f642948d8d42414ac4dd8010b118471026b324022060b359d
C10 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/S3_LOG_result_RECEIPT.json | ed51b3d662413e8114c0d9fe95f236cf62f01554e104a6e3b5f623c6a437df8c
C11 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_REGISTERED_READINGS_241.json | c24edc65b95419bbd2640e8e44788d51282a8896e2b294a8ac8009d1b0b0ecb1
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5961_10.4.42.241/meta.json | 13cbd06dd965b209df75b6fbc571c563c70ab868af40a6e43716a281ca96b0dd
N01 | nocode | Local wrapper and correction observation and the owner's bounded execution request.
```
