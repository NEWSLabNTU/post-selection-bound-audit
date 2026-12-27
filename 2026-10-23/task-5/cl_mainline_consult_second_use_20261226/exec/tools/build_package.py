"""QUESTION.md = question + six originals, one label line each; only address/path/account fields become placeholders. Sends nothing."""
import hashlib, json, re
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; T5 = EX.parents[1]
N = 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/'
SRC = [('Q', 'cl_mainline_consult_second_use_20261226/QUESTION_SECOND_USE_DESIGN.md', 'f41218ed5c80f89d92e489e8fadaefaae97116dde970decf398c6fb4c02f85df'),
 ('A', 'cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r2.md', 'ca9e459fd23927192c359b66126fef4552fbf54d5d850f74d9c26dbcc27cd76f'),
 ('B', 'cl_mainline_board6_20261225/MAINLINE_BOARD_6_20261226_r3.md', 'c9f0eee47e8bf690ffdd18d9925ff48e02e47cc2dd2ea9594be39d3cf59fffed'),
 ('C', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
 ('D', 'cl_mainline_consult_baseline_20261226/materials/cl298_core.py', '9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468'),
 ('E', 'cl_mainline_consult_baseline_20261226/materials/cl259_core.py', 'cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae'),
 ('F', 'cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt', 'c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc')]
RULES = [(re.compile(rb'(?<![\w.])/(?:home|mnt|tmp\d*)/[A-Za-z0-9_./-]*[A-Za-z0-9_-]'), b'<path>'),
         (re.compile(rb'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.]*\d)'), b'<host>'), (re.compile(rb'newslab-server-\d+'), b'<host>'), (re.compile(rb'thsxw'), b'<user>')]
def label(t): return b'' if t == 'Q' else b'===== Material %s =====\n' % t.encode()
if __name__ == '__main__':
    out, log, rawpack = b'', [], b''
    for t, rel, want in SRC:
        raw = (T5/rel).read_bytes(); assert hashlib.sha256(raw).hexdigest() == want, rel
        rawpack += label(t) + raw; lines = raw.split(b'\n')
        for i, ln in enumerate(lines):
            for rx, rep in RULES:
                ln = rx.sub(lambda m: (log.append(dict(material=t, line=i + 1, placeholder=rep.decode(), length_before=len(m.group()), length_after=len(rep))), rep)[1], ln)
            lines[i] = ln
        out += label(t) + b'\n'.join(lines)
    with (EX/'neg/PACKET_BEFORE_PLACEHOLDERS.md').open('xb') as f: f.write(rawpack)  # local only, never sent
    with (EX/'QUESTION.md').open('xb') as f: f.write(out)
    rec = dict(sources=[dict(label=t, file='T5/' + r, sha256=s) for t, r, s in SRC], replacements=log, package_sha256=hashlib.sha256(out).hexdigest(), package_bytes=len(out))
    with (EX/'records/BUILD_RECORD.json').open('xb') as f: f.write(json.dumps(rec, ensure_ascii=False, indent=1).encode())
    print(json.dumps(rec, ensure_ascii=False, indent=1))
