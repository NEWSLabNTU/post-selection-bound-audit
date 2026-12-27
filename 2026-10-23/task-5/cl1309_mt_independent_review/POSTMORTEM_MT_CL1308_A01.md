# MT-CL1308-a01 | Independent assessment of the CPU hold
Tier 3 - Treat registration as consumed. Preserve the failed attempt and keep dependent work on hold [C01][C02][C30].
Action: none

**HOLD. The real worker launch and input access counts remain unknown** [C19][C22][C24][N01]. Local review under owner lines 1–5 and request lines 10–22, with the existing approval receipt and the CL635 research-core and research-analysis process [C01][C02][C03][C10][C11]. Static source and existing administrative records only. No server, real input, private output, execution, deployment, issue or retry [N01].

## What changed in the original assessment

The earlier CPU source review missed the completed CL829 relocation [C06][C07][C34][C35][C36]. I withdraw the presumption of normal path reachability under that documented layout [N01]. The reviewed package is unchanged [C08][C24][C32][C33]. The outer issue and collection scripts are separate from the thirteen members [C08][C25][C26][C27].

The December 3 Taipei readback lines 40–50 bind the migration ledger and record the old directory link. The ledger lines 8–11, summary lines 28–38 and readback procedure lines 27–35 agree [C34][C35][C36][C37]. The whole /mnt/evo/thsxw/womd_train path pointed to /home/thsxw/cl829_evo_relocated_20261202/womd_train. This covers converted_v2 independently of the nested cache_v2 link [C34][C35][C37][C38].

I matched all 100 identity paths against the sorted 407-entry map. The 307 home paths precede the first identity at position 308, numbered from one, for training-00008 [C09][C32][C38]. If the recorded link was still present, launch_cpu line 131 must fail by that position. An existing target resolves to a different path and a missing target fails strict resolution [C24][C34][C35]. The loop constructs arguments and inspects metadata before the real invocation at line 137 [C24]. Under that condition no real worker or training file content read through this entry is possible [C24][C32][N01]. The historical readback cannot establish the link state at the incident or identify the exact failing operation [C19][C22][C34][N01].

## What the markers establish

- The observed interval from START to linked HOLD is 494470 microseconds. The origin directory exists, EXIT and CLOSED were absent, and PARENT had zero bytes [C19][C22][C27][C30]. The interval measures two recorded timestamps. It carries no process or file-read count [C24][C27][N01].
- The launcher passed the no-input probe and release checks before registering. That probe ends before real input work [C24][C32]. Under the recorded exclusive root and preserved markers, the failure window runs from directory creation through the point before a visible EXIT file. It includes directory sync, the input metadata loop, an exception in the invocation or wait, and a failure before EXIT creation even after a return [C24][C32][N01].
- A normally returned nonzero worker or isolation-wrapper status alone cannot explain missing EXIT. Line 138 records the status before line 139 checks it. Later package revalidation and final output verification also follow EXIT [C24]. The catch records a start reference and time, with no exception class or failing step [C24]. An ordinary caught failure maps to 72 in source. Neither that status nor a real worker status was recovered [C22][C24][C25][N01].
- If the real worker ran, its first training content would be membership, followed by configurations and orders. The raw identity stage follows them and the H5 stage is later [C32][C33]. There is no surviving progress witness for those boundaries in the supplied evidence [C19][C22][C27][N01]. Do not infer zero reads or any particular input failure [N01].

## Independent outer failure

The observer in issue lines 34–49 waits for the launcher to return, opens PARENT in exclusive binary mode and passes it to a text JSON writer [C25]. The first string write fails deterministically on that stream [C25][N01]. This explains the empty file and subsequent JSON decoding failure in collect lines 18–23 and 36–37 [C19][C20][C22][C25][C26]. It happens after the launcher returns and cannot cause its earlier HOLD [C24][C25][N01]. The successful submission and marker collection statuses describe those administrative calls alone [C30][C31]. No accepted projection, roster, content access count or downstream authorization follows [C02][C30][N01].

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C06 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_CPU.md | cc5b799f39f2c17a84956be96eb0bb125ff37018cabbbc4bd6e97741e1a9a840
C07 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_CPU_2.txt | 6cb9f9480e6c314ab5c0ce6f0d1fcfcae065722a41046f7b78874f0d956247f0
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\PACKAGE.tsv | 42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
C10 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C11 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stdout.txt | f146eb9989576f49076492fa2c11c7685b9f159ddf036a725d4c29758fefbb70
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stderr.txt | c3ffa0e28371fcec20e2dc1adcbc89b24171863d9e5e866b243fc1da4e1fbec0
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9520_10.4.42.241\stdout.txt | b75feb88a04c0867ee63f8c2dae95ed29d3bd1eebefa13e240f5e0f89a079975
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\issue.sh | 8056ffd9c4fe79e9e4820774754e523e7f75e6320c45845f52edcac451cdc671
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\collect.sh | fec5622051764d8f0f4e1a258842dcf7e1cb6e82286af069ed3bf414c07e51c6
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\hold_receipts.sh | 9493cb1c460e6e708d7a2d3dc11372d6d01b8add55760d7b3230c0d68fc0a43d
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REPORT_MT_HOLD.md | 68f86d6ab6f32de4e9b3981f8a7a93f4ff1bddd260cb0632d7a680f80d2869ed
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_REPORT_MT_HOLD.txt | d7e994a63fe887b6263b95373cc5119b52d45bba4e65a909c35edcfc9e930a0b
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\cpu_origin.py | a8ecf14796cbbc1f6893c7085fc8a0c45b6ac1389b941dfcd0d3d84c410760a5
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\completion_readback\COMPLETION_READBACK.json | 1eca843df879848b7a6603bbf123865b1d54896b471bbeb08623eda2ef349d7d
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\completion_readback\reloc_womd_train\reloc_ledger.json | 7608e646c3d702c503b09f6935ebc60c6b16a362c30b51333f23cc732774a31c
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\MIGRATION_COMPLETION_SUMMARY.json | 9048bf53b03a410478f4195ed33c0d938061f1db428bc190f316e10999b96326
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\read_parallel_completion.sh | 6fb3d440ec82e3623b62aa914f85acba793416fa223efc3c2995484ad0997824
C38 | sha | T5\cl1308_keyan10\mtr\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
N01 | nocode | Independent conditional attribution, limits of inference and disposition
```
