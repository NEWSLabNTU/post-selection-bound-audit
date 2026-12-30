"""P06 29A, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[1]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C3034": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
  "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
 ],
 "C3035": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt",
  "f92252043ee8ea44327ec746746bf78574607361ad35ad23cbb83619ce826184"
 ],
 "C3036": [
  "cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md",
  "048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"
 ],
 "C3037": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt",
  "3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad"
 ],
 "C3052": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_START_PC_20261226.md",
  "e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2"
 ],
 "C3053": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt",
  "1534850cb3af4445b549c6ed2325cfa55dc78bd28e4433e10b445a2a7e494b16"
 ],
 "C3748": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C3749": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/CLAIMS_HANDOFF_DEV0607_PC26.txt",
  "0f8cad226b756bea421188d90f215e1ea1e3b95aa47574f06a746b55cba7bafc"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/locate29_r2.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    for d,c in [('C3034','C3035'),('C3036','C3037'),('C3052','C3053'),('C3748','C3749')]:
        for i,l in enumerate(pair(d,c),1):
            if l.startswith(chr(96)*3+'claims'):break
            if not l.strip() or re.search(r'\.h5|[\\/](home|tmp|mnt|records|ssh_log)|受限路径|留出|[a-f0-9]{52}',l,re.I):continue
            if re.search('启动|预检|F3|日志|签字|已收|核收|原岗|步骤',l):
                log(d,i,l[:370])
    for f in (P/'prestart_admin_1228',P/'exec/prestart_admin_1228',D/'prestart_admin_1228',D/'start_evidence_pc01',D):
        log('location',f.relative_to(T).as_posix(),f.is_dir(),'local delivery pointer only')
        if not f.is_dir(): continue
        for obj in sorted(f.iterdir(),key=lambda x:x.name):
            if obj.suffix.lower() in ('.md','.py','.sh','.diff') or obj.name.startswith('CLAIMS_') or obj.name in ('records','out','approved','templates'):
                log('entry',obj.name)
    me()
    log('Four historical pairs. No linked files opened. Direct PC names under assigned preparation paths only.')
print('P06 location references')
