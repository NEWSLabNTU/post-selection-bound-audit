"""Derive consult.py, build_package.py, check_consult.py from the previous round; each replacement must match exactly once."""
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; OLD = EX.parents[1]/'cl_mainline_ruler_audit_20261225/exec'
def derive(name, reps):
    s = (OLD/name).read_bytes().decode('utf-8')
    for a, b in reps:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    with (EX/name).open('xb') as f: f.write(s.encode('utf-8'))
derive('consult.py', [("(wd/'QUESTION.md').read_text(encoding='utf8')", "(wd/'QUESTION.md').read_bytes().decode('utf8')")])
def src(t):  # new SRC body, same layout in both scripts
    return t[t.index("SRC = [('Q'"):t.index("9d562b')]") + len("9d562b')]")]
NEW = """SRC = [('Q', 'cl_mainline_consult_strengthen_20261225/QUESTION_STRENGTHEN.md', '903b550c37b9957d698f12cb405347c7714d70731c27556f9ea3fb372ab484bd'),
 ('A', 'cl_mainline_board6_20261225/MAINLINE_BOARD_6_20261225.md', 'dd4a9dc24464aaf3769fdc2d56808ad591cb197eae94904f66daaa412fd00982'),
 ('B', 'cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222_r2.md', 'c7bcdb204a74b05f3069f8b7051742858b7bc8e60ce93e2d4b68d3e3a7b526e2'),
 ('C', 'cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md', '8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463'),
 ('D', 'cl1329_keyan11/ruler_1225/deliv/MAINLINE_RULER_SHEET_20261225_r3.md', 'a494ab8112ef2bd7df71f3528368a0cc2938c568940d30f136936e9ed0256b1c'),
 ('E', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
 ('F', 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', '739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87'),
 ('G', 'cl_mainline_calibrated_menu_20261222/MENU_COSINE_20261222.md', '47fb4a845e13d45e5fa06316a1d3e8b8e5c2aa9f170a00866e83f534ff9d562b')]"""
b = (OLD/'tools/build_package.py').read_bytes().decode('utf-8'); c = (OLD/'tools/check_consult.py').read_bytes().decode('utf-8')
derive('tools/build_package.py', [(src(b), NEW), ('question + six originals', 'question + seven originals'),
 ("b'<host>'), (re.compile(rb'thsxw')", "b'<host>'), (re.compile(rb'newslab-server-\\d+'), b'<host>'), (re.compile(rb'thsxw')"),
 ("    out, log = b'', []\n", "    out, log, rawpack = b'', [], b''\n"),
 ("        lines = raw.split(b'\\n')\n", "        rawpack += label(t) + raw; lines = raw.split(b'\\n')\n"),
 ("    with (EX/'QUESTION.md').open('xb') as f: f.write(out)\n", "    with (EX/'neg/PACKET_BEFORE_PLACEHOLDERS.md').open('xb') as f: f.write(rawpack)  # local only, never sent\n    with (EX/'QUESTION.md').open('xb') as f: f.write(out)\n")])
derive('tools/check_consult.py', [(src(c), NEW), ('question and six originals', 'question and seven originals'), ('([A-F])', '([A-G])'),
 ("Q_SHA = '74b3973ea6164202b76539f6807ab082f266c74919c8340d24377e250eda3f80'      # packet as built", "Q_SHA = json.loads((EX/'records/BUILD_RECORD.json').read_bytes().decode('utf-8'))['package_sha256']      # packet as built"),
 ('# dispatch C12', '# dispatch C13'), ('# dispatch C11', '# dispatch C12'), ('# dispatch C03-C09', '# dispatch C03-C10'), ('the 7 logged', 'the logged'),
 ("show('consult.py line 31 is the cap change only', new[30] == old[30].replace('max_output_tokens=100000', 'max_output_tokens=120000'), True)",
  "show('consult.py line 31: cap and byte-exact packet read only', new[30] == old[30].replace('max_output_tokens=100000', 'max_output_tokens=120000').replace(\"read_text(encoding='utf8')\", \"read_bytes().decode('utf8')\"), True)"),
 ("show('A2 request parameters and body', a2(rb, q), True)\n", "show('A2 request parameters and body', a2(rb, q), True)\nshow('A3 host names, account, server paths left (not in the scan rules)', len(re.findall(rb'newslab-server|thsxw|/home/|/tmp\\d*/', q)), 0)\n"),
 ('C line count 336 vs original 337\'], ', "C line count 649 vs original 650'], ") if False else ("['C line count 336 vs original 337']", "['C line count 649 vs original 650']"),
 ("['F line 171 text around placeholder']", "['G line 171 text around placeholder']")])
