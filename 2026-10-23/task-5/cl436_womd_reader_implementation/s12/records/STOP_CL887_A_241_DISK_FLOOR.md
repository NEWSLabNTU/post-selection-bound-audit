# CL887 A on 241 · preflight disk hold

Tier 0 - a read-only preflight report. If this disposition is wrong the rehearsal remains held before staging, recovered by checking the original snapshot against CL886.
Action: none

## Intake and observation

The forwarded CL887 supplement matches its SHA-256 and adjacent PASS. It clears the earlier D checker scope question and preserves the CL886 resource rule. The existing logged SSH wrapper sent one read-only request, number 5578. Its first command queried GPU status through nvidia-smi. The remote command exited 0 with empty stderr [C01][C02][C03][C04][C05][C06][C07][C08][C09].

The snapshot was taken at 18:21:32 Asia/Taipei on 2026-12-04 on newslab-server-241. Both filesystem anchors resolve to `/mnt/evo`. The proposed task root was absent. The named interpreter resolved to the recorded Python 3.10 executable and its digest is in the original stdout. Current CL417 second-pair and MTR WOMD occupancy and reservations remain unknown because this request did not establish either job's identity [C03][C05][C08][N01].

| Resource | Observed | CL886 gate | Disposition |
| --- | --- | --- | --- |
| Available RAM | 86,152,872 KiB, or 82.162 GiB | At least 24 GiB | Pass [C05][C08] |
| Active swap | 0 devices | Zero | Pass [C05][C08] |
| Task-filesystem free space | 63,064,567,808 bytes before staging | At least 70,000,000,000 bytes after staging | Hold. Already 6,935,432,192 bytes below the floor [C05][C08] |

## Disposition

Stopped before remote write, deployment or staging. None of the three seed phases, joint, the D checker or the dev34 comparator started. No A exit states, acceptance results or core end VmRSS were produced. The local audit covers the named reads, request creation and digest, one logged connection, and this report. There was no remote cleanup, process signal, access to protected locations or transfer of evaluation data [C03][C04][C05][C07][C08][N01].

```claims
C01 | sha | cl887_keyan2_supplement_provider_boundary/SUPPLEMENT_CL887_PROVIDER_BOUNDARY.md | 600b48a93bf8427b413a9c10ac8834cc5c3439ba09193b9a123abe95d95649ba
C02 | sha | cl887_keyan2_supplement_provider_boundary/CLAIMS_SUPPLEMENT_CL887_PROVIDER_BOUNDARY.txt | 71e299433fa8cc026f9b0f64ab26b5b0f88f7d5bf0958667c236c9fd6d0d4e8b
C03 | sha | cl436_womd_reader_implementation/s12/records/cl887_a_241_initial_snapshot.sh | 2398513c51b10249858985228e94d00b0be6aa211f264a89c85da8e4907455da
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5578_10.4.42.241/meta.json | 634909802c613c04c665914cd3cfe5a8f64cab98acfb2e41098b6e0397f9885a
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5578_10.4.42.241/stdout.txt | 4822e042160977ac9d99819724d1a587f200de3c1fd418324981dbd247c5a307
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5578_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5578_10.4.42.241/request.txt | fe6d8f7c6e8633661ebad0f9c68ab998a03a477f79a3031567d2d11772daeffb
C08 | line | cl886_keyan2_release_a_on_241/RELEASE_CL886_A_ON_241_b.md | 20 | contains "If the rule fails, stop and report the numbers."
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | Scope of the observation and actions performed in this turn.
```
