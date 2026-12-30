"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C5043": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C5040": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "C5045": [
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C5490": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md",
  "73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1"
 ],
 "C5491": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt",
  "e387d72372f1a942dc56aff6b453ef3683d61ceb821959f9b0d08d32372b68d7"
 ],
 "C5597": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ],
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C7624": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/sources_29n.py",
  "edcd38e438144d83458f475f7231c2fb7b442935125812f9f809c4fbcc4ae4bf"
 ],
 "C7625": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/sources_29n.txt",
  "e9a372efe95df90bb3e71e2a10c01ba3a4ff7c8fb3ca843c50e60a1135b68d7e"
 ],
 "C7686": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.worker.in",
  "ce11cf87c0985ef77e439088229acdad4399fd583d358c15cfe54115d2de1675"
 ],
 "C7687": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.worker.in",
  "78410a407a47b889dfe518be60588171e27e6ec1dfcae5d0630354f0ab3735a6"
 ],
 "C7688": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.worker.in",
  "efc137a256eaeb52a48709c5b3c2bcb09270a46fcf72e15104df056a76383ec4"
 ],
 "C7689": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.worker.in",
  "c10039e286ab34a68fef4442040a24f4295b19d013226ad550c86eedfe378a77"
 ],
 "C7690": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
  "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
 ],
 "C7691": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.bindings.in",
  "f0a663237bb14cf7075ddf753800980e00916a13c69941db3d0c93dd788d676d"
 ],
 "C7692": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
  "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
 ],
 "C7693": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.bindings.in",
  "f7bbdec0053016f6132eda3126f45431288f721fd5dc3b53cc6cf38c3b2f61ee"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/origins_n.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast
    me()
    pair("C7600","C7601")
    pair("C5490","C5491")
    for k in ('C5043','C5045','C5597','C7624','C7625'):raw(k)
    old=lines('C5040')
    def literal(src,key):
        n,=[s for s in ast.parse(src).body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None)==key]
        return ast.literal_eval(n.value)
    code=raw('C4607')
    names=literal(code,'INNER')
    eq('runtime module count and uniqueness',(len(names),len(set(names))),(15,15))
    rel={n:'wfledger/__init__.py' if n=='wfledger' else n.replace('.','/')+'.py' for n in names}
    inner=literal('\n'.join(lines('C5460')[4:-1]),'INNER')
    eq('06 previously sampled aliases',sorted(inner),sorted(names))
    snapshots=[]
    for i,step in enumerate(('01_s06_f3','02_s06_score','03_s07_f3','04_s07_score')):
        seed=step[4:6]
        root='/home/thsxw/cl829_mtr_scoring/site_20261225'
        common=root+'/r3/bundle_s'+seed+'/candidate_01'
        worker=json.loads(raw('C'+str(7686+i)))['UNISSUED_SCRIPT'].splitlines()
        eq(step+' control',worker[2],'cd '+root+'/dev0607_control/'+step)
        eq(step+' software paths',worker[3].split()[1:2],['PYTHONPATH='+common+':/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code'])
        eq(step+' interpreter selection',any(literal(code,'PYTHON') in line for line in worker),True)
        # Only the PC template's fixed software references, never any referenced file.
        fixed=json.loads(raw('C'+str(7690+i)))['fixed']
        eq(step+' bound software root',fixed['bundle'],common)
        start=1696 if i<2 else 1722
        table={}
        for j in range(start,start+25):
            tag,path=old[j-1].split()
            leaf=path.partition('/candidate_01/')[2]
            table[leaf]=(j,tag)
        eq(step+' ordinary references represented',all(r in fixed['members'] and r in table for r in rel.values()),True)
        row={}
        for n,r in rel.items():
            j,h=table[r]
            eq(step+' '+n+' source line '+str(j),fixed['members'][r],h)
            row[n]=[common+'/'+r,h]
        if i==0:eq('06 selection equals 12811 original program table',row==inner,True)
        snapshots.append(row)
        log(step,'manifest declaration at',table['candidate_manifest.json'][0],'no manifest file opened')
    eq('06 two purposes same software',snapshots[0]==snapshots[1],True)
    eq('07 two purposes same software',snapshots[2]==snapshots[3],True)
    log('Names with different declared program bytes. Observed from the two administrative source tables, no expectation of equal seed bindings.')
    for n in names:
        a,b=snapshots[0][n],snapshots[2][n]
        log('member',n,'versions',('same' if a[1]==b[1] else 'different'),'separate deployment paths',a[0]!=b[0])
    log('manifest declaration difference only, no manifest opened',old[1697].split()[0]!=old[1723].split()[0])
    log('07 approved software paths and digest expectations for the unissued request only')
    log('TARGETS',json.dumps(snapshots[2],sort_keys=True,separators=(',',':')))
    me()
    log("RESULT: PASS")
