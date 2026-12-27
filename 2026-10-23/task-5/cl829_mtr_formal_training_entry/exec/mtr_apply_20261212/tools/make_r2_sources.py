"""r2 sources from the r1 files by stated replacements (the r1 files were run and stay as they are).  usage: python -B tools/make_r2_sources.py
mtr_apply: temporary directory inside the private scratch folder; the identity index is compared after the windows and attributes agree.
check_apply: every refusal must give its own reason; H_cv is compared with the frozen module's second implementation; a missing package ends the check."""
import hashlib
from pathlib import Path

H = Path(__file__).resolve().parent.parent
PAIRS = {
    ('new/mtr_apply.py', 'new/mtr_apply_r2.py'): [
        ("    state = dict(package=None, windows=None)\n    try:\n",
         "    os.environ['TMPDIR'] = str(priv.root / 'scratch')                    # the only folder the read boundary leaves for temporary files\n    state = dict(package=None, windows=None)\n    try:\n"),
        ("    identity = HC.load_cache_index(cfg['identity_index']['dir'], cfg['identity_index']['sha256'])\n",
         "    win = MW.Windows(PC, FV, ST, metas, attributes, workers, scratch)\n    identity = HC.load_cache_index(cfg['identity_index']['dir'], cfg['identity_index']['sha256'])\n"),
        ("'identity index covers other windows')\n    win = MW.Windows(PC, FV, ST, metas, attributes, workers, scratch)\n", "'identity index covers other windows')\n")],
    ('tools/check_apply.py', 'tools/check_apply_r2.py'): [
        ("attributes_short='', policy_other_seed='',", "attributes_short='cover different windows', policy_other_seed='G_direct_s20261007_standardizer',"),
        ("REASON[name] in reason and reason, 'rc %d: %s'", "REASON[name] in reason, 'rc %d: %s'"),
        ("body = {k: json.loads(", "if failed:\n    print('RESULT: FAIL ' + '; '.join(failed))\n    raise SystemExit(1)\nbody = {k: json.loads("),
        ("        row.update(x_o=ft['x_o'],", "        hv = FV.hcv_window(arrays['s0_obj_trajs'], arrays['s0_obj_trajs_mask'], arrays['cand_obj_trajs'], arrays['cand_obj_trajs_mask'])\n        row.update(hcv=(hv['o_star'], hv['i_star'], hv['s_w']), x_o=ft['x_o'],"),
        ("P_del=-1, G_direct=-1, menu=[]", "P_del=-1, G_direct=-1, x_H_cv=-1, x_H_cv_tau0=-1, x_G_direct_forced=-1, menu=[]"),
        ("            o[policy + '_margin'] =", "            if policy == 'G_direct':\n                o['x_G_direct_forced'] = next(i for i, a in enumerate(L['acts']) if a['kind'] == 'R' and (a['slot'], a['candidate']) == (best // x['L'] + 1, best % x['L']))\n"
         "            o[policy + '_margin'] ="),
        ("        for policy, table in (('P_del', 'x_o'), ('G_direct', 'x_oi')):\n",
         "        for name, tau in (('x_H_cv', float(references[str(s)]['H_cv']['tau'])), ('x_H_cv_tau0', 0.0)):\n            if x['hcv'][2] is not None and x['hcv'][2] > tau:\n"
         "                o[name] = next(i for i, a in enumerate(L['acts']) if a['kind'] == 'R' and (a['slot'], a['candidate']) == x['hcv'][:2])\n"
         "        for policy, table in (('P_del', 'x_o'), ('G_direct', 'x_oi')):\n"),
        ("'S_best', 'P_del', 'G_direct'):\n            if a[k][e] != o[k]:", "'S_best', 'P_del', 'G_direct', 'x_H_cv', 'x_H_cv_tau0', 'x_G_direct_forced'):\n            if a[k][e] != o[k]:"),
        ("'x_M2_acted', 'x_H_cv')}", "'x_M2_acted', 'x_H_cv', 'x_H_cv_tau0')}")],
    ('tools/build_apply.py', 'tools/build_apply_r2.py'): [
        ("    files[n] = (H / 'new' / n).read_bytes()\n", "    files[n] = (H / 'new' / {'mtr_apply.py': 'mtr_apply_r2.py'}.get(n, n)).read_bytes()\n")],
    ('tools/make_rehearsal_apply_241.py', 'tools/make_rehearsal_apply_241_r2.py'): [
        ("files = {n: (H / 'tools' / n).read_bytes() for n in ('make_world.py', 'check_apply.py', 'check_dev.py')}", "files = {'make_world.py': (H / 'tools/make_world.py').read_bytes(), 'check_apply.py': (H / 'tools/check_apply_r2.py').read_bytes()}"),
        ("setsid nohup nice -n 19 bash dev.sh $PY $FM $CI > DEV.log 2>&1 < /dev/null &\necho \"DEV_PID $!\"\nfor i in $(seq 1 20); do sleep 4; grep -q WORLD_END WORLD.log && grep -q DEV_END DEV.log && break; done\n",
         "for i in $(seq 1 110); do sleep 5; grep -q WORLD_END WORLD.log && break; done\n"),
        ("cut -c1-400 WORLD.log\necho ==DEV\ncut -c1-400 DEV.log\n'''", "cut -c1-600 WORLD.log\n'''"),
        ("cut -c1-600 WORLD.log\\necho ==DEV\\ncut -c1-600 DEV.log\\n'", "cut -c1-600 WORLD.log\\n'")],
}
for (src, dst), pairs in PAIRS.items():
    text = (H / src).read_text(encoding='utf-8')
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit('%s: %d times: %s' % (src, text.count(old), old[:80]))
        text = text.replace(old, new)
    with (H / dst).open('xb') as f:
        f.write(text.encode('utf-8'))
    print(hashlib.sha256(text.encode('utf-8')).hexdigest(), dst)
