"""QUESTION.md = question + seven originals, one label line each; only address/path/account fields become placeholders. Sends nothing."""
import hashlib, json, re
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; T5 = EX.parents[1]
N = 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/'
SRC = [('Q', 'cl_mainline_consult_strengthen_20261225/QUESTION_STRENGTHEN.md', '903b550c37b9957d698f12cb405347c7714d70731c27556f9ea3fb372ab484bd'),
 ('A', 'cl_mainline_board6_20261225/MAINLINE_BOARD_6_20261225.md', 'dd4a9dc24464aaf3769fdc2d56808ad591cb197eae94904f66daaa412fd00982'),
 ('B', 'cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222_r2.md', 'c7bcdb204a74b05f3069f8b7051742858b7bc8e60ce93e2d4b68d3e3a7b526e2'),
 ('C', 'cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md', '8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463'),
 ('D', 'cl1329_keyan11/ruler_1225/deliv/MAINLINE_RULER_SHEET_20261225_r3.md', 'a494ab8112ef2bd7df71f3528368a0cc2938c568940d30f136936e9ed0256b1c'),
 ('E', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
 ('F', 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', '739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87'),
 ('G', 'cl_mainline_calibrated_menu_20261222/MENU_COSINE_20261222.md', '47fb4a845e13d45e5fa06316a1d3e8b8e5c2aa9f170a00866e83f534ff9d562b')]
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
