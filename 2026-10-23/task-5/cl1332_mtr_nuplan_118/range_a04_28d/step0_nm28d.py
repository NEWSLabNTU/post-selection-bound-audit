"""28D NM. Adjacent receipts and public program names only. No code imports from the project."""
import sys,hashlib,contextlib,traceback,re,json
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[1]
pair=["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt","cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md"]
pins=["5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3","d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"]
roots=[
 "cl1332_mtr_nuplan_118",
 "cl1332_mtr_nuplan_118/exec",
 "cl1332_mtr_nuplan_118/exec/score_gates",
 "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01",
 "cl829_mtr_formal_training_entry/exec",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212",
 "cl829_mtr_formal_training_entry/exec/mtr_policy31_20261212",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools",
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools",
 "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222"
]
def eq(k,v,e):
    print(k, 'observed',v,'expected',e,flush=True)
    if v!=e:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def local(p,h,role):
    b=p.read_bytes()
    eq(role+' '+p.name,sha(b),h)
    return b.decode('utf-8-sig').splitlines()
def verify_receipt(tag,rows,pin):
    eq(tag+' end',rows[-1],'RESULT: PASS')
    eq(tag+' filled',rows[1],'draft sha256 after fill: '+pin)
def main():
    c,m=[T/n for n in pair]
    eq('adjacent',c.parent==m.parent and c.is_file(),True)
    verify_receipt('28D',local(c,pins[0],'receipt'),pins[1])
    order=local(m,pins[1],'order')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    eq('plan',sha((W/'PLAN_NM28D.txt').read_bytes()),sys.argv[2])
    refs={a[0]:a[2:] for a in (l.split(' | ') for l in order) if len(a)==4 and a[1]=='sha'}
    eq('header total',len(refs),30)
    claimed=["C13","C27","C172","C203","C204","C570","C571","C572","C1800"]
    out={}
    for k in claimed:
        n,h=refs[k]
        out[k]=local(T/n[3:],h,k)
    for a,b in [('C203','C204'),('C570','C571')]:
        verify_receipt(b,out[b],refs[a][1])
    for row in out['C27']:
        name,h=row.split()
        local(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h,'07')
    eq('owner delegation',any('01a2b0bf-f980-7873-aa98-d3d18493af92' in x for x in out['C13']),True)
    eq('NM 28D:16','MTR nuPlan 118 原岗沿 NM' in order[15],True)
    eq('NM origins',all(s in out['C203'][7] for s in ['cl1332_mtr_nuplan_118','cl829_mtr_formal_training_entry/exec']),True)
    ans=json.loads('\n'.join(out['C572']))['reply']['content'][0]['text'].strip().splitlines()
    first=json.loads(ans[1])[0]
    eq('A04 current',first['answer'],'同意，含对象数分组并代转')
    eq('A04 scope','限 WOMD 与 nuPlan 开发集，只用锚点及以前的获准输入，只交汇总' in first['question'],True)
    print('C570:22-35,43-47 historic definitions only, scope by C572. NM only. Other references not opened:',','.join(sorted(set(refs)-set(claimed))))
    print('Expected non-recursive NM public source name index only. No program executed. No logs, records or datasets inspected.')
    for d in roots:
        p=T/d
        print('DIR',d)
        if not p.is_dir() or p.is_symlink() or getattr(p,'is_junction',lambda:False)():
            print('Not a local source folder');continue
        files=[]
        for f in sorted(p.iterdir(),key=lambda v:v.name):
            n=f.name
            if re.search('privat|protected|held|hold|truth|label|seal|stop|refus|reject|archive|womd|mtr139|site241|wayformer|bkp|backup|^wf|^ho[0-9]|_ho|^old|cache|_prod_data|^out|^recor|^log|^raw|^data|^input|sensitiv|supp01|real_|score_saved|recovery|resume|^ssh|^env',n,re.I):continue
            if f.suffix.lower()=='.py' and not f.is_symlink():files.append(n)
            if d in (roots[6],roots[7],roots[8],roots[1]) and n in ('tools','src','scripts','code','pkg','common','payload','port','features','policy','programs','parts','model','build','providers','adapters','lib','modules','rules','base','source','new','spec','site118','bin','v2','remote') and not f.is_symlink():files.append(n+'/')
        print(' '.join(files))
    eq('post',sha(Path(__file__).read_bytes()),sys.argv[1])
if __name__=='__main__':
    with (W/'records/step0_nm28d.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
