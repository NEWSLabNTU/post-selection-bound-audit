set -u
echo "== nvidia-smi"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== clock $(date -Is) host $(hostname)"
uptime
nproc
free -b | head -2
if test -e /home/thsxw/cl812_s07_rehearsal_01; then echo "ROOT /home/thsxw/cl812_s07_rehearsal_01 EXISTS"; else echo "ROOT /home/thsxw/cl812_s07_rehearsal_01 absent"; fi
if test -e /home/thsxw/cl812_s08_rehearsal_01; then echo "ROOT /home/thsxw/cl812_s08_rehearsal_01 EXISTS"; else echo "ROOT /home/thsxw/cl812_s08_rehearsal_01 absent"; fi
if test -e /home/thsxw/cl1001_delta_wf_lock_01; then echo "ROOT /home/thsxw/cl1001_delta_wf_lock_01 EXISTS"; else echo "ROOT /home/thsxw/cl1001_delta_wf_lock_01 absent"; fi
echo "== df /home/thsxw"
df -B1 /home/thsxw
findmnt -T /home/thsxw -o TARGET,SOURCE,FSTYPE
echo "== expected 06 files: 50"
sha256sum -c - <<'LIST' 2>&1 | sed 's/^/CHECK /'
56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/S03_INPUTS.json
b45668f89b03f05247ace38ce629f76d5f9a8e81f8a9a95f6195eba82d814df0  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/access_io.py
2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/cl807_forward.py
426ff289fa7094ebc193e9f20a1f9eea62a775cc5ffcdb801a84338066bd45ec  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/dev_bindings.json
7069c303dd60ce63e160236f1da569454d6620852450280fdbc9388a973cc0ae  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/f3_inputs.py
ef88d57fcf425fbf6fcb7cbd11f7c25c9826e98ae73fae926ea2a9cdf6752286  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/final_relay_check.py
ea1aca206b410100559713371caa9d0a9e57eec7eab70f4a1cda383e139446a6  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/log-format.md
9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/packing_gate.py
d744d638b5e38bfbdc5161fccba23d92e5794ef1a2d61cbaeee401676654981f  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/pair_cache/266960b1b11821393af6bbea06885e251d563557991b571df7c3851e485c10f2.npz
32f59e41c9833adb48ed9a21e098b3215cae2ada6f7aa3ab2461011cdb0fe00a  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/pair_cache/298784bfb6b5a050c0b127107902a38ff2ffe2903c09db4e63932dc2cc01aaac.npz
fa7282dfc658ba10460a849e26c542f0eda3b04b99321f0ccd16a64c752887a1  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/pair_cache/77b17ca113db3d88de17f98db50e47f61a7cc1d744c49d4a200c34bb6313ef16.npz
3346ca5964a84631692acd91d5d16bf44da8f739519d9e763f9d0dbc289efa8e  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/pair_cache/INDEX.json
daec899b52299d53281392970d0947e0ab20c261cab96389689d379d08e79977  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/pair_cache/bc26d00f079bf93417630dbe41c5a796c6bd5bef29a9fc02c18bdf666effa9e3.npz
2749913f8fc944d223f78d101c381d47366c051aec81b4bb2533bad7339eaf38  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/paired/DIFFERENCES.jsonl
84bb6389a3bede9d22b8e3d312f26a0de36238c62fbe2a549b459a13da6d87a6  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/paired/access_check.json
daae2f2e51d8e7f19a7d83fc987a143488296fc19b60fd02b2b14c5e961b2c6c  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/paired/packing_receipt.json
8cd50b48c1cc56504064a7c61a89d91299b08ce9d1f5da9822a48f4fb8501f61  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/preconditions.py
ed0331919dc0915201a8344eaa9bf7d3e566049fb0575e8a05a85d48ae4eef4d  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/registered_scores.py
7d225c7de53cd84e98ffdea6f12fa7f9e81d81e7497baa82cb2ac596383faa28  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/rehearsal_faults.py
e5aa2b4e20a682ca89de9aaacb575baef13bb35c217aff9cb5e1cf09025e7359  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/rehearse.py
1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/run_cl807.py
595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/scoring_entries.py
e0290bdc9430aed5874bcadcb0af5795a4107ef86eb37ad3a89df6fa796032a9  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/verify_pair.py
1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/__init__.py
21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/adapter.py
14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/history.py
8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/ledger.py
6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/packing.py
bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/preflight.py
9f505e3a7f76ecf1261246a59933cc61cc605b7c64f0371951c4a68321f395b8  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/radii.py
a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/scoring.py
3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65  /home/thsxw/cl812_s06_rehearsal_01/candidate_01/wfledger/storage.py
989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126  /home/thsxw/cl131/formal_s20261007/code/cl131/__init__.py
b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3  /home/thsxw/cl131/formal_s20261007/code/cl131/cache_build.py
26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa  /home/thsxw/cl131/formal_s20261007/code/cl131/common.py
45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5  /home/thsxw/cl131/formal_s20261007/code/cl131/ledger.py
24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb  /home/thsxw/cl131/formal_s20261007/code/cl131/model_adapter.py
a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa  /home/thsxw/cl131/formal_s20261007/code/cl131/native_rows.py
3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231  /home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py
ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289  /home/thsxw/cl131/formal_s20261007/code/cl131/semantics.py
bec7fac511609dba68e08cc67ff7325388a13a729559b2128be338aee84ef6ec  /home/thsxw/cl812_s06_rehearsal_01/score_mask_01/registered_scores.py
595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d  /home/thsxw/cl812_s06_rehearsal_01/score_mask_01/scoring_entries.py
9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c  /home/thsxw/cl812_s06_production_01/groups.json
5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9  /home/thsxw/cl812_s06_production_01/A1.primary/A1.json
0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95  /home/thsxw/cl812_s06_rehearsal_01/ledgers/formal/INDEX.json
f695e7267eb4c7720dbfd97dc10a0a4c5b301213e4539f47d09ad240732d2d09  /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/ledger/INDEX.json
03cc9b95659f1ae4efc15584fcc43279adaae6676f444515ed39b9c4d37800cf  /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/compare/RECEIPT.json
7facdba8f6e367609ccda6de696aa5540353e8b02f7ee1933c5f3b14d62068b7  /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/access_check.json
bed878e8b237d03083577d8aa277e9342cb7fd808422adde9b9cc98a4a4b9a67  /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/production_RANK.json
a4f2445a014dd2e0f3e2fb6b3d795eb9a64f1bbfbc11eb04af6cd5534c948886  /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/production_B10.json
LIST
echo "== extra files in candidate_01 not in manifest"
cd /home/thsxw/cl812_s06_rehearsal_01/candidate_01 && find . -type f | LC_ALL=C sort | sed "s/^/CANDFILE /"
cd /home/thsxw/cl812_s06_rehearsal_01/score_mask_01 && find . -type f | LC_ALL=C sort | sed "s/^/MASKFILE /"
echo "== cl149_gate"
cd /home/thsxw/cl131/cl149_gate && find . -maxdepth 2 -type f -name "*.py" | LC_ALL=C sort | xargs -r sha256sum | sed "s/^/GATE /"
echo "== 06 sizes"
du -sb /home/thsxw/cl812_s06_rehearsal_01/ledgers/formal /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/ledger /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run 2>&1 | sed "s/^/SIZE /"
ls /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run | sed "s/^/RUN /"
du -sb /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run/score.primary /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run/score.backup /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run/synthetic.h5 2>&1 | sed "s/^/SIZE /"
echo "== end $(date -Is)"
