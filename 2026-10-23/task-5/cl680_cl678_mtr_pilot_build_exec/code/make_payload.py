#!/usr/bin/env python3
"""CL680: deterministic payload tar + rendered launcher.  Substitutes __B64__, __TARSHA__, __PLAN_SMOKE_SHA__,
__PLAN_A_SHA__ and __WF_FILE_LIST_SHA__ (the last read from the 243 receipt #3044 and prefix-checked against
REPORT_CL447_FINAL20 line 784).  Scans the rendered script with both wrappers' deny regexes and prints the hits.
usage: python make_payload.py TEMPLATE OUT_SCRIPT
"""
import base64
import hashlib
import io
import re
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
T5 = TASK.parent
FILES = ['mtr_build.py', 'run_measured.py', 'p1_keys.py', 'p4_tools.py', 'p5_count.py', 'p6_scenes.py', 'mtr_read_config.json']
PLANS = ['plan_smoke.json', 'plan_a.json']
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|docker|podman)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wf_file_list_sha():
    rec = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/3044_10.4.42.243/stdout.txt').read_text(encoding='utf-8')
    m = re.search(r'^([0-9a-f]{64})  /mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2/file_list\.pkl$', rec, re.M)
    full = m.group(1)
    line = (T5 / 'cl447_wayformer_train_h5_build/REPORT_CL447_FINAL20_20261123_1255.md').read_text(encoding='utf-8').splitlines()[783]
    prefixes = re.findall(r'`([0-9a-f]{16})…`', line)
    assert line.startswith('| 0001 | 2 |') and full[:16] in prefixes, 'file_list SHA prefix not in FINAL20 line 784'
    print('WF_FILE_LIST_SHA', full, 'prefix found in FINAL20 line 784:', full[:16])
    return full


def main(argv):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as tar:
        for name, path in sorted([(f, HERE / f) for f in FILES] + [(p, TASK / 'plans' / p) for p in PLANS]):
            data = path.read_bytes()
            assert b'\r' not in data, 'CR in ' + name
            info = tarfile.TarInfo(name)
            info.size, info.mtime, info.mode, info.uid, info.gid = len(data), 0, 0o644, 0, 0
            tar.addfile(info, io.BytesIO(data))
            print('PAYLOAD', name, sha(data))
    tb = buf.getvalue()
    text = Path(argv[1]).read_text(encoding='utf-8')
    subs = {'__B64__': base64.b64encode(tb).decode(), '__TARSHA__': sha(tb),
            '__PLAN_SMOKE_SHA__': sha((TASK / 'plans/plan_smoke.json').read_bytes()),
            '__PLAN_A_SHA__': sha((TASK / 'plans/plan_a.json').read_bytes()),
            '__WF_FILE_LIST_SHA__': wf_file_list_sha()}
    for k, v in subs.items():
        text = text.replace(k, v)
    left = re.findall(r'__[A-Z_]+__', text)
    assert not left, 'unsubstituted: %s' % left
    Path(argv[2]).write_bytes(text.encode('utf-8'))
    print('TAR_SHA', subs['__TARSHA__'], 'bytes', len(tb))
    print('SCRIPT', argv[2], sha(text.encode('utf-8')))
    print('DENY_HITS', [m.group(0) for m in DENY.finditer(text)], 'RM_HITS', RM.findall(text))


if __name__ == '__main__':
    main(sys.argv)
