"""catalog_identifiability_v1: catalog / metadata counts only (CPU, read-only). No DB, no labels, no results.
Sealed groups: only IDs and catalog metadata (log name, date, vehicle, city) are used."""
import sys
sys.dont_write_bytecode=True
import json,hashlib,csv
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
BASE=Path('/root/autodl-tmp');OUT=BASE/'catalog_identifiability_v1';A=BASE/'data_expansion_audit_v1';READ={}
def rd(p):
    p=str(p);assert not p.lower().endswith('.db');b=Path(p).read_bytes();READ[p]=hashlib.sha256(b).hexdigest();return b
def J(p):return json.loads(rd(p).decode('utf-8-sig'))
day=lambda g:g[:10]+'|'+g.split('_veh-')[1];veh=lambda g:g.split('_veh-')[1];date=lambda g:g[:10]
def q(x):
    x=np.asarray(x);return dict(n=len(x),min=int(x.min()),P25=float(np.quantile(x,.25)),median=float(np.median(x)),mean=round(float(x.mean()),2),P75=float(np.quantile(x,.75)),max=int(x.max())) if len(x) else dict(n=0)
def main():
    assert not OUT.exists();OUT.mkdir()
    CITIES=['boston','pittsburgh','singapore','vegas_1'];cat={c:J(A/'archive_catalogs'/f'{c}.json') for c in CITIES}
    part=J(A/'NEW_DATA_PARTITION.json');usage=J(A/'usage_sources.json');prov=J(A/'model_provenance.json');mini=J(BASE/'local_source_scope_audit_v3/OFFICIAL_MINI_CATALOG.json');plan=J(BASE/'data_size_learning_curve_v1/plan.json')
    for n in ['PROTOCOL.md','audit_partition.py','数据清单与扩量报告.md','recording_ledger.csv','inventory_usage_audit.json']:rd(A/n)
    rd(BASE/'pilot_variance_v1/PROTOCOL.md');rd(BASE/'power_capacity_audit_v1/检验力与容量核验.md')
    dev=set(part['development_groups']);sealed=set(part['sealed_confirmation_groups']);assert len(dev)==80 and len(sealed)==20 and dev==set(plan['groups'])
    forb=set(part['all_existing_groups_excluded']);fdays=set(part['all_existing_vehicle_days_excluded'])
    known=set(prov['mini_training_assets_v1/exclusions.json']['known_mini_parents']);official_mini=set(mini['recordings']);assert len(known)==52 and known==official_mini
    scopes={k:set(v['groups']) for k,v in usage.items()}
    G={};shards=defaultdict(list)
    for c in CITIES:
        for r in cat[c]['rows']:
            assert r['vehicle_day']==day(r['group']);G.setdefault(r['group'],c);assert G[r['group']]==c;shards[r['group']].append(r)
    R={}
    # ---- 1 pool
    pool=[]
    for c in CITIES+['合计']:
        gs=[g for g in G if c=='合计' or G[g]==c];cand=[g for g in gs if g not in forb and day(g) not in fdays];sel=[g for g in gs if g in dev|sealed];seld={day(g) for g in sel}
        rem_out=[g for g in cand if day(g) not in seld];rem_in=[g for g in cand if day(g) in seld and g not in dev|sealed]
        pool.append(dict(city=c,catalog_shards=sum(len(shards[g]) for g in gs),catalog_recordings=len(gs),catalog_vehicle_days=len({day(g) for g in gs}),
            excluded_recording_level=len([g for g in gs if g in forb]),excluded_only_by_vehicle_day=len([g for g in gs if g not in forb and day(g) in fdays]),
            candidate_recordings=len(cand),candidate_vehicle_days=len({day(g) for g in cand}),selected_recordings=len(sel),
            remaining_vehicle_days_unused=len({day(g) for g in rem_out}),remaining_recordings_in_unused_vehicle_days=len(rem_out),remaining_recordings_same_day_as_selected=len(rem_in),remaining_recordings_total=len(rem_out)+len(rem_in)))
    R['pool']=pool;R['catalog_sources']={c:dict(url=cat[c]['url'],archive_bytes=cat[c]['archive_bytes'],ETag=cat[c]['ETag'],shards=len(cat[c]['rows']),recordings=cat[c]['recordings']) for c in CITIES}
    R['historical_scopes']={k:len(v) for k,v in scopes.items()};R['forbidden_recordings']=len(forb);R['forbidden_vehicle_days']=len(fdays);R['forbidden_recordings_present_in_catalogs']=len(forb&set(G))
    # ---- 3 cluster structure
    hundred=sorted(dev|sealed);vd=Counter(day(g) for g in hundred);R['cluster']=dict(recordings=len(hundred),vehicle_days=len(vd),max_recordings_per_vehicle_day=max(vd.values()),dev_sealed_shared_vehicle_days=len({day(g) for g in dev}&{day(g) for g in sealed}),all_in_catalog=all(g in G for g in hundred))
    vrows=[]
    for setname,S in [('开发',dev),('封存',sealed)]:
        for v in sorted({veh(g) for g in S},key=int):
            gs=[g for g in S if veh(g)==v];vrows.append(dict(partition=setname,vehicle=v,recordings=len(gs),distinct_dates=len({date(g) for g in gs}),cities='、'.join(f'{c}×{n}' for c,n in sorted(Counter(G[g] for g in gs).items()))))
    R['vehicle_rows']=vrows;R['vehicles_shared_dev_sealed']=sorted({veh(g) for g in dev}&{veh(g) for g in sealed},key=int)
    # ---- 4 same-day feasibility
    devdays={day(g):g for g in dev};sealdays={day(g) for g in sealed};minidays={day(g) for g in known};histdays={day(g) for g in forb};steps=[]
    S0=[g for g in G if day(g) in devdays and g not in dev];steps.append(('与开发 recording 同 vehicle-day 的其他 recordings（目录内）',len(S0),len({day(g) for g in S0})))
    S1=[g for g in S0 if day(g) not in sealdays];steps.append(('排除封存组的 vehicle-day',len(S1),len({day(g) for g in S1})))
    res={}
    for lvl in ['recording','vehicle-day']:
        a=[g for g in S1 if (g not in known if lvl=='recording' else day(g) not in minidays)];b=[g for g in a if (g not in forb if lvl=='recording' else day(g) not in histdays)]
        res[lvl]=(a,b);steps.append((f'排除 nuPlan-mini 52（{lvl} 层级）',len(a),len({day(g) for g in a})));steps.append((f'再排除全部已知历史使用范围（{lvl} 层级）',len(b),len({day(g) for g in b})))
    R['same_day_steps']=[dict(step=s,recordings=n,vehicle_days=d) for s,n,d in steps]
    final=res['vehicle-day'][1];assert set(final)==set(res['recording'][1]);per=Counter(day(g) for g in final);extra=[per.get(d,0) for d in devdays]
    R['same_day_final']=dict(recordings=len(final),vehicle_days_with_extra=len(per),dev_vehicle_days_without_extra=extra.count(0),per_vehicle_day_all80=q(extra),per_vehicle_day_with_extra=q([v for v in extra if v]),histogram={lab:sum(lo<=v<=hi for v in extra) for lab,lo,hi in [('0',0,0),('1',1,1),('2',2,2),('3-5',3,5),('6-10',6,10),('11+',11,10**6)]},
        by_city={c:dict(recordings=len([g for g in final if G[g]==c]),vehicle_days=len({day(g) for g in final if G[g]==c})) for c in CITIES},shards=sum(len(shards[g]) for g in final),
        bytes_all_shards=sum(r['bytes'] for g in final for r in shards[g]),compressed_all_shards=sum(r['compressed_bytes'] for g in final for r in shards[g]),bytes_mean_one_shard=sum(np.mean([r['bytes'] for r in shards[g]]) for g in final),compressed_mean_one_shard=sum(np.mean([r['compressed_bytes'] for r in shards[g]]) for g in final))
    with (OUT/'same_day_recordings.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['development_recording','vehicle_day','city','extra_recording','extra_shards']);[w.writerow([devdays[day(g)],day(g),G[g],g,len(shards[g])]) for g in sorted(final)]
    # remaining pool bytes
    cand=[g for g in G if g not in forb and day(g) not in fdays and g not in dev|sealed]
    R['remaining_pool_bytes']=dict(recordings=len(cand),shards=sum(len(shards[g]) for g in cand),bytes_all_shards=sum(r['bytes'] for g in cand for r in shards[g]),compressed_all_shards=sum(r['compressed_bytes'] for g in cand for r in shards[g]),bytes_mean_one_shard=sum(np.mean([r['bytes'] for r in shards[g]]) for g in cand),compressed_mean_one_shard=sum(np.mean([r['compressed_bytes'] for r in shards[g]]) for g in cand))
    R['measured_100']=dict(compressed=part['compressed_bytes'],uncompressed=part['uncompressed_bytes'])
    # ---- 5 windows per development recording
    wc=Counter(x['group'] for x in plan['queue']);vals=[wc[g] for g in sorted(dev)];R['windows_per_recording']=dict(q(vals),total=sum(vals),histogram={lab:sum(lo<=v<=hi for v in vals) for lab,lo,hi in [('4-5',4,5),('6-9',6,9),('10-14',10,14),('15-19',15,19),('20',20,20)]},by_city={c:dict(recordings=len([g for g in dev if G[g]==c]),windows=sum(wc[g] for g in dev if G[g]==c)) for c in CITIES})
    with (OUT/'windows_per_recording.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['recording','city','windows']);[w.writerow([g,G[g],wc[g]]) for g in sorted(dev)]
    (OUT/'counts.json').write_text(json.dumps(R,ensure_ascii=False,indent=1,default=float),encoding='utf-8')
    with (OUT/'files_read.csv').open('w',encoding='utf-8') as f:
        f.write('path,sha256\n');[f.write(f'{p},{h}\n') for p,h in sorted(READ.items())]
    print(json.dumps(R,ensure_ascii=False,default=float))
if __name__=='__main__':main()
