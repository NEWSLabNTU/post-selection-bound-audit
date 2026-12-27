"""Rehearsal on 243 of the four scripts arm, again, yield, progress of the switch, with the stand-in job of tests/t06_<..>/standin/good (real runner.py, real switch; stand-in forwards, checks, card query). CPU, no card. Writes only under the new folder. Prints every replaced place.
Usage: python -B rehearse.py <folder with the four scripts> <NN> <finished stand-in case 'good'> <new folder>"""
import base64, hashlib, re, subprocess, sys, time
from pathlib import Path
S, nn, O, T = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]); T.mkdir(); K = T / 'job'; W = K / 'switch_n2_06'; J = '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'; h = lambda b: hashlib.sha256(b).hexdigest(); sub = lambda t: t.replace(str(O), str(K)).replace('cl1187t_good', 'cl1187r_n1')
for d in ('code', 'shards', 'lists', 'scripts'): (K / d if d != 'scripts' else T / d).mkdir(parents=True)
for f in [*O.glob('code/*'), *O.glob('shards/*'), *O.glob('lists/*'), *(O / x for x in ('smi', 'free', 'repeat.log', 'r.json'))]: f.is_file() and (K / f.relative_to(O)).write_text(sub(f.read_text()))
(K / 'smi').chmod(0o755); (K / 'standin.json').write_text('{"window_s": 1.5}'); (K / 'SUMS').write_text(''.join(f'{h((K / f).read_bytes())}  {f}\n' for f in ('code/runner.py', 'code/n0_ledger_r5.py', 'shards/SHARDS.json'))); (T / 'all_shards').write_text('6')
new = {n: sub((O / 'switch_n2_06' / n).read_text()) for n in ('switch_n2_06.sh', 'config_N2_06.json', 'again243_n1_02.sh')}; new['again243_n1_02.sh'] = new['again243_n1_02.sh'].replace(h((O / 'code/config_N1_02.json').read_bytes()), h((K / 'code/config_N1_02.json').read_bytes()))
py = re.search(r' -B \$J/code/runner\.py \$W/config_N2_06\.json check', (S / f'arm243_n2_06_{nn}.sh').read_text()); assert py
def standin(n):
    t = (S / f'{n}243_n2_06_{nn}.sh').read_text()
    if n == 'arm':
        for k, v in new.items(): m = re.search(rf"base64 -d > {re.escape(k)} <<'B64'\n(.*?)B64\n", t, re.S); old = base64.b64decode(m.group(1)); t = t.replace(m.group(1), base64.encodebytes(v.encode()).decode()); assert t.count(f'{h(old)}  {k}') == 1; t = t.replace(f'{h(old)}  {k}', f'{h(v.encode())}  {k}'); print('REPLACED arm', k, 'and its digest')
    for x, y in (('505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1', h((K / 'SUMS').read_bytes())), (J, str(K)), ('cl1187_switch"', 'cl1187r_switch"'), ('-s cl1187_switch ', '-s cl1187r_switch ')): print('REPLACED', n, x[-40:], 'places', t.count(x)); t = t.replace(x, y)
    (T / f'scripts/{n}.sh').write_text(t); return t
t = {n: standin(n) for n in ('arm', 'again', 'yield', 'progress')}; x = h(new['config_N2_06.json'].encode()); (T / 'scripts/spoiled.sh').write_text(t['arm'].replace(x, '0' + x[1:] if x[0] != '0' else '1' + x[1:]).replace(str(W), str(W) + '_spoiled').replace('W=' + str(K) + '/switch_n2_06', 'W=' + str(K) + '/switch_n2_06_spoiled'))
def run(n, why): print(f'== {n} ({why})', flush=True); r = subprocess.run(['bash', str(T / f'scripts/{n}.sh')], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True); print('\n'.join(y[:300] for y in r.stdout.splitlines() if 'MiB' not in y)); print('EXIT', r.returncode, flush=True)
def until(f, s=120):
    e = time.time() + s
    while time.time() < e:
        if f(): return
        time.sleep(0.2)
    print('NOT_SEEN', flush=True)
alive = lambda s: subprocess.run(['tmux', 'has-session', '-t', '=' + s], capture_output=True).returncode == 0; log = lambda: (K / 'switch_n2_06.log').read_text(); done = lambda p: len(list((K / 'done').glob(p + '*'))) if (K / 'done').exists() else 0
run('spoiled', 'one digest is wrong: must refuse'); print('SESSION', alive('cl1187r_switch')); subprocess.run(['tmux', 'new-session', '-d', '-s', 'cl1187r_n1', f'{sys.executable} -B {K}/code/runner.py {K}/code/config_N1_02.json >> {K}/job_N1.log 2>&1'], check=True); until(lambda: (K / 'job_N1.log').exists() and ' SHARD_START ' in (K / 'job_N1.log').read_text())
run('arm', 'N1 at work: must start and wait'); run('arm', 'second time: must refuse'); until(lambda: done('N2_') >= 2); run('yield', 'zero N2 at work: finish, start nothing'); until(lambda: 'SWITCH_END' in log()); print('AFTER_YIELD', log().splitlines()[-1][:200], '| N1 alive', alive('cl1187r_n1'), '| N2 done', done('N2_'))
run('again', 'YIELD is there: must refuse'); (K / 'YIELD').rename(K / 'YIELD_renamed_by_hand'); run('again', 'must do the rest and give the card back to N1'); until(lambda: log().count('SWITCH_END') == 2); print('AFTER_AGAIN', log().splitlines()[-1][:200], '| N1 alive', alive('cl1187r_n1')); run('progress', 'must print'); until(lambda: not alive('cl1187r_n1')); print('DONE N1', done('N1_'), 'of 12 N2', done('N2_'), 'of 6'); print('== whole log'); print('\n'.join(y[:330] for y in log().splitlines()))
