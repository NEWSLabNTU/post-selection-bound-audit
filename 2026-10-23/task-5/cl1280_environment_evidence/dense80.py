"""Offline extraction, only recorded evidence listed below. Run from the T5 root."""
import csv, json, math, re, hashlib, datetime as dt
from pathlib import Path
out=Path(__file__).resolve().parent
evidence={
 "7": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_main118\\code\\main_job.sh",
  "0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a"
 ],
 "8": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\n0_ledger_r4.py",
  "b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461"
 ],
 "21": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1153_export\\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md",
  "9dcb0763d658c5a4a63307c3e3beb246a169df354c95dd75384c293f2e849994"
 ],
 "22": [
  "cl436_womd_reader_implementation\\k31_cl1027\\cl1157_arrival\\REPORT_CL1157_r2.md",
  "6695066d91b873a535f7210133ee09c7b0877014ffa626a10e61ba041337902d"
 ],
 "23": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1274_118_baseline01",
  "1ee41f7b8a66c0d4f19a71eafcd89736a16b3d9a793bca3feda3080152b9981e"
 ],
 "24": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1274_118_read03",
  "95c36de58a6d5f6bf26da8456d792d9b7dbda96993723acca0b613ac1c4ce1f5"
 ],
 "29": [
  "cl1274_118_priority\\GT1M_CL1274.tsv",
  "5b0d52269c6a22d09eded0ebad3f26ad36d7890ab3ab458acd7018b7af9dbde8"
 ],
 "32": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\code\\compare_main_133.py",
  "6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334"
 ],
 "44": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1274_118_read01",
  "4c2a792872c5bd88acfb9b61cea0b4ef96cb4c21aa6340809fb68c8a93356e29"
 ],
 "48": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\INVENTORY_06.csv",
  "c9cad9aedd4f9ad8313085ace9a708230434ae3a9b4e855f43b4a3c202320d43"
 ],
 "49": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\INVENTORY_07.csv",
  "adc38b2e0d5ca4db70aacc0609f9487f2b160c8bd50938e28eb1af93fd92387e"
 ],
 "50": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\INVENTORY_08.csv",
  "cf7a9fec9ba2b1b39c801f7d35a04697043f8291ec7cc4ed5ec31d8fa7ec131b"
 ],
 "51": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_main118\\code\\check_main.py",
  "3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463"
 ],
 "57": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\result_06.json",
  "f0af7c35fcb2c22522b9d7aa20995a6d7bfd857cd3889ddb374352d97fe4abc7"
 ],
 "58": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\result_07.json",
  "51ad9c2e770cad212e494d19350f177ea48be128d00dd783ea6c35c9bfe64d59"
 ],
 "59": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\result_08.json",
  "74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e"
 ],
 "63": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\inv06_20261214212612",
  "058ec3d2cf69be84e5111c2b6f94f33724d39b4f6537a994c09731ae6f5e628c"
 ],
 "64": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\inv07_20261214222512",
  "844f5a4b69c3df7481157889a8ea1b700047bf07b249194a032f8d25ba22015a"
 ],
 "65": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\inv08_20261215024120",
  "2cb84590c8f8af44c966eaa1f7c89f79d813bffdc942943b39d09a25d04b7563"
 ],
 "66": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1175_armed_main_03",
  "0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02"
 ],
 "67": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\codex118_20261215024109",
  "0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28"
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
from collections import Counter
from datetime import datetime
from decimal import Decimal
rows=[]
summary=[]
for i in range(3):
    o=obj(57+i)
    seed=str(o['seed'])
    checks=read(63+i)
    entries=list(csv.DictReader(lines(48+i)))
    assert len(entries)==len(o['shards'])==12 and not o['bad'] and o['exit']==0
    seen=Counter()
    for j,(r,m) in enumerate(zip(entries,re.finditer(r'(?ms)^\{\n.+?^\}',checks))):
        a=json.loads(m[0])
        start=checks.count('\n',0,m.start())+1
        end=checks.count('\n',0,m.end())+1
        assert a['script_sha256']==evidence['51'][1] and not any(a[x] for x in ['keys_failed','identity_failed','values_failed','s0_not_equal','exit'])
        assert seed==str(a['seed']) and seed+'_'+o['shards'][j]+'_' in a['run']
        assert (r['path'],int(r['file_bytes']),r['file_sha256'])==(a['run']+'/main_0.sqlite',a['file_bytes'],a['file_sha256'])
        assert a['s0_bitwise_equal']==a['windows']==a['by_type']['S0'] and sum(a['by_type'].values())==a['rows']
        seen.update(a['by_type'])
        rows.append([seed,o['shards'][j],a['windows'],a['rows'],a['file_bytes'],a['file_sha256'],a['rows_sha256'],a['script_sha256'],f'C{63+i}:{start}-{end} C{48+i}:{j+2}'])
    assert sum(seen.values())==o['rows'] and all(seen[t]==o['types'][t]['rows'] for t in ['S0','D','O','R'])
    summary.append([seed,len(entries),*map(seen.get,('S0','D','R','O')),o['rows'],o['over_rows'],o['types']['all']['other_first_choice_rows'],sum(int(x['file_bytes']) for x in entries),o['rows']*2933,o['rows']*6*30*2*8,f'C{57+i}:2-19,types.all C{63+i}:7-{end}'])
assert len(rows)==36
def when(n,word):return datetime.fromisoformat(next(l for l in lines(n) if word in l).split()[0])
dt1=when(66,'JOB_START ');dt2=when(67,'JOB_END lanes')
duration=(dt2-dt1).total_seconds()
large=Counter((r['shard'],r['ordinal0']) for r in tsv(29) if Decimal(r['mean30_m_from_csv'])>1)
timing=[['118-xy30-start',dt1.isoformat(),'C66:17'],['118-xy30-done',dt2.isoformat(),'C67:17-20'],['seconds',duration,'C66:17 C67:17'],['estimate_two_cards_h',duration*2/3600,'2*seconds/3600, excludes extra writes'],['R9_three_B',sum(a[10] for a in summary),'2933*rows, C32:29 C21:20'],['extra_60_B',sum(a[11] for a in summary),'6*30*2*8*rows'],['transfer_and_accept_min',(1345+988+614+80)/60,'C21:40-43 C22:15 C04:11, non-overlap estimate']]
print(summary,timing,large)
export("DENSE_CL1280_SHARDS.tsv","seed shard windows actions file_bytes file_sha256 rows_sha256 checker_sha256 evidence",rows)
export("DENSE_CL1280_SEEDS.tsv","seed shards S0 D R O actions over_rows winner_changes file_bytes R9_bytes extra_xy60_bytes evidence",summary)
export("DENSE_CL1280_COST.tsv","quantity value evidence",timing)
export("DENSE_CL1280_OVER_1M.tsv","shard ordinal0 count source",[[s,w,c,'C29:2-19'] for (s,w),c in sorted(large.items())])
