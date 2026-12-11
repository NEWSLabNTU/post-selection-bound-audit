# CL1001 plan part B, addendum 01

Supplements `ACCEPTANCE_PLAN_CL1001_PART_B_r1.md` 8d749d91… (recorded 12:55:14); that file is unchanged. Written before the first run of anything named here.

1. Own-tool defect in `exec/relay_seed.py` bf111d07…: its certificate part did not copy `compare/DIFFERENCES.jsonl`, which `packing_gate.access_gate` hashes beside RECEIPT.json (bundle packing_gate.py line 15). Fixed in `exec/relay_seed_r2.py` 72626486263b35be06c8be7f1d9339a58e7df44e6511785e1214905cd2339f16, diff `records/RELAY_SEED_r1_to_r2.diff`. The new file is bound to DELIVERY `differences` (07 90860d2e…, 08 9aba6833…). The certificate and receipts parts run with r2. The 07 formal part was already started with r1 at 12:58, and r2 does not change it.
2. Helper scripts added, both writing new files only:
   - `exec/make_expect.py` ec98f6a2ee5bb6d945112ca2d7e5981303e76f1747e8710074356ee84b864e54 writes `records/EXPECT_sNN_<rev>.json` for `check_seed_241.py`. Its origins are listed in the script header.
   - `exec/send_script_241.py` ec8f857b9885879f982861499baa08e6ee5693d49d66148df1a2ad4420468efa sends the 2.25 MB bundle deploy script through a direct ssh pipe, so the body is not copied into the ssh_log request log (supplement 09 item 1). It records size, SHA-256, rc and stdout. It was used once, for the 07 deploy (`records/SEND_deploy_s07_01.json`). Strictly, that use came before this addendum.
3. 241 read-only probe at 12:55 (#6237): `/tmp3` does not exist on 241; `/usr/bin/bwrap` and `/usr/bin/unshare` are present. This bears on the held P4-score row.
