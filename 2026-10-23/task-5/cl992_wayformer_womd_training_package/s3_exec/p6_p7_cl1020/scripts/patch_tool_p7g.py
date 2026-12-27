"""code/make_p7f_release.py -> code/handover/make_p7g_release.py: the paths come from SITE, so the same file runs on 241 and in the rehearsal."""
from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'code/make_p7f_release.py').read_text(encoding='utf-8')
head = '''"""The release of the later P7 segments of one seed: waiter config, release file with sidecar, and the script that places and arms them.
make_p7g_release.py OUT_DIR SS P6_MANIFEST REF_SEAL GATES_SEAL MIN_FREE_MIB FIT_EXIT [SITE_JSON]
Basis: make_p7f_release.py (seed part, unchanged but for the paths, which SITE holds; SITE_JSON replaces values in the rehearsal)."""
import hashlib
import json
import sys
from pathlib import Path

SITE = dict(p6='/mnt/evo/thsxw/womd_eval/wf_p6_cl1020', p7='/mnt/evo/thsxw/womd_eval/wf_p7_cl1020', code='/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/code_p7g',
            python='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', nvidia_smi='nvidia-smi', device='cuda:0', windows=5858,
            index='64cd34cf4b8292fd044593a51c6f8151b08bd523408a5d69b50d73f034672a72', poll_seconds=60, session='wfp7_s%s_later')
if len(sys.argv) == 9:
    change = json.loads(Path(sys.argv[8]).read_bytes())
    assert set(change) <= set(SITE)
    SITE.update(change)
BASE = Path(SITE['code'])
P6, P7, PY, INDEX, CODE = (SITE[k] for k in ('p6', 'p7', 'python', 'index', 'code'))
GPU1 = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
GATES = P7 + '/sets/input_gates'
'''
start = t.index('FLOOR = 20 * 10 ** 9')
mid = t[start:t.index('def code(out):')] + t[t.index('def seed(out'):t.index("if __name__ == '__main__':")]
for a, b, n in (("device='cuda:0', windows=5858", "device=SITE['device'], windows=SITE['windows']", 1), ('poll_seconds=60', "poll_seconds=SITE['poll_seconds']", 1),
                ("nvidia_smi='nvidia-smi'", "nvidia_smi=SITE['nvidia_smi']", 1), ('wfp7_s{ss}_later', '{session}', 3),
                ("    work = '%s/waiter_s%s_later' % (P7, ss)\n", "    work, session = '%s/waiter_s%s_later' % (P7, ss), SITE['session'] % ss\n", 1)):
    assert mid.count(a) == n, (a, mid.count(a))
    mid = mid.replace(a, b)
tail = '''if __name__ == '__main__':
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    seed(target, *sys.argv[2:8])
'''
(D / 'code/handover/make_p7g_release.py').write_bytes((head + mid + tail).encode())
