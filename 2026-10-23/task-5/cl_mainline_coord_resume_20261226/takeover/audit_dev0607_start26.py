"""PC document audit. Only the listed material and 16 exact PACK leaves. No code from the candidate is run."""
import ast
import hashlib
import json
from pathlib import Path

pins={
 "C01": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C02": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\compose.py",
  "1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"
 ],
 "C03": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\single_check.py",
  "9afff1d72f11113df3bdb10016969ba7128e211a545bb058eb59ce327cbd1867"
 ],
 "C04": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\START_PLAN.md",
  "61d9e097a209b056f53c7cdc59be1936a88883661bb59d503d96069dea7eba44"
 ],
 "C05": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\outer.in",
  "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
 ],
 "C06": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C07": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\02_s06_score.in",
  "3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3"
 ],
 "C08": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\03_s07_f3.in",
  "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
 ],
 "C09": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\04_s07_score.in",
  "9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76"
 ],
 "C10": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\records\\compose01.txt",
  "20ad7f8b9324e7abae5ac413b3955f85786015ec2f57e5fe78d6227a52988f39"
 ],
 "C11": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\records\\single01.txt",
  "546b44f2af523cdf608515d69bc373c9860905ae10f03f8914ab53e31328ad81"
 ],
 "C12": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\records\\mock_start.json",
  "0f53ad53dd9e17bea00ed1fa43c1c663cf63a32038dc9f97539ad940b19b5cf5"
 ],
 "C13": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\PACK.sha256",
  "f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793"
 ],
 "C14": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\candidate_manifest.json",
  "06ba8b10a989ac8b6b627cfbfb9c5b4058e3d365dce281c426b276caac3596cc"
 ],
 "C15": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\candidate_manifest.json",
  "f18456724ebc63acce030785282a577a134416d0d43a15081afb0ca16c83956a"
 ],
 "C16": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
  "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
 ],
 "C17": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt",
  "f92252043ee8ea44327ec746746bf78574607361ad35ad23cbb83619ce826184"
 ],
 "C20": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\HANDOFF_START_RECORD_PC26.md",
  "1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3"
 ],
 "C21": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\CLAIMS_HANDOFF_START_RECORD_PC26.txt",
  "e3633deaee11300427cc4242d811f757d0d0b61db82a9e9b13c9bac4673ed2b1"
 ],
 "C24": [
  "cl1332_mtr_nuplan_118\\exec\\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 "C27": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C33": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C34": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\CLAIMS_HANDOFF_DEV0607_PC26.txt",
  "0f8cad226b756bea421188d90f215e1ea1e3b95aa47574f06a746b55cba7bafc"
 ],
 "C38": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C39": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\6368_10.4.42.241\\stdout.txt",
  "7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec"
 ],
 "C40": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\6419_10.4.42.241\\stdout.txt",
  "4ac0627401ec11e18f475ba10cdc36850fac8c0b415d24bd8a643c4463ea29a9"
 ],
 "C41": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C42": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
 ],
 "C43": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\audit_local.py",
  "6864d7ac6a3f531de76f1b5445901e93b1f1d8c51877b06cc2775f289b30d8d9"
 ],
 "C44": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\records\\audit01.txt",
  "1579c4907504c5980b1269f32568323d1b9062ebfa5e55deeafddb6eff06cda4"
 ]
}
def sha(b):
    return hashlib.sha256(b).hexdigest()

def check(name, got, expected):
    print(name,'observed',got,'expected',expected,flush=True)
    if got!=expected:
        raise ValueError(name)

parts={}
for key,(file,expected) in sorted(pins.items()):
    parts[key]=Path(file).read_bytes()
    check(key,sha(parts[key]),expected)
def lines(key):
    return parts[key].decode('utf-8-sig').splitlines()

# Compare only to independently named files, never open paths copied from the report.
authorized={(str(Path(f)),h) for f,h in pins.values()}
refs=[]
for line in lines('C20'):
    cells=line.split(' | ')
    if len(cells)==4 and cells[1]=='sha':
        id,_,path,digest=cells
        check(id+' report source',path.startswith('T5\\') and (path[3:],digest) in authorized,True)
        refs.append(id)
check('source identifiers',refs,['C%02d'%n for n in range(1,26)])
check('receipt link',lines('C21')[1],'draft sha256 after fill: '+sha(parts['C20']))
check('receipt PASS',lines('C21')[-2:],['flags: 0','RESULT: PASS'])
check('prior receipt link',lines('C17')[1],'draft sha256 after fill: '+sha(parts['C16']))
check('prior receipt success',lines('C17')[-1],'RESULT: PASS')
outer=json.loads(parts['C05'])
probe=outer['UNISSUED_ADAPTER'].encode()
check('probe integrity',sha(probe),outer['decoded_sha256'])
check('probe complete',probe==parts['C01'].rstrip(b'\r\n')+b'\n\nif __name__=="__main__":\n    print(before_entry(*sys.argv[1:5],int(sys.argv[5])))\n',True)
check('probe origin in compose',lines('C10')[2].split()[-1],sha(probe))
tags=('01_s06_f3','02_s06_score','03_s07_f3','04_s07_score')
roles=('request','worker','launch','bindings')
oldhash={n:h for h,n in (x.split('  ') for x in lines('C13'))}
check('old directory exact',len(lines('C13'))==16 and set(oldhash)=={t+'.'+r+'.in' for t in tags for r in roles},True)
for ix,tag in enumerate(tags):
    n=20261006+ix//2
    mode=('f3','score')[ix%2]
    e=json.loads(parts['C%02d'%(6+ix)])
    old={}
    group={}
    for r in roles:
        name=tag+'.'+r+'.in'
        raw=(Path(pins['C13'][0]).parent/'review'/name).read_bytes()
        check(name,sha(raw),oldhash[name])
        group[name]=sha(raw)
        old[r]=json.loads(raw)
    check(tag+' old roots',e['base']==group,True)
    check(tag+' identity',(e['status'],e['step'],e['outer']),('PC_UNISSUED',tag,sha(parts['C05'])))
    q=old['request']['UNISSUED_TEMPLATE']
    b=old['bindings']['fixed']
    table=parts['C14' if n==20261006 else 'C15']
    check(tag+' manifest',(b['manifest'],len(b['members']),b['members']==json.loads(table)),(sha(table),24,True))
    spec=dict(issue='@ISSUE@',step=tag,mode=mode,seed=n,control=q['run_root'],request='@REQUEST_SHA@',
              formal=q['formal'],split='dev',bundle=b['bundle'],manifest=sha(table),members=json.loads(table),
              expected_runtime='@REVIEWED_RUNTIME@')
    check(tag+' control and scope',e['spec_template']==spec and q['split']=='dev' and b['seed']==n,True)
    w=old['worker']['UNISSUED_SCRIPT']
    check(tag+' original launcher',e['launch_template']==old['launch']['UNISSUED_SCRIPT'],True)
    prefix,tail=w.split('set +e\n')
    before,after=e['worker_template'].split('set +e\n')
    check(tag+' byte equality before splice and from invocation through exit',(before.startswith(prefix),tail==after),(True,True))
    call=tail.splitlines()[0]
    runner,arguments=call.split(' '+b['bundle']+'/scoring_entries.py ')
    check(tag+' original purpose',(runner.startswith('ionice '),runner.endswith(' -B'),arguments.split()[0],after.count('/scoring_entries.py ')),(True,True,mode,1))
    check(tag+' original call digest',sha((call+'\n').encode()),e['primary_call_sha256'])
    expected=[
        "printf '%s  start_probe.py\\n%s  start.spec.json\\n' '"+sha(probe)+"' '@SPEC_SHA@' | sha256sum -c --quiet",
        runner+" ./start_probe.py '@SPEC_SHA@' '@ISSUE@' '"+tag+"' '@REQUEST_SHA@' \"$$\" > attempt/start.pin 2> attempt/start.err",
        "read -r seen < attempt/start.pin",
        'test "'+chr(36)+'{#seen}" -eq 64',
        "printf '%s  attempt/START.json\\n' \"$seen\" | sha256sum -c --quiet"]
    check(tag+' only five lines inserted',before==prefix+'\n'.join(expected)+'\n' and prefix.startswith('set -eu\n'),True)
    check(tag+' worker markers',tuple(e['worker_template'].count(m) for m in ('@ISSUE@','@REQUEST_SHA@','@SPEC_SHA@')),(1,3,2))
    check(tag+' launch markers',tuple(e['launch_template'].count(m) for m in ('@REQUEST_SHA@','@WORKER_SHA@')),(1,1))
rows=lines('C11')
check('comparison lines',len(rows[:-1]),27)
for i,line in enumerate(rows[:-1],1):
    a,b=line.split(' observed ',1)[1].split(' expected ')
    check('fixture comparison %d'%i,ast.literal_eval(a)==ast.literal_eval(b) if i==23 else a==b,True)
for num,value in [(22,('saved',1)),(24,('member:scoring_entries.py',0)),(25,('scope',0)),(26,('readback',0)),(27,('no_write',0))]:
    check('entry marker %d'%num,ast.literal_eval(rows[num-1].split(' observed ')[1].split(' expected ')[0]),value)
m=json.loads(parts['C12'])
check('limited mock identity',(m['issue'],m['mode'],m['runtime']['host'],len(m['members'])),('MOCK_A','fixture','mock',2))
check('fixture disposition',rows[-1],'PASS startup evidence only; no entry or site')
print('PASS PC evidence only. No issuance, deployment, runtime test or authorization.')
