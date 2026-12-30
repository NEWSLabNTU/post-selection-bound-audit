"""NM administrative index only. No recursion. No scientific program imports."""
from pathlib import Path
import sys,re,contextlib,traceback,hashlib,json
W=Path(__file__).resolve().parent
T=W.parents[1]
E=T/'cl829_mtr_formal_training_entry/exec'
M=T/'cl1332_mtr_nuplan_118'
sha=lambda b:hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,"observed",x,"expected",y,flush=True)
    if x!=y:raise ValueError(k)
def head(p):
    print('catalog',p.relative_to(T),'expected public names only, no descent')
    for f in sorted(p.iterdir(),key=lambda q:q.name):
        n=f.name
        if re.search('hold|held|protect|sealed|private|label|truth|reject|sensitive|testdata|refus|backup|secret|old|unseal|archive|womd|site241|wayformer|^wf|_ho|^ho[0-9]',n,re.I):continue
        if f.is_symlink() or getattr(f,'is_junction',lambda:False)():continue
        if f.is_dir():
            if re.search('noise|robust|aux|118|ledger|eval|prod|mtr|nuplan|^exec$|gate|report|dev0|retest',n,re.I):print('dir',n)
        elif re.search(r'\.(md|py)$',n,re.I) and re.search('noise|aux|robust|retest|ledger|eval|prod|report|guide|handoff|readme|dev0|nuplan|index',n,re.I):print('public name',n)
def main():
    refs=["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt","cl_mainline_coord_resume_20261226/takeover/ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md","cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","cl_mainline_coord_resume_20261226/takeover/records/owner_aux_matrix28.json"],["07e029c1c37a874dc38e6870f77377f180153b5b509731c28062e78ef1d8a389","9a54bd49a04d012526c36e33b6114721ef1e7b29d10de4c9ce230d22b0f045c7","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c","1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b"]
    cp,mp,op,ap=[T/p for p in refs[0]]
    eq('adjacent receipt',cp.is_file() and cp.parent==mp.parent,True)
    receipt=cp.read_bytes()
    eq('CLAIMS',sha(receipt),refs[1][0])
    lines=receipt.decode('utf-8-sig').splitlines()
    eq('terminal',lines[-1],'RESULT: PASS')
    eq('dispatch',sha(mp.read_bytes()),refs[1][1])
    eq('fill',lines[1],'draft sha256 after fill: '+refs[1][1])
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    eq('plan',sha((W/'PLAN_NM.txt').read_bytes()),sys.argv[2])
    eq('delegation',sha(op.read_bytes()),refs[1][2])
    eq('question',sha(ap.read_bytes()),refs[1][3])
    eq('assignment','01a2b0bf-f980-7873-aa98-d3d18493af92' in op.read_text('utf8'),True)
    eq('matrix',json.loads(ap.read_bytes())['message'],'01a2ba70-318a-73c0-ba7f-b333b81d6c13')
    claims={l.split(' | ')[0]:l.split(' | ')[2:] for l in mp.read_text('utf8').splitlines() if re.match(r'^C\d+ \| sha \| ',l)}
    eq('bound',len(claims),12)
    select=['C13','C27','C163','C164','C172','C191','C194','C1800']
    public={}
    for k in select:
        name,h=claims[k]
        p=T/name[3:]
        data=p.read_bytes()
        eq(k+' '+str(p.relative_to(T)),sha(data),h)
        public[k]=data.decode('utf-8-sig').splitlines()
    for l in public['C27']:
        name,h=l.split()
        eq('07 '+name,sha((Path('C:/Users/12254/.codex/skills')/name/'SKILL.md').read_bytes()),h)
    eq('C164',public['C164'][-1],'RESULT: PASS')
    eq('C163',public['C164'][1],'draft sha256 after fill: '+claims['C163'][1])
    print("Not opened C111 cross-team, C195 C197 NW, C202 aggregate locator outside the two trees. Only the NM order and its receipt identify them.")
    for k in ['C191','C194']:
        print(k,'public section titles and administrative topic positions only')
        for i,l in enumerate(public[k],1):
            if l.startswith('~~~') or l.startswith('~~~'.replace('~',chr(96))):break
            tags=re.findall(r'噪声|噪音|noise|扰动|重测|正式|证书|双账|两账|主账|生产|前向|读数|评分|查因|验收|交付|后续|未做|未跑|未开|未读|未启|不含|不覆盖|不含在|本次仅|尚未|不做',l,re.I)
            if tags or l.startswith('#'):print(i,'heading' if l.startswith('#') else 'text',','.join(tags))
    for p in (M,M/'exec',E):head(p)
    eq('post',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('PC NM authority and local admin index only.')
if __name__=='__main__':
    with (W/'records/nm_start.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
