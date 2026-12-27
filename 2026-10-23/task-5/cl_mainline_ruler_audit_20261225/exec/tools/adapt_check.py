"""Derive check_consult.py for this packet from this morning's script; every replacement must match exactly once."""
from pathlib import Path
EX = Path(__file__).resolve().parents[1]
s = (EX.parents[1]/'cl_mainline_consult_deepen_20261225/exec/tools/check_consult.py').read_text('utf-8')
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
r("Q_SHA = '30e6adffdbed30f9dc2e971e3d8028eb991ebbb737f70da9b7470d3540b01a24'      # dispatch C01\n",
  "Q_SHA = '74b3973ea6164202b76539f6807ab082f266c74919c8340d24377e250eda3f80'      # packet as built\n")
r('# dispatch C15', '# dispatch C12'); r('# dispatch C07', '# dispatch C11')
r("def a1(q): return sha(q) == Q_SHA\n", '''N = 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/'
SRC = [('Q', 'cl_mainline_ruler_audit_20261225/QUESTION_RULER_AUDIT_PART1.md', '5c6bcab50943e2c2dfd409e7eb03a155dbf0468774450a6df33bbb596c35079e'),
 ('A', 'cl_mainline_board_dense_20261222/MAINLINE_BOARD_DENSE_20261222.md', '7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09'),
 ('B', 'cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222_r2.md', 'c7bcdb204a74b05f3069f8b7051742858b7bc8e60ce93e2d4b68d3e3a7b526e2'),
 ('C', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
 ('D', N + 'MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md', '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'),
 ('E', 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', '739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87'),
 ('F', 'cl_mainline_calibrated_menu_20261222/MENU_COSINE_20261222.md', '47fb4a845e13d45e5fa06316a1d3e8b8e5c2aa9f170a00866e83f534ff9d562b')]  # dispatch C03-C09
def a1(q):
    """problems found; [] = question and six originals, in order, byte-identical except the logged placeholders of the logged lengths"""
    log = json.loads((EX/'records/BUILD_RECORD.json').read_bytes().decode('utf-8'))['replacements']
    parts = re.split(rb'^===== Material ([A-F]) =====\\n', q, flags=re.M)
    got = [('Q', parts[0])] + [(parts[i].decode(), parts[i + 1]) for i in range(1, len(parts), 2)]
    if [t for t, _ in got] != [t for t, _, _ in SRC]: return ['order ' + ''.join(t for t, _ in got)]
    bad, used = [], 0
    for (t, body), (_, rel, want) in zip(got, SRC):
        raw = (T5/rel).read_bytes()
        if sha(raw) != want: bad.append(t + ' original sha')
        o, p = raw.split(b'\\n'), body.split(b'\\n')
        if len(o) != len(p): bad.append('%s line count %d vs original %d' % (t, len(p), len(o))); continue
        for n, (x, y) in enumerate(zip(o, p), 1):
            ent = [e for e in log if (e['material'], e['line']) == (t, n)]; used += len(ent)
            if not ent:
                if x != y: bad.append('%s line %d differs' % (t, n))
                continue
            bits = re.split(rb'(<path>|<host>|<user>)', y); it = iter(ent); rx = b''
            if len(bits) != 2 * len(ent) + 1: bad.append('%s line %d placeholder count' % (t, n)); continue
            for k, s in enumerate(bits): rx += re.escape(s) if k % 2 == 0 else b'[!-~]{%d}' % next(it)['length_before']
            if not re.fullmatch(rx, x): bad.append('%s line %d text around placeholder' % (t, n))
    if used != len(log): bad.append('log entries used %d of %d' % (used, len(log)))
    return bad
''')
r("show('A1 packet copy sha', sha(q), Q_SHA); show('A1 dispatched packet sha', sha((EX.parent/'QUESTION.md').read_bytes()), Q_SHA)",
  "show('A1 packet sha as built', sha(q), Q_SHA); show('A1 differences from the originals beyond the 7 logged placeholders', a1(q), [])")
r("    show('A1 violation: one byte changed', a1(bytes([q[0] ^ 1]) + q[1:]), False)\n",
  "    L = q.split(b'\\n'); k = L.index(b'===== Material C =====') + 20\n"
  "    show('A1 violation: one original line dropped', a1(b'\\n'.join(L[:k] + L[k + 1:])), ['C line count 336 vs original 337'])\n"
  "    show('A1 violation: one word changed on a placeholder line', a1(q.replace(b'10417_<host>', b'10418_<host>')), ['F line 171 text around placeholder'])\n")
with (EX/'tools/check_consult.py').open('x', encoding='utf-8', newline='\n') as f: f.write(s)
