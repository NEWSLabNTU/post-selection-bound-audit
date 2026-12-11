# CL436 A · fabricated comparator path correction r3

Tier 0 - if this repair is wrong the fabricated comparison stops on input preparation, recovered by reviewing the corrected support tool before any host authorization.
Action: none

Local review addendum to the r2 executable packet, under the CL635 v4 check discipline and v5 document tooling. The original r2 packet and receipt remain the record for that revision. This addendum replaces its comparator source and transfer identities [C01][C02][C11][C12][C13].

## Cause and correction

The original wrapper routed the synthetic adapter but passed the archived generator's two pseudo-reference receipt destinations to the ordinary path guard. The archived generator calls gate_pseudo, jput and then the intercepted writer. The old receipt name matches the guard's protected-name pattern before a write can begin [C03][C05][C06].

The replacement maps three exact relative source paths under the fabricated comparator root. It selects the destination before the writer or any filesystem check receives the filename. All replacement and ordinary destinations pass the same existing path guard [C04][C05].

```text
truth/STANDIN_TRUTH.npz                    -> adapter/ADAPTER.npz
noise/w1/gates/GATE_PSEUDOTRUTH.json       -> noise/w1/gates/GATE_PSEUDO_REFERENCE.json
noise/w2/gates/GATE_PSEUDOTRUTH.json       -> noise/w2/gates/GATE_PSEUDO_REFERENCE.json
```

The archived generator still calculates the original content digests and returns its configured refs. The wrapper checks the expected original ref for the adapter and each seed, authenticates the saved destination bytes against that digest and substitutes the destination in the returned pair [C04][C06]. Seeds 20261006 and 20261007 share wave 1. Seed 20261008 uses wave 2 [C04][C06][C11].

Both readers' byte-identical receipt consumers read and hash the configured ref and then validate the receipt payload and its relationships to the pin, guard and seed seal. The fabricated gate payload, gate identifiers and digest links are preserved. Both variant configs are built from the corrected common config before their per-archive code bindings are added [C04][C06][C07][C08].

## Source-only review

The local verifier parsed the six generator functions used by this invocation and recorded 47 write call sites, including the nested writer helpers. The path review followed each derived name to its naming expression. The other families are cache meta and NPZ, stage-0 and exclusions, fold and S0/history CSVs, original ledger components and DONE markers, CL429 table files, population/config and CL250 receipt files, stage markers, the two waves' other gate, code and identity files, numeric noise shards, partition headers/indexes/logs, and seed manifests and seal markers. These families add zero collisions with the protected-name pattern [C05][C06][C10][C11].

| Property | Pass witness | Rejection case |
| --- | --- | --- |
| Writer path guard | The three mapped names satisfy root confinement and the unchanged protected-name predicate [C04][C05][C11]. | The original protected-looking reference, without its exact relocation, matches the denial predicate [C05][C11]. |
| Per-seed receipt identity | Each returned ref uses its assigned wave and authenticates the same receipt bytes [C04][C06][C07][C08]. | A wrong-wave original ref or a changed digest fails at the corresponding rebind check [C04]. |
| Tool scope | The comparison AST outside make_fixture is unchanged. Of 20 transfer rows, the comparator row is the sole change [C03][C04][C10][C11]. | A change to any historical tool byte or comparison code outside make_fixture would fail the local source and manifest checks [C10]. |

The local record covers source AST and SHA-256 verification. Its fixture invocation, candidate rebuild and host-operation counts are zero. Runtime acceptance remains part of the separate A decision [C01][C11][C14].

## Support identities for later review

| Artifact | SHA-256 |
| --- | --- |
| Comparator source dev34_comparator_r3.py, at the existing host target tools/exec/dev34_comparator.py | 0c70cea13a2d16c60c6b80b8a89ea8416c1e042ade4f39f325fa8302b79cf9f8 [C04] |
| Hash manifest TOOLS_SHA256SUMS_r3.txt, at the existing host target bindings/TOOLS_SHA256SUMS.txt | da9a72251ffabdbdf80e587586b577846533ae1230ab21d29adf9f7dbe843989 [C12] |
| Transfer map TRANSFER_MAP_r3.json | eaa58556993d1f0c61ff4bf0bb602075d93743262980dcc477bbcc03776ac8d5 [C13] |
| Source-only receipt LOCAL_STATIC_RECEIPT_r3.json | 3dbca20aaebd61aacc53f597305c03b0ce238e077acdf52bea36679238bffdb9 [C11] |

The fixed launcher and comparator command remain byte- and path-bound as in r2. For a later authorization, use the r3 tool-manifest digest wherever the approved source, release or launch envelope supplies tools_manifest. The accepted dev35 archive rehash matched its original pin [C01][C09][C11][C12][C14].

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/A_EXECUTABLE_RELEASE_DEV35_r2.md | 4fec7a3c93f30726cf2f08ee8da0846e0990913922804f02148b599f794d6752
C02 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/CLAIMS_A_EXECUTABLE_RELEASE_DEV35_r2.txt | 103a793b41a5ed14e5e1cc51159501544dd6387e9dda21ec6c66928f3b5f1414
C03 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/dev34_comparator.py | 99998f77dd0a0b9dc07542222ced11b435da1179b7c9467e379656230d21a5db
C04 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/dev34_comparator_r3.py | 0c70cea13a2d16c60c6b80b8a89ea8416c1e042ade4f39f325fa8302b79cf9f8
C05 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/a_exec_common.py | 6d4a420560deb35f3f54b916a2121baae05a5a38dc711e198339f21c44b4c8f0
C06 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/standin/cohort.py | fef01a58588849851d8252301b856a3be840a7bad0ff39cf42539ca88f7a110b
C07 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/receipts.py | 458b06fa1ab63321b2df452a2af9a51f667c79f14226aa6df0fae993b9fa36d0
C08 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/receipts.py | 458b06fa1ab63321b2df452a2af9a51f667c79f14226aa6df0fae993b9fa36d0
C09 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/launch_a.py | 2c064903801a177cc7a03b2e6d36dd8887465cd057df53ef1ec33c32d786e736
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/verify_comparator_path_r3.py | ca0900c379d77d18dea036f62ac9b0c28d7d4b9d4891a269167241b2e9962448
C11 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/LOCAL_STATIC_RECEIPT_r3.json | 3dbca20aaebd61aacc53f597305c03b0ce238e077acdf52bea36679238bffdb9
C12 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/TOOLS_SHA256SUMS_r3.txt | da9a72251ffabdbdf80e587586b577846533ae1230ab21d29adf9f7dbe843989
C13 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/TRANSFER_MAP_r3.json | eaa58556993d1f0c61ff4bf0bb602075d93743262980dcc477bbcc03776ac8d5
C14 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b
```
