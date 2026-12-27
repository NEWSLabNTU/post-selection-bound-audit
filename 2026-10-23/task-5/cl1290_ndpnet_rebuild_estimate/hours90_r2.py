"""CPU, offline, three administrative text records only."""
import csv, hashlib, json, re
from datetime import datetime
from pathlib import Path
here=Path(__file__).resolve().parent
data={}
for n,(p,h) in {
 "6": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\7273_10.4.42.243\\stdout.txt",
  "dae225f8b57e86905603c62a8ddb22445edc36cd00213bd3aba40f97a7baeef1"
 ],
 "13": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\cl1118_inputs\\FACTS.tsv",
  "88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579"
 ],
 "15": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\contract_r3\\outputs\\R3_COUNTS_20261211.txt",
  "c8d02eb76e6d9954c567d3f58ced565428a797449ee9d44de61dba4ea69129ed"
 ]
}.items():
    s=(here.parent/p).read_bytes()
    assert hashlib.sha256(s).hexdigest()==h
    data[int(n)]=s.decode('utf-8-sig').splitlines()
t=json.loads(data[6][9].split(' ',1)[1])
observed=[t['cl1072_run1'],t['cl1072_run2'],t['q2'],json.loads(data[6][16].split(' ',1)[1])]
assert all(d['forwards']==899 and d['arm']=='N1_0' for d in observed)
a,b,x,y=[d['wall'] for d in observed]
low=min(x,y)/max(a,b)
high=max(x,y)/min(a,b)
main,n2,subset,curves=[int(re.search(r'\d{6,}',l)[0]) for l in data[15][1:5]]
n1,rem=divmod(subset-2*n2,2)
assert rem==0 and curves==6*n1
rows=[]
def push(group,nh,sec,ref):
    rows.append([group,nh,f'{sec/3600:.5f}',f'{sec/3600*low:.3f}',f'{sec/3600*high:.3f}',ref])
tot=0
for j,r in enumerate(csv.DictReader(data[13],delimiter='\t'),2):
    assert r['exit']=={'20261006':'0','20261007':'0','20261008':'EXIT 0'}[r['seed']] and int(r['rows'])==main
    assert r['marker'].startswith('NDP'+r['seed'][-2:]+'_FORMAL_READBACK_COMPLETE')
    sec=(datetime.fromisoformat(r['exit_mtime'][:19])-datetime.fromisoformat(r['log_birth'][:19])).total_seconds()
    push(r['seed'],main,sec,'FACTS.tsv:'+str(j))
    tot+=sec
assert len(rows)==3
push('MAIN_3',3*main,tot,'FACTS.tsv:2-4')
for title,n in [('R_if_shared',n1),('V',n2),('T2_subset',subset),('T2_curves',curves),('R_increment_if_not_shared',n1)]:
    push('exposure_scenario_3_'+title,3*n,tot*n/main,'R3_COUNTS_20261211.txt:2-5')
for shared in (True,False):
    q=main+(1 if shared else 2)*n1+n2+subset+curves
    push('scenario_incl_main_shared_R_'+str(shared),3*q,tot*q/main,'R3_COUNTS_20261211.txt:2-5')
with (here/'ESTIMATE_CL1290.tsv').open('x',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['scope','actions','old_proxy_hours','strict_low_proxy_h','strict_high_proxy_h','volume_or_duration_source'])
    w.writerows(rows)
    w.writerow(['wall_ratios','899 repeats','source #7273 lines 10,17',low,high,'observed slowdowns, not precision benchmarks'])
    w.writerow(['stress_only_same_899_throughput',3*main,'not additive',min(x,y)*3*main/899/3600,max(x,y)*3*main/899/3600,'#7273:10,17'])
