"""QUESTION.md = question + eight originals, one label line each; only address/path/account fields become placeholders. Sends nothing."""
import hashlib, json, re
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; T5 = EX.parents[1]
N = 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/'
SRC = [('Q', 'cl_mainline_consult_baseline_20261226/QUESTION_BASELINE_ROLE.md', 'bbcaf44cf30fef5bce49d5c3d7f039b393c960dc1aa68daf607c869de8e30d48'),
 ('A', 'cl_mainline_board6_20261225/MAINLINE_BOARD_6_20261225_r2.md', '8ec2c9c39402e90334ae2792e50fd11d5df0966a4b961f99c4c4e1cef3276c7e'),
 ('B', 'cl_mainline_board_dense_20261222/MAINLINE_BOARD_DENSE_20261222.md', '7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09'),
 ('C', 'cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222_r2.md', 'c7bcdb204a74b05f3069f8b7051742858b7bc8e60ce93e2d4b68d3e3a7b526e2'),
 ('D', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
 ('E', 'cl_mainline_consult_baseline_20261226/materials/cl298_core.py', '9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468'),
 ('F', 'cl_mainline_consult_baseline_20261226/materials/cl259_core.py', 'cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae'),
 ('G', 'cl_mainline_owner_20261225/OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt', 'f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa'),
 ('H', 'cl_mainline_owner_20261225/OWNER_N6_BASELINE_ROLE_2351_20261225.txt', 'f9f85f1f9062d9f0212fb3f93212590b67e34607923145f355de33a4fec681e3')]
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
