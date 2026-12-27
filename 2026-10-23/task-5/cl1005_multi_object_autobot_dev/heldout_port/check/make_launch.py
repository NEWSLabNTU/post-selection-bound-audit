"""Launcher files of the held-out run from the accepted WOMD r4 files by exact replacements; every old text must occur the stated number of times.
usage: make_launch.py WOMD_STAGE OUT_DIR MODE CONFIG CONFIG_SHA RUN_DIR"""
import hashlib
import os
import sys
src, out, mode, cfg, cfg_sha, run_dir = sys.argv[1:]
OLD, NEW = '/home/thsxw/cl131/cl1005_multiobj/womd', '/home/thsxw/cl131/cl1005_multiobj/heldout'
WANT = {'wmo_start_common.sh': '0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d', 'wmo_evidence.py': 'c83294c81a6bdb31a3add2db8631dbba0debd04fec1c389e893b9d9cdc14b0bb', 'call_formal.sh': None}
H = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()  # noqa: E731


def make(name, new, reps):
    s = open(os.path.join(src, name), encoding='utf-8').read()
    assert WANT[name] in (None, H(s)), name
    for o, n, k in reps:
        assert s.count(o) == k, (name, s.count(o), o)
        s = s.replace(o, n)
    p = os.path.join(out, new)
    if os.path.exists(p):
        assert open(p, encoding='utf-8').read() == s, p + ' is there with another content'
    else:
        open(p, 'x', encoding='utf-8', newline='\n').write(s)
    print(H(s), new)
    return H(s)


ev = make('wmo_evidence.py', 'ho_evidence.py', [
    ("LOG_NAME = 'ACCESS_LOG_WOMD_MULTI.jsonl'", "LOG_NAME = 'ACCESS_LOG_HO7B_MULTI.jsonl'", 1), ("'python -B wmo_label.py --mode", "'python -B ho_label.py --mode", 1),
    ('wmo_evidence.py', 'ho_evidence.py', 4)])
co = make('wmo_start_common.sh', 'ho_start_common.sh', [
    ('# Gates, evidence and monitoring of one start of the WOMD multi-object label process', '# Gates, evidence and monitoring of one start of the held-out multi-object label process; from the WOMD r4 file', 1),
    (OLD + '/cl1135/s06/wmo_evidence.py', NEW + '/launch/ho_evidence.py', 1), ('c83294c81a6bdb31a3add2db8631dbba0debd04fec1c389e893b9d9cdc14b0bb', ev, 1),
    ('ACCESS_LOG_WOMD_MULTI.jsonl', 'ACCESS_LOG_HO7B_MULTI.jsonl', 1), ('SESSION=wmo_$(basename', 'SESSION=ho_$(basename', 1), ('python -B wmo_label.py --mode', 'python -B ho_label.py --mode', 1),
    ('cl1005_multiobj/womd/[A-Za-z0-9_./-]+$', 'cl1005_multiobj/heldout/[A-Za-z0-9_./-]+$', 1)])
lit = lambda m, c, s, r: 'MODE=%s\nCONFIG=%s\nCONFIG_SHA=%s\nRUN_DIR=%s\n' % (m, c, s, r)  # noqa: E731
make('call_formal.sh', 'call_%s.sh' % os.path.basename(run_dir), [
    ('# One start of the WOMD multi-object label process', '# One start of the held-out multi-object label process', 1),
    (lit('real', OLD + '/cfg_v4/config_real.json', '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77', OLD + '/formal'), lit(mode, cfg, cfg_sha, run_dir), 1),
    ('# call_formal.sh and call_rehearsal.sh differ', '# the formal and the rehearsal callers differ', 1),
    (OLD + '/cl1135/s06/wmo_start_common.sh', NEW + '/launch/ho_start_common.sh', 1), ('0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d', co, 1),
    ('. ' + OLD + '/v4/env.sh', '. ' + NEW + '/v2/env.sh', 1), ('cd ' + OLD + '/v4 ', 'cd ' + NEW + '/v2 ', 1), ('python -B wmo_label.py --mode', 'python -B ho_label.py --mode', 1)])
