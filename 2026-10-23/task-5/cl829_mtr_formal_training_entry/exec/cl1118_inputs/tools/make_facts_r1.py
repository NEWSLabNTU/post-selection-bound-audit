"""Writes one read-only shell script per host from facts_body_r1.py and the folders of CL1118 items M-1 to M-5."""
import json
from pathlib import Path
d = Path(__file__).resolve().parent; body = (d / "facts_body_r1.py").read_text(encoding="utf-8"); assert "\nFACTS_PY\n" not in body
F4 = ["LEDGER.jsonl", "HEADER.json", "READBACK.json", "RUN_IDENTITY.json"]; NAS = "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205"
P6 = "/home/thsxw/mtr_formal_241/throughput06_20261206"; P7 = "/var/tmp/thsxw_mtr_womd07_139_20261210"; P8 = "/var/tmp/thsxw_mtr_womd08_139_20261212"; B8 = "/var/tmp/thsxw_mtr_womd08_133_20261212"
formal = lambda tag, p: {"tag": tag, "path": p, "files": F4, "header_of": ["first"], "copy": ["HEADER.json", "RUN_IDENTITY.json"]}
host = {
 "241": {"budget_s": 100, "folders": [formal("s06_formal", P6 + "/production_s06_gpu0_20261209/formal"), {"tag": "s06_certificate", "path": P6 + "/production_s06_joined_20261212/certificate", "files": F4 + ["MERGE.json"], "header_of": ["first"], "copy": ["MERGE.json"]}],
         "inputs": [{"tag": "s06_inputs", "path": P6 + "/inputs_full_s06_20261209"}], "list": [P6 + "/production_s06_gpu0_20261209", P6 + "/production_s06_joined_20261212"]},
 "139": {"budget_s": 70, "folders": [formal("s07_formal", P7 + "/production/formal"), formal("s08_formal", P8 + "/production/formal"), {"tag": "s07_certificate", "path": P7 + "/production/certificate", "files": F4, "header_of": ["first"]},
         {"tag": "s08_certificate_A", "path": P8 + "/production/certificate_A", "files": ["HEADER.json", "RUN_IDENTITY.json"], "header_of": ["first"], "copy": ["HEADER.json", "RUN_IDENTITY.json"]}],
         "inputs": [{"tag": "s0708_inputs_139", "path": P7 + "/full_inputs"}], "list": [P7 + "/production", P8 + "/production", P8], "sha": [P8 + "/production_s08.py", P8 + "/s08_parts.py", P7 + "/FULL_INPUTS_VERIFIED.json"]},
 "133": {"budget_s": 70, "folders": [{"tag": "s08_certificate_B", "path": B8 + "/production/certificate_B", "files": ["HEADER.json", "RUN_IDENTITY.json", "SHA256SUMS.txt", "PART_PROGRESS.jsonl"], "header_of": ["first"], "copy": ["HEADER.json", "RUN_IDENTITY.json"]},
         {"tag": "s08_part_B_nas", "path": NAS + "/s08_certificate_coord_20261212/part_B", "files": ["HEADER.json", "RUN_IDENTITY.json", "SHA256SUMS.txt", "PART_PROGRESS.jsonl"]},
         {"tag": "s08_coord", "path": NAS + "/s08_certificate_coord_20261212", "files": ["B_COPY_VERIFIED.json", "B_EVENTS.jsonl"], "w": False, "text": ["B_COPY_VERIFIED.json"]}]
         + [{"tag": "noise_" + k, "path": NAS + "/s07_noise_reg_20261212/reg_0p1m/seg_3000_3750/" + k, "files": ["LEDGER.jsonl", "HEADER.json"], "header_of": ["first"]} for k in ("n1", "n1b", "n2")],
         "list": [NAS + "/s07_noise_reg_20261212/reg_0p1m/seg_3000_3750", B8], "sha": [B8 + "/production_s08.py", B8 + "/s08_parts.py"]}}
for h, c in host.items():
    s = "#!/usr/bin/env bash\n# CL1118 M-1 to M-5 on %s: read-only, nice 19, writes no file. Made by make_facts_r1.py from facts_body_r1.py.\nnice -n 19 python3 -B - '%s' <<'FACTS_PY'\n%s\nFACTS_PY\necho FACTS_RC $?\n" % (h, json.dumps(c), body.rstrip("\n"))
    with open(d / ("facts_%s_r1.sh" % h), "x", encoding="utf-8", newline="\n") as f: f.write(s)
