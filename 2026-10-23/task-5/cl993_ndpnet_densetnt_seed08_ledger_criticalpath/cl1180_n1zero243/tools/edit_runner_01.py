"""Edits of code/runner.py and code/total_zero.py before their first run; each must match once."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
E = {'code/runner.py': [
 ("        if not over: blind += max(0.0, t1 - max([t0] + [e for e, _, _ in w]))\n", "        if not over: blind += max(0.0, t1 - max([t0, born] + [e for e, _, _ in w]))\n"),
 ("    for out, over in outs:\n", "    for out, over, born in outs:\n"),
 ("trial['outs'] = [(o, True if o == r['out'] else v) for o, v in trial['outs']]", "trial['outs'] = [(o, True if o == r['out'] else v, b) for o, v, b in trial['outs']]"),
 ("trial['outs'].append((list(run.values())[-1]['out'], False))", "trial['outs'].append((list(run.values())[-1]['out'], False, time.time()))"),
 ("outs=[(r['out'], False) for r in run.values()])", "outs=[(r['out'], False, r['t0']) for r in run.values()])"),
 ("        if trial and why is None: trial", "        if trial and why is not None: trial = None  # fewer processes than measured: measured again later\n        if trial: trial"),
 ("        if checks: tag, seed, n = checks.pop(0); kind = 'SHARD_CHECK'; cmd = [f'{J}/code/check_zero.py', str(cfgp), str(seed), f'{J}/shards/{n}.txt', f'{J}/runs/{tag}', f'{J}/checks/{tag}.json', f'{J}/checks/{tag}.npz']\n",
  "        if checks:\n            tag, seed, n = checks.pop(0); kind = 'SHARD_CHECK'; cid = tag; i = 1\n            while (J / f'checks/{cid}.txt').exists(): i += 1; cid = f'{tag}.c{i}'  # an earlier session ended during this check\n"
  "            cmd = [f'{J}/code/check_zero.py', str(cfgp), str(seed), f'{J}/shards/{n}.txt', f'{J}/runs/{tag}', f'{J}/checks/{cid}.json', f'{J}/checks/{cid}.npz']\n"),
 ("kind = 'SEED_TOTAL'; tag = f'total_{P}_{seed}_{SID}';", "kind = 'SEED_TOTAL'; cid = tag = f'total_{P}_{seed}_{SID}';"),
 ("        if (J / f'checks/{tag}.txt').exists(): tag_txt = f'{J}/checks/{tag}.{SID}.txt'; log('CHECK_AGAIN_NOT_POSSIBLE', tag, 'its files exist'); stop = stop or (40, f'{tag} has check files but no done mark')\n        else: chk = (", "        chk = ("),
 ("stdout=open(f'{J}/checks/{tag}.txt', 'x')", "stdout=open(f'{J}/checks/{cid}.txt', 'x')"),
 ("env=dict(env, CUDA_VISIBLE_DEVICES='')), kind, tag, seed, n)", "env=dict(env, CUDA_VISIBLE_DEVICES='')), kind, tag, seed, n, cid)"),
 ("        p, kind, tag, seed, n = chk; chk = None; text = Path(f'{J}/checks/{tag}.txt')", "        p, kind, tag, seed, n, cid = chk; chk = None; text = Path(f'{J}/checks/{cid}.txt')"),
 ("json.loads((J / f'checks/{tag}.json').read_text())['gate']", "json.loads((J / f'checks/{cid}.json').read_text())['gate']"),
 ("{time.strftime(\"%FT%T%z\")} {tag}\\n')", "{time.strftime(\"%FT%T%z\")} {tag} {cid}\\n')")],
 'code/total_zero.py': [
 ("    tag = d.read_text().split()[1]; r = json.loads((J / f'checks/{tag}.json').read_text()); z = np.load(J / f'checks/{tag}.npz')\n", "    _, tag, cid = d.read_text().split(); r = json.loads((J / f'checks/{cid}.json').read_text()); z = np.load(J / f'checks/{cid}.npz')\n"),
 ("hashlib.sha256((J / f'checks/{tag}.npz').read_bytes())", "hashlib.sha256((J / f'checks/{cid}.npz').read_bytes())")]}
for f, ed in E.items():
    t = (H / f).read_bytes().decode()
    for a, b in ed:
        assert t.count(a) == 1, (f, t.count(a), a[:80]); t = t.replace(a, b)
    compile(t, f, 'exec'); (H / f).write_bytes(t.encode()); print('edited', f, len(ed))
