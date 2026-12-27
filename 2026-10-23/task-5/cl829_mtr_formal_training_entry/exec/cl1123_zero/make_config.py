"""Writes the tables and configurations of the three packages: every path, threshold and digest the programs use.
usage: python -I -B make_config.py OUT_DIR     -> TABLE_133_139.txt, TABLE_241.txt, CONFIG_133.json, CONFIG_139.json, CONFIG_241.json
Seed 06 is computed on 241 GPU1 (CL1138), seeds 07 and 08 on 133 and 139, which share one table. No row is in both tables."""
import hashlib
import json
import sys
from pathlib import Path

S, D, OUT = ("07", "08"), "20261214", Path(sys.argv[1])
zero = lambda s: ["zero %s %d %d" % (s, lo, min(lo + 750, 5858)) for lo in range(0, 5858, 750)]
TABLE = {"133_139": ["order 07", "order 08"] + zero("07") + zero("08"), "241": ["order 06"] + zero("06")}
both = TABLE["133_139"] + TABLE["241"]
assert len(set(both)) == len(both) == 27 and {r.split()[1] for r in TABLE["241"]} == {"06"} and "06" not in {r.split()[1] for r in TABLE["133_139"]}
sha = {}
for k, rows in TABLE.items():
    raw = "".join(r + "\n" for r in rows).encode()
    (OUT / ("TABLE_%s.txt" % k)).write_bytes(raw)
    sha[k] = hashlib.sha256(raw).hexdigest()
N, W, R = "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205", "/mnt/wd/thsxw", "/home/thsxw/mtr_formal_241/cl1138_gpu1"
T06 = "/home/thsxw/mtr_formal_241/throughput06_20261206"
PKG = {"139": "%s/thsxw_mtr_womd06_139_zero_%s/pkg" % (W, D), "133": "%s/s06_noise_zero_%s/pkg" % (N, D)}
SSH = ["ssh", "-n", "-i", "/home/thsxw/.ssh/id_pull139", "-o", "IdentitiesOnly=yes", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", "-o", "StrictHostKeyChecking=yes", "-o", "ServerAliveInterval=15",
       "-o", "ServerAliveCountMax=8", "-o", "UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139", "thsxw@10.4.42.139"]
on139 = {k: {s: "%s/thsxw_mtr_womd%s_139_%s_%s" % (W, s, k, D) for s in S} for k in ("zero", "order", "ordercert")}
nas = {k: {s: "%s/s%s_%s_%s" % (N, s, n, D) for s in S} for k, n in (("zero", "noise_zero"), ("order", "order"), ("ordercert", "ordercert"))}
ref = {s: nas["ordercert"][s] + "/ref_cert" for s in S}
common = {"user": "thsxw", "dense_pattern": None, "need_order": 8_000_000_000, "need_zero": 16_000_000_000}
run = {h: {s: "%s/thsxw_mtr_womd%s_%s_curves_20261212" % (b, s, h) for s in ("06",) + S} for h, b in (("139", W), ("133", "/var/tmp"))}
claim = lambda folder: ["/usr/bin/python3", "-I", "-B", folder + "/claim_row.py"]
CFG = {
    "139": dict(common, home=PKG["139"], table_sha=sha["133_139"], share_log=W + "/thsxw_mtr_womd_share_pkg_20261212/queue.log", out_root=W, floor_bytes=200_000_000_000, gpu_uuid="GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6",
                claim_cmd=claim(PKG["139"]), runtime=run["139"], ref_cert=ref, **on139),
    "133": dict(common, home=PKG["133"], table_sha=sha["133_139"], share_log="/var/tmp/thsxw_mtr_womd_share_pkg_20261212/queue.log", out_root=N, floor_bytes=500_000_000_000, gpu_uuid="GPU-d009f623-6933-aef3-659f-46d609b322b8",
                claim_cmd=SSH + claim(PKG["139"]), runtime=run["133"], ref_cert=ref, ssh139=SSH, queue_log139=PKG["139"] + "/queue.log", zero139=on139["zero"], order139=on139["order"], ordercert139=on139["ordercert"], **nas,
                main_cert={"07": {"root139": "/var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate", "computed_on": [[0, 5858, "139"]]},
                           "08": {"root139": "/var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate", "computed_on": [[0, 3645, "139"], [3645, 5858, "133"]]}}) ,
    "241": dict(common, home=R + "/pkg", work=R + "/run_s06", table_sha=sha["241"], share_log=None, out_root=R, floor_bytes=250_000_000_000, gpu_uuid="GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581", sample_s=300, card_wait_max_s=21600, zero_check=True,
                claim_cmd=claim(R + "/run_s06"), runtime={"06": R + "/rt06"}, ref_cert={"06": R + "/ref_cert"}, order={"06": R + "/out/s06_order"}, ordercert={"06": R + "/out/s06_ordercert"}, zero={"06": R + "/out/s06_zero"},
                main_cert={"06": {"ledger": T06 + "/production_s06_joined_20261212/certificate/LEDGER.jsonl", "header": T06 + "/production_s06_joined_20261212/certificate/HEADER.json", "plain": True,
                                  "ledger_sha256": "3a993c2f059edc773ac51edaaf0da4c3279ac0960d1caca4ee271d1a2521aaa2", "shards": [T06 + "/production_s06_joined_20261212/certificate/w"], "computed_on": [[0, 718, "241"], [718, 5858, "133"]]}})}
CFG["133"]["dense_pattern"] = "[r]un_ledger_133|[p]redict_ledger_133"
for h, c in CFG.items():
    (OUT / ("CONFIG_%s.json" % h)).write_bytes((json.dumps(c, indent=1, sort_keys=True) + "\n").encode())
print("CONFIG_OK tables", json.dumps(sha, sort_keys=True))
