# CL1001 plan part B — addendum 04 (written 2026-12-07 18:38, before any 08 chain step and before make_p5_doc.py first run)

Supplements part B (8d749d91) and addenda 01–03; changes no row, case or pass condition.

## 1 Seed 08 runs on its real receipts
- Read-only check on 142 (ssh142.py #2313, 18:36): /tmp3/thsxw_wf/cl807/s08_gates_r1/records holds production_B10.json (13:52) and production_RANK.json (14:08).
- Relayed with relay_seed_r2.py (72626486) `20261008 receipts`: RELAY_s08_receipts_MANIFEST.txt 09367455… (RANK c874881ff3648ff5300e4fae5031c783fb39a043393fc7bffcd2d200d6f8add3, B10 d39cca3dfe906f3e9476cf4cfbdb5a5ba4015b09465ac9431eda9845229b2843), verified at the receiver by the relay.
- Dispatch section 2: constructed receipts only "until a seed's real receipts exist". So 08 P4 uses the real receipts directly: P4_CONFIG_s08_r2.json b62173e3… = r1 (f4ffd621) with `construct_receipts` true → false, nothing else (diff recorded in chat output). r1 is kept, never uploaded as the run config. No separate "rerun with real receipts" is needed for 08; its single P4 run is that run.
- EXPECT_s08_r1.json 2fd011fc26a43a2efb1b2d556829f5a2a7e333783d1beb4b2edffc849f1b7d35 (make_expect.py ec98f6a2, `20261008 0 r1`; manifests formal 5833 / certificate 5836 / receipts 2).

## 2 08 drivers (gen_chain_241.py edddc67e, gen_score_241.py 27906d9f; unchanged generators)
- chain_s08_c1.sh d2d9cb2979463daad4a5c1529fa50fdf02faa0b6a21f7d8da24e955c10a11a1c; launch_s08_c1_241.sh bddc76f2ad401050565f2ce87d6a9ed30ef2c0af474fe3f28f154f2a9e3c82ad
- score_run_s08_s1.sh 1d7ea50473fb0f56e5a97cde9ff61fb09e9fba6cc0e02b025c265c076920c7bc; launch_score_s08_s1_241.sh 685cc35c357e05bbfcbcacdc4ae47e51cb300207f94fc9e47d8f49f74f845aff
- Diff against 07's drivers: only EXPECT/CONFIG/DISP_EXPECT names and digests, the 08 continuation path (continuation_20261206_02, equal to 08 DELIVERY terminal decision) and decision digest 955b0788….
- Order: the 08 chain launches only after 07 SCORE_DONE (one CL1001 process at a time on 241; the launcher also refuses if p4_fixture / check_seed_241 runs). 08 scoring after 08 CHAIN_DONE.
- Upload: EXPECT_s08_r1.json (1.93 MB), P4_CONFIG_s08_r2.json, chain_s08_c1.sh, score_run_s08_s1.sh plus the s08_a set (accepted if present with the same digest) by gen_upload_pipe_241.py (ec63f195) + send_script_241.py (ec8f857b), as 07.

## 3 P5 tooling
- make_p5_requests.py 354e3b64 (run for 07 at 16:1x; outputs in p5_s07, digests in records/MAKE_P5_REQUESTS_s07_OUTPUT.txt).
- make_p5_doc.py ac6d1d06966415116c27c7d62efca8a05de52c5d9c54c5c682af4919511e6841 — not yet run. Before its first run I replaced a fixed 07 continuation path by the DELIVERY terminal decision directory (08 uses continuation_20261206_02). Inputs: the seed's full chain read and full scoring read (ssh_log numbers).

## 4 Disclosure
- Status-interval slip 02: read #6276 at 16:21:19, 7 min 40 s after #6274 (records/STATUS_INTERVAL_SLIP_02.txt 9da928cf…). Reads since: 16:36:48, 17:20:24, 18:20:31 (≥ 15 min apart).
