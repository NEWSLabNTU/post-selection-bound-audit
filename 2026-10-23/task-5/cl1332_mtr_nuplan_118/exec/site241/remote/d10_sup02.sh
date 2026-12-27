nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
date -Is
[ "$(df -BG --output=avail /home/thsxw | tail -1 | tr -dc 0-9)" -ge 230 ] || { echo "space"; exit 7; }
W=/home/thsxw/cl829_mtr_scoring/site_20261225
test ! -e $W/sup02
mkdir -p $W/sup02/code $W/sup02/work
cd $W/sup02
cat > code/ACCEPTANCE_PLAN_CHAIN_SUP02.md <<'EOF_A'
# 开发集整程的补核 02：验收表

写在运行之前。起因：补核 01 的 J5 没过（原记录保留，不改）。那条检查在统计结果文件里找 “endpoint” 这个词；第一版的统计结果里本来就有一栏叫 `sentences.endpoints`，指主要和次要统计终点，与三秒终点误差无关，所以这条检查在任何一次运行上都会不过。
要核的性质没有变：三秒终点误差标明“描述用”，不进统计。只读整程已经写好的合成标签结果，不读真标签，不重跑接标签。

|条|性质|核对|必须不过的例|
|---|---|---|---|
|T1|第一版没有终点误差：分数文件里没有这两个字段，也没有说明栏。这样“两版统计结果逐字节相同”才说明问题|三颗的分数文件和 SCORES.json|给第一版加上一个字段名|
|T2|两版统计结果逐字节相同（重做一遍 J1）|整个文件比|改一个字节|
|T3|第二版比第一版多出来的字段，恰好是说明栏里列的两个，三颗、两种状态都是；每条说明以“描述用”开头|字段名的集合比较|去掉一条说明；说明不以“描述用”开头|
|T4|统计结果里没有这两个字段名，没有“描述用”，也没有 `endpoint_3s`；两种状态都查|在整个文件里找|往统计结果里塞一个终点误差|
|T5|统计结果里凡是带 “endpoint” 的栏名，只有 `sentences.endpoints` 一处，两版都是，两种状态都是|把全部栏名走一遍|同 T4|
EOF_A
cat > code/check_j5.py <<'EOF_B'
# -*- coding: utf-8 -*-
"""Supplement 02 of the development whole chain: the 3 s endpoint error is marked descriptive and stays out of the statistics.  Made-up labels only.
usage: check_j5.py RUNS_DIR"""
import json, sys, tempfile, shutil
from pathlib import Path
import numpy as np
NAMES = {'top1_endpoint_3s_mm', 'arms_endpoint_3s_mm'}
SEEDS = (20261006, 20261007, 20261008)
failed = []


def check(name, ok, more=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, more), flush=True)
    if not ok: failed.append(name)


def fields(run, seed):
    """what one sealed score file holds: array names plus the names of the per-action rows"""
    with np.load(run / 'scores' / ('formal_%d.npz' % seed)) as z:
        return set(z.files) | set(z['scalar_names'].tolist())


def paths(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield at + '.' + k
            yield from paths(v, at + '.' + k)
    elif isinstance(x, list):
        for v in x: yield from paths(v, at + '[]')


def verdicts(runs):
    """the five conditions of the acceptance table as {name: (true or false, counts)}"""
    r1, r2, r3 = (runs / x for x in ('join_r1_good', 'join_r2_good', 'join_r2_partial'))
    s1, s2, s3 = (json.loads((r / 'SCORES.json').read_bytes()) for r in (r1, r2, r3))
    out = {}
    first = [fields(r1, s) for s in SEEDS]
    out['T1 the first revision holds no endpoint error'] = (not any(f & NAMES for f in first) and 'descriptive_fields' not in s1, '%d score files' % len(first))
    out['T2 the statistics of both revisions are the same bytes'] = ((r1 / 'RESULTS.json').read_bytes() == (r2 / 'RESULTS.json').read_bytes(), '%d bytes' % (r1 / 'RESULTS.json').stat().st_size)
    ok, n = True, 0
    for run, said in ((r2, s2['descriptive_fields']), (r3, s3['descriptive_fields'])):
        ok &= set(said) == NAMES and all(v.startswith('描述用') for v in said.values())
        for s, old in zip(SEEDS, first):
            ok &= fields(run, s) - old == set(said); n += 1
    out['T3 the fields the second revision adds are exactly the two marked descriptive'] = (ok, '%d score files' % n)
    texts = {r.name: (r / 'RESULTS.json').read_text(encoding='utf-8') for r in (r1, r2, r3)}
    out['T4 the statistics name no endpoint error'] = (not any(w in t for t in texts.values() for w in (*NAMES, 'endpoint_3s', '描述用')), '%d files' % len(texts))
    where = {k: sorted({p for p in paths(json.loads(t)) if 'endpoint' in p.rsplit('.', 1)[-1]}) for k, t in texts.items()}
    out['T5 the word endpoint is a column name at one place only'] = (all(v == ['.sentences.endpoints'] for v in where.values()), json.dumps(where))
    return out


def dump(path, x):
    path.write_text(json.dumps(x, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')


def faults(runs, work):
    """five faults put into copies; each must turn the named condition false"""
    def first_has_it(d):
        p = d / 'join_r1_good/scores' / ('formal_%d.npz' % SEEDS[1])
        with np.load(p) as z: a = {k: z[k] for k in z.files}
        np.savez(p, arms_endpoint_3s_mm=np.zeros(1), **a)
    def one_byte(d):
        p = d / 'join_r2_good/RESULTS.json'; b = bytearray(p.read_bytes()); b[len(b) // 2] ^= 1; p.write_bytes(bytes(b))
    def mark_gone(d):
        p = d / 'join_r2_partial/SCORES.json'; x = json.loads(p.read_bytes()); x['descriptive_fields'].pop('arms_endpoint_3s_mm'); dump(p, x)
    def mark_other(d):
        p = d / 'join_r2_good/SCORES.json'; x = json.loads(p.read_bytes()); x['descriptive_fields']['top1_endpoint_3s_mm'] = '登记指标'; dump(p, x)
    def into_stats(d):
        p = d / 'join_r2_partial/RESULTS.json'; x = json.loads(p.read_bytes()); x['top1_endpoint_3s_mm'] = 1.0; dump(p, x)
    for name, make, want in (('a field in the first revision', first_has_it, ('T1',)), ('one byte of the statistics', one_byte, ('T2',)), ('a mark missing', mark_gone, ('T3',)),
                             ('a mark that does not say descriptive', mark_other, ('T3',)), ('an endpoint error in the statistics', into_stats, ('T4', 'T5'))):
        d = Path(tempfile.mkdtemp(dir=work)); shutil.copytree(runs, d / 'runs', ignore=shutil.ignore_patterns('std*.txt', 'events.jsonl', 'identity.json', 'PUBLIC.json'))
        make(d / 'runs')
        try: bad = tuple(k[:2] for k, v in verdicts(d / 'runs').items() if not v[0])
        except (ValueError, UnicodeDecodeError) as e: bad = ('unreadable: ' + type(e).__name__,)
        check('SELFTEST %s is refused' % name, set(want) <= set(bad), 'false: %s' % ' '.join(bad))


if __name__ == '__main__':
    runs, work = Path(sys.argv[1]), Path(sys.argv[2])
    for k, (ok, more) in verdicts(runs).items(): check(k, ok, more)
    small = work / 'small'                       # the self-tests change copies that hold a few actions only
    for r in ('join_r1_good', 'join_r2_good', 'join_r2_partial'):
        (small / r / 'scores').mkdir(parents=True)
        for f in ('RESULTS.json', 'SCORES.json'): shutil.copyfile(runs / r / f, small / r / f)
        for s in SEEDS:
            with np.load(runs / r / 'scores' / ('formal_%d.npz' % s)) as z:
                np.savez(small / r / 'scores' / ('formal_%d.npz' % s), **{k: (z[k] if k in ('scalar_names', 'arm_names') else np.zeros(1)) for k in z.files})
    check('the small copies give the same five answers', {k: v[0] for k, v in verdicts(small).items()} == {k: v[0] for k, v in verdicts(runs).items()})
    faults(small, work)
    print('RESULT: %s' % ('PASS' if not failed else 'FAIL ' + '; '.join(failed)))
    raise SystemExit(bool(failed))
EOF_B
cat > SUMS <<'EOF_S'
cbbdaa4ea0cafeaba989559d1540ae883eca5399e5ebc6482b487b3ee7371a79  code/ACCEPTANCE_PLAN_CHAIN_SUP02.md
852aedfc83376fd37ac89388a09bd26477b59cd42e62f48a743ecaa028df69a5  code/check_j5.py
EOF_S
sha256sum -c SUMS
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
{ date -Is; rc=0; taskset -c 0-7 nice -n 19 $PY -B code/check_j5.py $W/chain/world/runs $W/sup02/work || rc=$?; echo "SUP2_RC $rc"; date -Is; echo SUP2_END; } > sup02.log 2>&1
cat sup02.log
echo D10_END
