"""28J document-only edges. No target named inside a job, page or claim is opened."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "ord7": [
  "cl1332_mtr_nuplan_118/DISPATCH_MTR_NUPLAN_118_20261222.md",
  "ed96ae0291a6681f58e78781a91dbd07da1d7a81389f86472d855b480113ede4"
 ],
 "ord8": [
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md",
  "eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"
 ],
 "start7": [
  "cl1332_mtr_nuplan_118/exec/s07_r1/start/START_PROD_S07.sh",
  "b18328bc2761e65f540808e9c827f5069ec402b6ea6bbc4d53b6b7b794e646a4"
 ],
 "job8F": [
  "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_formal_s08.json",
  "2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f"
 ],
 "job8C": [
  "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_certificate_s08.json",
  "511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c"
 ],
 "page": [
  "cl1332_mtr_nuplan_118/exec/PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md",
  "32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"
 ],
 "ledger7": [
  "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/resource07/ledger_4090_s07_pc.py",
  "9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79"
 ],
 "buildercheck": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/check_all.py",
  "4591beac75a586009c691f1d4b783a63479a6c1f93d5947dd87d4b98c7e6a16d"
 ],
 "ev": [
  "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
  "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"
 ],
 "build": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md",
  "cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab"
 ],
 "r3": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/ledger_4090_r3.py",
  "b98bcae8e26bd6cac6a4e3076601a4f3018590922f564bde8ed3f058c2f87865"
 ],
 "row": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/noise_rows.py",
  "2c032be31edcaffa6e386410259c72f14bc9f76b9d5771ace5a989d0b3fa9475"
 ],
 "judge": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/judge_noise.py",
  "2b872892cc1c9f166e88c541109ee996b2b51f761f01dfe346aef523f1dd7ef1"
 ],
 "jobs": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/tools/make_noise_jobs.py",
  "0c90c12b0ea963bc5689b813534e9f519944db1fb7d107d91952fea6666b30d0"
 ],
 "deploy": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/tools/make_deploy_118.py",
  "5e632f522454ba189726c44dd3efd8158f39aa7f5cda28a7f7c3fb0d1222a87d"
 ],
 "build3": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/tools/build_r3.py",
  "8c81da332122aef0df9bf969d994416ae3c1579ee4d0f36bacac00a616574cf5"
 ],
 "previous": [
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py",
  "0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9"
 ]
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def core(j):return sha(json.dumps({k:v for k,v in j.items() if k!='release'},sort_keys=True,separators=(',',':')).encode())
with (W/'records/trace_j.txt').open('x',encoding='utf-8') as f:
    def log(*a):print(*a,file=f,flush=True)
    def eq(k,x,y):
        log(k,'observed',x,'expected',y)
        if x!=y:raise SystemExit(k)
    def selfpin():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    selfpin()
    catalogue={}
    for k,(rel,h) in pins.items():
        b=(T/rel).read_bytes()
        eq(k,sha(b),h)
        catalogue[k]=b.decode('utf-8-sig').splitlines()
    def claim(k,c):
        return next((t for t in catalogue[k] if t.startswith(c+' | ')),'')
    def hashes(t):
        return set(re.findall(r'(?<![a-f0-9])[a-f0-9]{64}(?![a-f0-9])',t))
    def field(k,j,t):
        eq(k+' '+str(j)+' '+t,t in catalogue[k][j-1],True)
    field('ord7',46,'07 两份生产作业')
    field('ord8',11,'两份作业')
    field('start7',147,'ledger_4090_s07_pc.py supervise')
    field('ledger7',65,"('ledger', 'originals', 'future')")
    field('r3',66,"'future', 'noise'")
    field('r3',71,"job['zero'] or job['selection'] != 'all'")
    field('row',40,'occupied * candidates')
    field('judge',17,'_s06')
    field('jobs',13,'_s06')
    field('build',33,'WINDOWS.jsonl')
    field('buildercheck',21,'windows_jsonl_sha256')
    docs=catalogue['start7']
    def block(j):
        marker="<<'EOF_"+str(j)+"'"
        begin=next(i for i,s in enumerate(docs) if marker in s)+1
        end=docs.index('EOF_'+str(j),begin)
        return ('\n'.join(docs[begin:end])+'\n').encode()
    jobs={}
    for k,j,code in (('7F',2,'C24'),('7C',1,'C25')):
        data=block(j)
        eq('start07 embedded '+k+' matches '+code,sha(data) in hashes(claim('ord7',code)),True)
        job=json.loads(data)
        rel=json.loads(block(j+2))
        log('07 release '+k,'schema/seed/core/signed dispatch observed',
            [rel.get('schema')=='cl829-mtr-ledger-release-v1',rel.get('seed')==job['seed'],
             rel.get('job_core_sha256')==core(job),rel.get('release_doc_sha256')==pins['ord7'][1]],
             'expected for direct order binding [True, True, True, True], descriptive comparison only')
        jobs[k]=job
    for k,c in [('8F','C02'),('8C','C03')]:
        eq('08 production '+k+' matches '+c,pins['job'+k][1] in hashes(claim('ord8',c)),True)
        jobs[k]=json.loads('\n'.join(catalogue['job'+k]))
    build=claim('build','C11')
    refs=hashes(build)
    log('Build L33 C11 claim kind',build.split(' | ')[1:2],'has one explicit reference digest',len(refs)==1)
    log('The following rows compare administrative references only; missing direct link is not proof of different data.')
    refjob=jobs['7F']
    for k,j in jobs.items():
        eq(k+' declared seed/ledger/purpose/packing',(j.get('seed'),j.get('kind'),j.get('purpose'),j.get('packing')),
           (20261000+int(k[0]),'ledger','production',{'F':'formal','C':'certificate'}[k[1]]))
        x=j.get('windows_jsonl_sha256')
        log(k,'fields selection=all/order=natural/no noise settings observed',
            [j.get('selection')=='all',j.get('order')=='natural',not set(j)&{'method','zero','amplitude_index'}],
            'expected for ordinary main [True, True, True]')
        log(k,'C11 direct match, build-name/prefix, same manifest,total,producer as 07 formal observed',
            [bool(x and x in refs), 'build_dev_inputs.py 5287d048' in j.get('input_producer',''),
             bool(x and x==refjob.get('windows_jsonl_sha256')),j.get('windows_total')==refjob.get('windows_total'),
             j.get('input_producer')==refjob.get('input_producer')],'expected if directly bound [True, True, True, True, True]')
        log(k,'explicit document reference lines containing job list digest in build, page',
            {q:[i for i,s in enumerate(catalogue[q],1) if x and x in s] for q in ('build','page')})
    for i,s in enumerate(catalogue['page'],1):
        if s.startswith(chr(96)*3+'claims'):break
        tags=[t for t in ('正式账','证书账','核对','查因','生产','噪声','只读','尚未','交接','清单','双卡','仅限','不含') if t in s]
        if tags:log('page administrative scope',i,','.join(tags))
    for i,s in enumerate(catalogue['page'],1):
        m=re.match(r'^(C\d+) \| (?:sha|exec) \| T5\\(.+?\.py) \| ([a-f0-9]{64})$',s)
        if m and m.group(2).startswith('cl1332_mtr_nuplan_118') and not re.search('(?i)log|unsafe|reject|lock|private|seal|held|refus',s):
            log('page public source',i,m.group(1),m.group(2).replace(chr(92),'/'),m.group(3))
    log('No execution/reclassification, no per-window content, no data hashes or identifiers in this projection.')
    selfpin()
print('28J ordinary sources, two dispatch edges, four job declarations')
