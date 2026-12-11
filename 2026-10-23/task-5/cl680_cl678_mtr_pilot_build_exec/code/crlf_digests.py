#!/usr/bin/env python3
"""CL680 (ruling CL679 item 5): the CRLF finding as a script.
For every UniTraj source file whose SHA the two step-1 probes printed (243 #3044, 142 #0039; lines 'SRC <sha>  <path>'),
take the same relative path in the local upstream checkout (cl649 repos/UniTraj, dea7c744), and print its raw digest,
CR byte count and LF-normalised digest (CRLF -> LF), then whether raw / LF equals each server.
Upstream base_dataset.py is expected to differ from the deployed copy also after LF (load_data_workers patch, see
records/diff_base_dataset.txt); it is labelled, not hidden.  Exit 0 always; the table is the result.
usage: python crlf_digests.py
"""
import hashlib
import re
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
RECEIPTS = {'243': T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/3044_10.4.42.243/stdout.txt',
            '142': T5 / 'cl447_wayformer_train_h5_build/remote/ssh142_log/0039_10.2.15.142/stdout.txt'}
UPSTREAM = T5 / 'cl649_three_model_tech_survey/repos/UniTraj'
ANCHOR = 'UniTraj_dea7c744_worker_patch/'
sha = lambda b: hashlib.sha256(b).hexdigest()

server = {}
for host, p in RECEIPTS.items():
    raw = p.read_bytes()
    print('RECEIPT', host, sha(raw), p.relative_to(T5).as_posix())
    for s, path in re.findall(r'^SRC ([0-9a-f]{64})  (\S+)$', raw.decode('utf-8'), re.M):
        server.setdefault(path.split(ANCHOR, 1)[1], {})[host] = s

print('rel_path | local_raw_sha | CR_bytes | local_LF_sha | 243 | 142 | raw==243 | LF==243 | LF==142')
for rel in sorted(server):
    f = UPSTREAM / rel
    if not f.exists():
        print(rel, '| LOCAL_MISSING |', server[rel].get('243', '-'), '|', server[rel].get('142', '-'))
        continue
    b = f.read_bytes()
    lf = b.replace(b'\r\n', b'\n')
    s243, s142 = server[rel].get('243', '-'), server[rel].get('142', '-')
    print(' | '.join([rel, sha(b), str(b.count(b'\r')), sha(lf), s243, s142,
                      str(sha(b) == s243), str(sha(lf) == s243), str(sha(lf) == s142)]))
