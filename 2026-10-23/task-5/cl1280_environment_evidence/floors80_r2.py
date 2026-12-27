"""Offline extraction, only recorded evidence listed below. Run from the T5 root."""
import csv, json, math, re, hashlib, datetime as dt
from pathlib import Path
out=Path(__file__).resolve().parent
evidence={
 "22": [
  "cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\records\\START_CHAIN_RECORDER_241.txt",
  "edd9342d11dbbcc335491b520d87e647d46713632e531e13faae54ed57fe87e8"
 ],
 "23": [
  "cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\records\\READ_FINAL_S07_241.txt",
  "db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967"
 ],
 "36": [
  "wayformer_posttraining_ports\\policy31\\cl1134_xhost\\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md",
  "2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501"
 ],
 "51": [
  "cl1278_cross_environment_review\\METRICS_CL1278_r2.tsv",
  "64e2012441e28d595bb3f5e4dc4fec426c3e550e3cb76fd1d94136ef865b7c44"
 ],
 "52": [
  "cl1278_cross_environment_review\\INTERVALS_CL1278.tsv",
  "5c138a6d9ed67959f271bb093525f0070df0bb64a150c03eef52436f8c71352d"
 ],
 "54": [
  "cl1279_ndpnet_version\\S0_CL1279.tsv",
  "75126f8ef6546bf53ac9fc90f877455cf7727ee4a942d166c999095c31a3c0ef"
 ],
 "66": [
  "cl829_mtr_formal_training_entry\\exec\\cl1266_mtr139_highest\\summary.tsv",
  "e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da"
 ],
 "75": [
  "cl1280_environment_evidence\\R_V_CL1280.tsv",
  "139b2da1b3da5a3afd49a1e34d14614422c036d34f68354827cdf8004863fdc0"
 ],
 "77": [
  "cl1280_environment_evidence\\means80_241.out",
  "eca50f58bbfcbe6711c7f90f3a784dcc61dcb37d58eb66fc6b21143924d5a5c7"
 ],
 "78": [
  "cl1280_environment_evidence\\means80_241.json",
  "5d65104a7159e26b9fcd81ec8f396dbb0e34db0da9b4a651d8f23eab9e475b2e"
 ],
 "79": [
  "cl1280_environment_evidence\\means80_139.out",
  "6a310bd5cd9b389140b5380ca087fb9f21fa1f8aab706b7f222b43e79eaec35a"
 ],
 "80": [
  "cl1280_environment_evidence\\means80_139.json",
  "f45295522f0dc29fe0b3135700e164157323a0fb6318284e72dc85ffe065e218"
 ],
 "85": [
  "cl1005_multi_object_autobot_dev\\womd_port\\cl1135_prelaunch\\launch\\fetched\\ev\\PROCESS.txt",
  "5b7c57752c81f01a820442cfa83b3fa566e4442cca8aa08fcb26a6c5e6552460"
 ],
 "88": [
  "cl1005_multi_object_autobot_dev\\womd_port\\cl1135_prelaunch\\launch\\fetched\\run\\EVENTS.jsonl",
  "5a1eb315ea5bb85d8bd017a82ae12738d261f05fa36225538fc99ae3c96acde2"
 ]
}
def read(i):
    p,h=evidence[str(i)]
    b=Path(p).read_bytes()
    if hashlib.sha256(b).hexdigest()!=h: raise ValueError(p)
    return b.decode("utf-8-sig")
def lines(i): return read(i).splitlines()
def obj(i): return json.loads(read(i))
def tsv(i): return list(csv.DictReader(lines(i),delimiter="\t"))
def export(name,columns,data):
    with (out/name).open("x", encoding="utf-8", newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(columns.split())
        w.writerows(data)
metrics=lines(51)
def m(n):return metrics[n-1].split('\t')[3]
eff='W4 '+m(5)+' / W2 '+m(6)+' joint only'
NA='NA'
rows=[]
def add(model,s,contrast,A,W,kind,context,effect,src):
    rows.append([model,s,contrast,A,W,kind,context,effect,src])
for i,z in enumerate(tsv(75)):
    s=z['seed'][-2:]
    assert int(z['V_identical_windows'])==int(z['V_windows'])==5858
    add('AutoBot WOMD',s,'V vs F',0,0,'exact by identity',z['V_actions']+' actions',eff,'C75:'+str(2+i)+' C14-16 V C51:5-6')
    add('AutoBot WOMD',s,'R vs S0',NA,NA,'only component peak',z['R_peak_mm']+' mm; flips '+z['R_top_changes'],eff,'C75:'+str(2+i)+' C51:5-6')
for i,s in enumerate(['06','07','08']):
    if i<2:
        v=json.JSONDecoder().raw_decode('\n'.join(lines(22)[55:]))[0] if i==0 else json.loads(lines(23)[28].split(' ',1)[1])
        assert v['V']=={'windows':5858,'rows':3150786} and 'V' in v['gates']
        cite=['C22:55-87','C23:7,29'][i]
        add('Wayformer WOMD',s,'V vs F',0,0,'exact by identity',str(v['V']['rows'])+' actions',NA,cite+' C64:219')
        add('Wayformer WOMD',s,'R vs S0',NA,NA,'only component peak',str(v['R']['max_abs_xy_m']*1000)+' mm',NA,cite)
    else:add('Wayformer WOMD',s,'R/V',NA,NA,'terminal absent here','not filled from other seeds',NA,'C24:73-83')
    add('Wayformer nuPlan',s,'142 vs 243 subset',NA,NA,'only component peak',m((14,16,17)[i])+' mm',NA,'C36:22,26-28 C51:'+str([14,16,17][i]))
    add('Wayformer nuPlan',s,'243 repeat subset',0,0,'exact by identity','31 windows, separate from holdout',NA,'C36:6,22,26-28')
for ix in (77,79):
    assert obj(ix+1)['rc']==0 and obj(ix+1)['stdout']==evidence[str(ix)][1]
    for n,r in enumerate(tsv(ix),2):
        add('MTR WOMD',r['seed'],'F'+r['F']+' vs C'+r['C'],r['action_mean_mm'],r['window_mean_max_mm'],'measured medium',r['windows']+' windows; top/order/set '+ '/'.join(r[u] for u in ('winner_changes','ordered_changes','set_changes')),NA,f'C{ix}:{n} C83:107-120')
for n,r in enumerate(tsv(66),2):
    if r['seed']=='both' and r['group']=='all':add('MTR WOMD','07+08',r['pair'],NA,NA,'64-way peak only',r['gt1000um']+' over 1mm; winner changes '+r['flips'],NA,f'C66:{n}')
for n,r in enumerate(tsv(54),2):
    s=r['seed'][-2:]
    add('NDPNet WOMD',s,'243 S0 replay vs original',r['action_avg_top_mm'],r['window_avg_max_top_mm'],'measured subset','8 S0 only; peak component '+r['max_xy30_mm']+' mm',NA,f'C54:{n}')
    add('NDPNet WOMD',s,'243 S0 x2 / other host',NA,NA,'only component peaks',m(27+(n-2)*3)+' mm',NA,f'C51:{27+(n-2)*3}')
for n,d in enumerate(tsv(52),2):
    assert int(m(35+(n-2)*2))==3150786
    add('DenseTNT WOMD',d['seed'],'118 V vs 118 F',0,0,'exact by identity','without O',NA,'C89:15 C51:'+str(35+(n-2)*2))
    add('DenseTNT WOMD',d['seed'],'118 vs 133','..'.join([d['all_lo_mm'],d['all_hi_mm']]),'..'.join([d['scenario_mean_max_top_lo_mm'],d['scenario_mean_max_top_hi_mm']]),'bounded, not point estimates','including O',NA,'C52:'+str(n)+' C53')
ex=lines(85)[0]
ev=[(n,json.loads(l)) for n,l in enumerate(lines(88),1) if n in (8,9,31)]
print('parent',ex.split()[0],ex.split()[3])
print('child',[(n,x['event'],x['pid'],x.get('returncode')) for n,x in ev])
for i,l in enumerate(metrics,1):
    if i>=25:print(i,l[:44])
export('FLOORS_CL1280.tsv','model seed comparison action_mean_mm mean_over_windows_of_max_action_mm evidence separate_metric effect_mm source',rows)
