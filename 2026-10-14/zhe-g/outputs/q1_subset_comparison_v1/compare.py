"""Registered v11 section 7, CPU only: H-source subset opportunity comparison.

prepare: freeze code, tests, exact input bytes, and source identification.
run: verify the freeze, read existing caches, compute once, verify inputs again.
No predictor, torch, raw DB, sealed set, or donor-side outcome is used.
"""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
import os
import platform
import sys
import traceback
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from subset_stats import em, evaluate_cell

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
H = BASE/'h_run_v1'
G = BASE/'matching_subset_v1'/'returned_server'
Q = BASE/'composition_run_v3'
EXPECTED = {'SF': {'K':18,'windows':474,'main':(236,195),'swap':(238,204)},
            'WF': {'K':19,'windows':459,'main':(233,192),'swap':(226,196)}}
MANIFEST_SHA = {'SF':'f15be0d166f297874de7b872bcd04e3d90a4fb3da06a6a4a955c59f0b3a70b27',
                'WF':'01404524dfcbda2d0932c97da488fd5b59e5039fc23a57919dafcf44e5efb120'}
FREEZE_SHA = '44ac3ebf14c99444950749d38a7347100e531d196ecf30406309527d3fb75f60'
G_TABLES_SHA = '70ced208dbfb5f40e260eb1f56d3c6333a02618a30473e14900870123964c75b'


def require(c, m):
    if not c:
        raise ValueError(m)


def utc():
    return datetime.now(timezone.utc).isoformat()


def sha(p):
    h = hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1<<20), b''):
            h.update(b)
    return h.hexdigest()


def read_json(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def read_rows(p):
    op = gzip.open if str(p).endswith('.gz') else open
    with op(p, 'rt', encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def read_npz(p):
    with np.load(p, allow_pickle=False) as z:
        return {k:z[k] for k in z.files}


def write_json(p, value):
    with Path(p).open('x', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2, allow_nan=False)


def write_csv(p, rows):
    fields = list(dict.fromkeys(k for r in rows for k in r))
    with Path(p).open('x', encoding='utf-8', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=fields)
        wr.writeheader()
        wr.writerows(rows)


def checksum_manifest(p):
    out = {}
    for line in Path(p).read_text(encoding='utf-8-sig').splitlines():
        if not line.strip(): continue
        digest, rel = line.split(None, 1)
        out[rel.lstrip('*').removeprefix('./').replace('\\','/')] = digest.lower()
    return out


def stored_gain(info, gains, metric):
    """The exact expression used by the H repaired frozen analysis."""
    require(metric in ('top1','minADE6'), 'unknown metric')
    baseline = float(info['J0'] if metric == 'top1' else info['baseline_metrics']['minADE'])
    post = np.asarray(gains['J1' if metric == 'top1' else 'minADE'], dtype=np.float64)
    require(math.isfinite(baseline) and baseline >= 0 and post.ndim == 1 and
            np.isfinite(post).all() and (post>=0).all(), 'invalid stored J')
    return baseline, baseline-post


def matched_indices(out_rank0, in_rank0, pairs):
    """H order is authoritative; csv ranks are one-based, never use row slicing."""
    o, i = np.asarray(out_rank0), np.asarray(in_rank0)
    require(o.ndim == i.ndim == 1 and len(o)==len(i), 'bad H action arrays')
    index = {(int(a)+1,int(b)+1):j for j,(a,b) in enumerate(zip(o,i))}
    require(len(index)==len(o), 'duplicate H action')
    pairs = list(pairs)
    require(len(set(pairs))==len(pairs), 'duplicate matched action')
    require(all(p in index for p in pairs), 'matched action absent from H')
    return np.array(sorted(index[p] for p in pairs), dtype=np.int64)


def build_structure(model):
    a = read_npz(H/'structure'/f'action_map_{model}.npz')
    K = EXPECTED[model]['K']
    require(str(a['model'])==model and int(a['K'])==K, 'H model/K')
    sids = [str(s) for s in a['scene_ids']]
    require(len(sids)==EXPECTED[model]['windows'] and len(set(sids))==len(sids), 'H windows')
    result = {}
    for w,sid in enumerate(sids):
        l,r = map(int,a['offsets'][w:w+2]); ll,rr = map(int,a['legal_out_offsets'][w:w+2])
        o,i = a['out_rank0'][l:r].astype(int),a['in_rank0'][l:r].astype(int)
        legal = a['legal_out_rank0'][ll:rr].astype(int)
        N,n,M = int(a['N'][w]),int(a['n_w'][w]),int(a['M_w'][w])
        require(n==r-l and M==min(64,n) and len(legal)==K and set(legal)==set(range(K)), 'H structure '+sid)
        expected = {(out,inc) for out in legal for inc in range(K,N)}
        require(set(zip(o.tolist(),i.tolist()))==expected and len(expected)==len(o), 'H action Cartesian product '+sid)
        require(n==K*(N-K) and int(a['c_w'][w])==N-K, 'H action counts '+sid)
        result[sid] = dict(sid=sid,rec=str(a['groups'][w]),K=K,N=N,n_H=n,M_H=M,o=o,i=i)
    return result


def role_structure(model,role,windows):
    split = read_rows(G/'tables'/f'split_{model}.csv')
    role_name = 'T' if role=='main' else 'D'
    recgroup = {}
    for s in split:
        if s['role'] != role_name or s['has_target'] != '1': continue
        for rec in s['recordings'].split('\n'):
            require(rec and rec not in recgroup, 'duplicate split recording')
            recgroup[rec] = s['group_id']
    targets = {sid:x for sid,x in windows.items() if x['rec'] in recgroup}
    scalar = read_rows(G/'work'/f'scalar_audit_{model}_{role}.csv.gz')
    natural = defaultdict(set); seen = defaultdict(set)
    for row in scalar:
        sid,rk = row['window_id'],int(row['rank'])
        require(row['model']==model and row['role']==role and sid in targets, 'scalar identity')
        require(rk not in seen[sid] and row['natural'] in ('0','1'), 'duplicate/bad scalar flag')
        seen[sid].add(rk)
        if row['natural']=='1': natural[sid].add(rk)
    require(set(seen)==set(targets), 'scalar window coverage')
    for sid,x in targets.items():
        require(seen[sid]==set(range(x['K']+1,x['N']+1)), 'scalar candidate coverage '+sid)
    pairs = defaultdict(list)
    for row in read_rows(G/'tables'/f'pairs_{model}_{role}.csv.gz'):
        require(row['model']==model and row['role']==role and row['window_id'] in targets, 'pair identity')
        pairs[row['window_id']].append((int(row['o_rank']),int(row['i_rank'])))
    donors = defaultdict(list)
    for row in read_rows(G/'tables'/f'donors_{model}_{role}.csv.gz'):
        sid=row['window_id']
        require(sid in targets and row['recording']==targets[sid]['rec'] and
                row['group_id']==recgroup[targets[sid]['rec']], 'donor metadata')
        donors[sid].append(int(row['i_rank']))
    require(set(donors)==set(pairs), 'donor/pair windows')
    for sid,pp in pairs.items():
        x=targets[sid]; rr=set(donors[sid])
        require(len(rr)==len(donors[sid]) and rr<=natural[sid], 'matched candidate not natural')
        require(len(pp)==x['K']*len(rr) and set(pp)=={(o+1,i) for o in range(x['K']) for i in rr}, 'paired Cartesian product')
        matched_indices(x['o'],x['i'],pp)
    target_count,eligible_count=EXPECTED[model][role]
    require(len(targets)==target_count and len(pairs)==eligible_count, 'registered role window count')
    prep=read_json(Q/'analysis_prepared'/f'prepare_{model}_{role}.json')
    bp=Q/'analysis_prepared'/f'bootstrap_{model}_{role}.npz'
    require(sha(bp)==prep['bootstrap_sha256'], 'old bootstrap hash')
    boot=read_npz(bp); groups=[str(g) for g in boot['groups']]
    require(groups==prep['groups'] and len(groups)==len(set(groups)) and int(prep['B'])==10000, 'bootstrap metadata')
    require(set(recgroup.values())==set(groups), 'complete target group table')
    require(boot['group_draws'].shape==(10000,len(groups)), 'bootstrap shape')
    for rec,group in zip(boot['recordings'],boot['recording_groups']):
        require(recgroup.get(str(rec))==str(group), 'bootstrap recording mapping')
    return targets,recgroup,natural,pairs,groups,boot['group_draws']


def required_inputs():
    paths = {Q/'protocol'/'registration_v11_main_swap.md',Q/'FREEZE.json',G/'G_TABLES_FREEZE.json',
             G/'tables'/'tables_sha256.txt',G/'SHA256SUMS', H/'SHA256SUMS_ALL.txt',
             H/'analysis_code_r2'/'analyze.py',H/'analysis_code_r2'/'hstats.py',
             H/'ledger.json',Q/'LEDGER.json',
             ROOT/'inputs'/'H_CACHE_SOURCE_MANIFEST.json', ROOT/'inputs'/'H_CACHE_COPY_VERIFICATION.json'}
    require(sha(Q/'FREEZE.json')==FREEZE_SHA, 'Q1 freeze hash')
    freeze=read_json(Q/'FREEZE.json')
    for rel,digest in freeze['files'].items():
        require(sha(Q/rel)==digest, 'Q1 frozen file changed: '+rel)
    require(sha(G/'tables'/'tables_sha256.txt')==G_TABLES_SHA, 'G table manifest hash')
    gt=checksum_manifest(G/'tables'/'tables_sha256.txt'); gm=checksum_manifest(G/'SHA256SUMS')
    hm=checksum_manifest(H/'SHA256SUMS_ALL.txt')
    source=read_json(ROOT/'inputs'/'H_CACHE_SOURCE_MANIFEST.json')
    require(len(source)==1866 and read_json(ROOT/'inputs'/'H_CACHE_COPY_VERIFICATION.json')['status']=='PASS', 'cache transfer verification')
    for rel,e in source.items():
        p=ROOT/'inputs'/'h_cache'/rel
        require(p.stat().st_size==e['size'] and sha(p)==e['sha256'], 'cached H source hash '+rel)
        paths.add(p)
    for model in EXPECTED:
        mp=H/'analysis_r2'/f'inputs_sha256_{model}.json'
        require(sha(mp)==MANIFEST_SHA[model], 'H original analysis read-manifest hash')
        paths.update([mp,H/'structure'/f'action_map_{model}.npz',H/'analysis_r2'/f'cells_{model}.csv'])
        rm={e['path']:e['sha256'] for e in read_json(mp)['entries']}
        for rel in [f'structure/action_map_{model}.npz', f'analysis_r2/cells_{model}.csv']:
            require(rel in hm and sha(H/rel)==hm[rel], 'H archived hash '+rel)
        for rel,e in source.items():
            if rel.startswith(model+'/'):
                require(rm['/root/autodl-tmp/data_size_learning_curve_v1/data/'+rel]==e['sha256'], 'source not read by H')
        paths.add(G/'tables'/f'split_{model}.csv')
        for role in ('main','swap'):
            for rel in [f'tables/pairs_{model}_{role}.csv.gz',f'tables/donors_{model}_{role}.csv.gz',f'tables/split_{model}.csv']:
                require(rel in gt and sha(G/rel)==gt[rel], 'G frozen table hash '+rel)
                paths.add(G/rel)
            rel=f'work/scalar_audit_{model}_{role}.csv.gz'
            require(rel in gm and sha(G/rel)==gm[rel], 'scalar archived hash '+rel)
            paths.add(G/rel)
            paths.add(Q/'analysis_prepared'/f'prepare_{model}_{role}.json')
            paths.add(Q/'analysis_prepared'/f'bootstrap_{model}_{role}.npz')
    # Structural validation reads no J/gain values.
    for model in EXPECTED:
        windows=build_structure(model)
        for role in ('main','swap'): role_structure(model,role,windows)
    return sorted(paths)


def prepare():
    require(not (ROOT/'CODE_FREEZE.json').exists() and not (ROOT/'START.json').exists(), 'already frozen/started')
    require((ROOT/'test_output.txt').is_file(), 'run synthetic tests first')
    test=(ROOT/'test_output.txt').read_text(encoding='utf-8')
    require('OK' in test and 'FAILED' not in test and 'ERROR:' not in test, 'synthetic tests not clean')
    paths=required_inputs()
    manifest={'entries':[{'path':str(p.resolve()),'sha256':sha(p),'size':p.stat().st_size} for p in paths],
              'source_definition':'H analysis_code_r2: stored complete.J0 - stored gains.J1; WF minADE uses its own baseline_metrics.minADE - gains.minADE',
              'B':10000,'new_predictor_forwards':0,'remote_writes':0}
    write_json(ROOT/'INPUTS.json',manifest)
    code=[p for p in ROOT.iterdir() if p.suffix in ('.py','.md') or p.name in ('test_output.txt','INPUTS.json')]
    write_json(ROOT/'CODE_FREEZE.json',{'utc':utc(),'new_predictor_forwards':0,
               'files':{p.name:sha(p) for p in sorted(code)},'input_count':len(paths),
               'execution':'local CPU only, original H / G / Q1 directories read-only'})
    print(json.dumps({'status':'FROZEN','inputs':len(paths),'code_freeze_sha256':sha(ROOT/'CODE_FREEZE.json')}))


def verify_frozen():
    f=read_json(ROOT/'CODE_FREEZE.json')
    for rel,h in f['files'].items(): require(sha(ROOT/rel)==h, 'new frozen code changed '+rel)
    inputs=read_json(ROOT/'INPUTS.json')['entries']
    for e in inputs:
        p=Path(e['path'])
        require(p.stat().st_size==e['size'] and sha(p)==e['sha256'], 'input changed '+str(p))
    return len(inputs)


def make_cells(rows,groups,draws,model,role,family,bucket):
    out=[]
    for metric in (['top1'] if model=='SF' else ['top1','minADE6']):
        rr=[r for r in rows if r['metric']==metric]
        quantities= [('H_subset','H_subset'),('H_natural','H_natural'),('H_full','H_full'),
                      ('subset_minus_full','subset_minus_full'),('subset_minus_natural','subset_minus_natural')] if family=='same_budget' else [('H_original','H_original')]
        for weight in ('recording','window'):
            for quantity,key in quantities:
                for unit,den in [('mm','one'),('relative','baseline')]:
                    c=evaluate_cell(rr,key,den,weight,groups,draws)
                    if unit=='mm':
                        for k in ('point','ci_low','ci_high'):
                            if c[k] is not None: c[k]*=1000
                    c.update(model=model,role=role,metric=metric,family=family,bucket=bucket,
                             weighting=weight,quantity=quantity,unit=unit,
                             sum_num_unit='m',sum_den_unit='count' if unit=='mm' else 'm')
                    out.append(c)
            if family=='same_budget':
                c=evaluate_cell(rr,'H_subset','H_full',weight,groups,draws)
                c.update(model=model,role=role,metric=metric,family=family,bucket=bucket,
                         weighting=weight,quantity='subset_over_full',unit='ratio',sum_num_unit='m',sum_den_unit='m')
                out.append(c)
    return out


def run():
    require(not (ROOT/'START.json').exists() and not (ROOT/'results').exists(), 'comparison already started; no rerun')
    n_inputs=verify_frozen()
    write_json(ROOT/'START.json',{'utc':utc(),'pid':os.getpid(),'python':sys.version,'platform':platform.platform(),
               'numpy':np.__version__,'freeze_sha256':sha(ROOT/'CODE_FREEZE.json'),'inputs_verified':n_inputs,'new_forwards':0})
    all_rows=[]; cells=[]; checks=[]
    for model in EXPECTED:
        windows=build_structure(model)
        metrics=['top1'] if model=='SF' else ['top1','minADE6']
        cache={}; max_D_error=0.
        for sid,x in windows.items():
            p=ROOT/'inputs'/'h_cache'/model/sid
            info,gains=read_json(p/'complete.json'),read_npz(p/'gains.npz')
            require(info['scene_id']==sid and info['group']==x['rec'] and int(info['N'])==x['N'] and int(info['actions'])==x['n_H'], 'cache identity '+sid)
            baseline,Dtop=stored_gain(info,gains,'top1')
            require(Dtop.shape==(x['n_H'],), 'gain shape '+sid)
            require(np.asarray(gains['D']).shape==Dtop.shape, 'cached D shape')
            diff=float(np.max(np.abs(np.asarray(gains['D'],dtype=np.float64)-Dtop)))
            require(diff<=1e-12, 'H stored D identity '+sid)
            max_D_error=max(max_D_error,diff)
            cache[sid]={m:stored_gain(info,gains,m) for m in metrics}
        # Reproduce the already published H S statistic, proving value-source identity.
        original=read_rows(H/'analysis_r2'/f'cells_{model}.csv')
        for metric in metrics:
            old=[c for c in original if c['metric']==metric and c['family']=='main' and c['quantity']=='S' and c['unit']=='m']
            require(len(old)==1,'H main S cell lookup')
            reproduced=math.fsum(em(cache[sid][metric][1],x['M_H']) for sid,x in windows.items())/len(windows)
            require(abs(reproduced-float(old[0]['point']))<=1e-12, 'H original S reproduction')
            checks.append(dict(model=model,metric=metric,check='H_main_S_reproduction',difference_m=reproduced-float(old[0]['point']),max_cached_D_difference_m=max_D_error))
        for role in ('main','swap'):
            targets,recgroup,natural,pairs,groups,draws=role_structure(model,role,windows)
            eligible_rows=[]; ineligible_rows=[]
            for sid,x in sorted(targets.items()):
                eligible=sid in pairs
                if eligible:
                    si=matched_indices(x['o'],x['i'],pairs[sid]); M=min(64,len(si))
                    ni=np.flatnonzero(np.isin(x['i']+1,sorted(natural[sid])))
                    require(set(si.tolist())<=set(ni.tolist()) and len(ni)>=M and x['n_H']>=M, 'nested sets/budget '+sid)
                for metric in metrics:
                    baseline,D=cache[sid][metric]
                    row=dict(model=model,role=role,sid=sid,rec=x['rec'],group=recgroup[x['rec']],metric=metric,
                             eligible=eligible,n_H=x['n_H'],M_H=x['M_H'],n_natural=x['K']*len(natural[sid]),
                             n_subset=len(pairs[sid]) if eligible else 0,M_subset=M if eligible else None,
                             baseline=baseline,one=1.,H_original=em(D,x['M_H']))
                    if eligible:
                        row.update(H_subset=em(D[si],M),H_natural=em(D[ni],M),H_full=em(D,M))
                        row['subset_minus_full']=row['H_subset']-row['H_full']
                        row['subset_minus_natural']=row['H_subset']-row['H_natural']
                        eligible_rows.append(row)
                    else: ineligible_rows.append(row)
                    all_rows.append(row)
            cells+=make_cells(eligible_rows,groups,draws,model,role,'same_budget','eligible')
            cells+=make_cells(eligible_rows,groups,draws,model,role,'original_H_budget','eligible')
            cells+=make_cells(ineligible_rows,groups,draws,model,role,'original_H_budget','ineligible')
            print('PART COMPLETE',model,role,'eligible',len(pairs),'ineligible',len(targets)-len(pairs),flush=True)
    verified_after=verify_frozen()
    result_dir=ROOT/'results';result_dir.mkdir()
    write_csv(result_dir/'window_statistics.csv',all_rows)
    write_csv(result_dir/'cells.csv',cells)
    write_json(result_dir/'results.json',dict(cells=cells,checks=checks,source='H stored Jst0-Jst',new_forwards=0,
               same_budget='M_subset=min(64,n_subset), identical across all three sets',
               eligibility_comparison='each role target set, eligible versus ineligible, H original M_H',
               descriptive_only=True,does_not_estimate_unmatched_donor_outcomes=True))
    render_report(cells,result_dir/'REPORT.md')
    write_json(result_dir/'COMPLETE.json',dict(complete=True,utc=utc(),inputs_verified_before=n_inputs,
               inputs_verified_after=verified_after,input_bytes_unchanged=True,new_forwards=0,
               outputs={p.name:sha(p) for p in sorted(result_dir.iterdir()) if p.is_file()}))
    with (ROOT/'SHA256SUMS.txt').open('x',encoding='utf-8') as f:
        for p in sorted(ROOT.rglob('*')):
            if p.is_file() and p.name!='SHA256SUMS.txt': f.write(sha(p)+'  '+p.relative_to(ROOT).as_posix()+'\n')
    print('COMPARISON COMPLETE',str(result_dir/'REPORT.md'),flush=True)


def render_report(cells,p):
    def get(model,role,metric,family,bucket,quantity,unit,weight='recording'):
        found=[c for c in cells if all(c[k]==v for k,v in dict(model=model,role=role,metric=metric,family=family,
               bucket=bucket,quantity=quantity,unit=unit,weighting=weight).items())]
        require(len(found)==1,'report cell lookup');return found[0]
    def fmt(c,scale=1):
        if c['point'] is None:return '未定义'
        v=f"{c['point']*scale:.4g}"
        if c['ci_low'] is None:return v+'（无区间）'
        return v+f" [{c['ci_low']*scale:.4g}, {c['ci_high']*scale:.4g}]"
    text=['# 已登记CPU子集比较（第十一版第7节）','',
          '日期：2026-10-15（Asia/Shanghai）。本机CPU；新增预测器前向0次；旧H、G和组合对照输出只读。',
          '代码、人工数据测试及输入清单先冻结，再计算。两种加权均报告；区间只作描述，沿用每份完整目标组的既有10000次抽样表。',
          '', '三个集合全部使用H原分析实际使用的存盘基线减存盘逐动作J。共同预算M′=min(64,配对子集动作数)，不是各集合各取自己的预算。',
          '', '## 同窗口、同预算（recording等权主口径）','',
          '|份|指标|窗口/recording|H子集 mm / 基线%|H自然集 mm / 基线%|H全部 mm / 基线%|子集−全部 mm [区间]|子集−全部/基线 % [区间]|子集−自然集 mm [区间]|子集−自然集/基线 % [区间]|子集/全部 [区间]|',
          '|---|---|---|---:|---:|---:|---|---|---|---|---|']
    for model in EXPECTED:
        for role in ('main','swap'):
            for metric in (['top1'] if model=='SF' else ['top1','minADE6']):
                f=lambda q,u:get(model,role,metric,'same_budget','eligible',q,u)
                a=f('H_subset','mm')
                means=[f"{f(q,'mm')['point']:.3f} / {100*f(q,'relative')['point']:.3f}%" for q in ('H_subset','H_natural','H_full')]
                vals=[model+' '+role,metric,f"{a['n_windows']}/{a['n_recordings']}",*means,
                      fmt(f('subset_minus_full','mm')),fmt(f('subset_minus_full','relative'),100),
                      fmt(f('subset_minus_natural','mm')),fmt(f('subset_minus_natural','relative'),100),fmt(f('subset_over_full','ratio'))]
                text.append('|'+'|'.join(vals)+'|')
    text+=['','## 合格与不合格窗口（各自H原预算）','',
           '只在各份角色目标窗口内比较。这里各窗口用H原预算M_H=min(64,n_H)，与上一表的M′不同。各桶分别在recording内平均，再按recording等权。',
           '', '|份|指标|窗口类别|窗口/recording|H原预算 headroom mm [区间]|相对同桶基线 % [区间]|',
           '|---|---|---|---|---|---|']
    for model in EXPECTED:
        for role in ('main','swap'):
            for metric in (['top1'] if model=='SF' else ['top1','minADE6']):
                for bucket in ('eligible','ineligible'):
                    a=get(model,role,metric,'original_H_budget',bucket,'H_original','mm')
                    b=get(model,role,metric,'original_H_budget',bucket,'H_original','relative')
                    text.append('|'+ '|'.join([model+' '+role,metric,bucket,f"{a['n_windows']}/{a['n_recordings']}",fmt(a),fmt(b,100)])+'|')
    text+=['','## 解释边界','',
           '- 固定搜索次数时，增加动作集合可能稀释好动作；因此子集/全部大于1并非错误，不可截断到[0,1]。',
           '- 本项仅定位真实侧机会在子集与完整集合中的差别，没有代表性通过门槛；即使相近，也不能外推未匹配候选的供体收益。',
           '- 不作等效、机制归因或可部署收益结论，不改Q2锁定内容。',
           '- cells.csv并列提供窗口等权、全部均值的mm和相对值、差额及比值的描述区间、计数和不可计算抽样数。',
           '- 任一抽样无窗口或分母为0时，该格整段区间不报告；不删除该抽样、不加epsilon。',
           '- 新输入补拷仅读取原H白名单的1866份缓存，共21267108字节；逐文件与H原分析读取清单核对。','']
    with Path(p).open('x',encoding='utf-8') as f:f.write('\n'.join(text))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('command',choices=['prepare','run']);args=ap.parse_args()
    try:
        prepare() if args.command=='prepare' else run()
    except Exception:
        if args.command=='run' and (ROOT/'START.json').exists() and not (ROOT/'STOP_REPORT.json').exists():
            write_json(ROOT/'STOP_REPORT.json',{'utc':utc(),'new_forwards':0,'traceback':traceback.format_exc()})
        raise
