"""Bounds for the mean of the archived 30-frame distances. Local records only."""
import csv, json, hashlib, re
from decimal import Decimal as D, ROUND_FLOOR, ROUND_CEILING, getcontext
from pathlib import Path
getcontext().prec=45
q=Path(__file__).resolve().parent
c=q.parent/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
root=c/'dense_after06/outputs'
byseed=['90797427b72f81ffc84f01157bed3d716072cb9971b658452f10cc9d3d53304a','55c404fe55ba2d0f65a7220a0b1d10a80079c634b7fdb7449b668d24f9ca2615','6d4847e792bc896fbd15a76d249d0996a52ee09057baef09e6bed1a5e55c6e64']
rpins=['f0af7c35fcb2c22522b9d7aa20995a6d7bfd857cd3889ddb374352d97fe4abc7','51ad9c2e770cad212e494d19350f177ea48be128d00dd783ea6c35c9bfe64d59','74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e']
sha=lambda b:hashlib.sha256(b).hexdigest()
cap=D('1.414213562374')
quant=[['seed','file','line','p_or_threshold','value_m_or_gt_count','rank_lo_0','rank_hi_0','omitted_at_least_ge','omitted_at_most_gt']]
tot=[['seed','N','listed','omitted','listed_sum_div_N_mm','listed_lo_div_N','listed_hi_div_N','omitted_lo_div_N','omitted_hi_div_N','all_lo_mm','all_hi_mm','scenario_mean_max_top_lo_mm','scenario_mean_max_top_hi_mm','scenario_mean_max_coordinate_lo_mm','scenario_mean_max_coordinate_hi_mm','sha256_over_csv']]
def ends(x):
    x=D(x)
    if x==0: return D(0),D(0)
    err=D(5).scaleb(x.adjusted()-6)
    return max(D(0),x-err)*1000,(x+err)*1000
def out(x,up):
    return x.quantize(D('0.000000001'),rounding=ROUND_CEILING if up else ROUND_FLOOR)
for i,seed in enumerate(['06','07','08']):
    f=root/('result_'+seed+'.json');raw=f.read_bytes();assert sha(raw)==rpins[i]
    js=json.loads(raw,parse_float=D)
    b=(root/'over_06.csv').read_bytes() if i==0 else (c/'n0_entry/records'/['','cl1278_118_over07','cl1255_over01'][i]).read_bytes().split(b'--- remote output ---\n')[1].split(b'--- end ---')[0]
    assert sha(b)==byseed[i]==js['over_csv_sha256'] and js['exit']==0
    a=js['types']['all']; n=a['rows']; assert n==3299254 and a['other_first_choice_rows']==0
    lo=[];hi=[];rawsum=D(0);mx={};keys=set()
    for w,k,x,y,t,u,z in csv.reader(b.decode().splitlines()[1:]):
        assert t==u and (w,k) not in keys
        keys.add((w,k));l,h=ends(z);lo.append(l);hi.append(h);rawsum+=D(z)*1000
        mx[w]=tuple(map(max,mx.get(w,(D(0),)*4),(l,h,*ends(x))))
    m=n-len(lo)
    assert len(lo)==js['over_rows']==a['over_1e3_rows'] and len(mx)==a['over_1e3_windows']
    lines=raw.decode().splitlines()
    start=next(i for i,s in enumerate(lines) if '"all": {' in s)
    def lineno(k):
        return 1+next(i for i,s in enumerate(lines) if i>start and s.strip().startswith('"'+k+'":'))
    last=D(0);minsum=maxsum=D(0);above=m
    for key,value in a['first_choice_mean30_quantiles_m'].items():
        z=value*1000
        if z>=1: continue
        assert last<z
        r=D(key)*(n-1); l=int(r);h=int(r.to_integral_value(rounding=ROUND_CEILING))
        low=max(0,n-h-sum(e>=z for e in hi))
        high=min(m,n-l-1-sum(e>z for e in lo))
        assert high>=0 and low<=m
        minsum+=(z-last)*low;maxsum+=(z-last)*above
        quant.append([seed,f.name,lineno(key),key,value,l,h,low,high])
        last=z;above=high
    g=a['first_choice_mean30_over']['1e-3'];z=D(1)
    low=max(0,g-sum(e>z for e in hi));high=min(m,g-sum(e>z for e in lo))
    assert 0<=low<=high
    quant.append([seed,f.name,lineno('1e-3'),'>0.001m',g,'','',low,high])
    minsum+=(z-last)*low;maxsum+=(z-last)*above+(cap-z)*high
    den=a['windows']; assert den==5858
    scen=[out((sum((max(v[j],floor) for v in mx.values()),D(0))+(den-len(mx))*floor)/den,j%2) for j,floor in enumerate([D(0),cap,D(0),D(1)])]
    row=[seed,n,len(lo),m,str(rawsum/n)[:15],out(sum(lo)/n,0),out(sum(hi)/n,1),out(minsum/n,0),out(maxsum/n,1),out((sum(lo)+minsum)/n,0),out((sum(hi)+maxsum)/n,1),*scen,sha(b)]
    tot.append(row)
for name,rows in [('INTERVALS_CL1278.tsv',tot),('RANKS_CL1278.tsv',quant)]:
    with (q/name).open('x',encoding='utf8',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
    for r in rows: print(*r)
