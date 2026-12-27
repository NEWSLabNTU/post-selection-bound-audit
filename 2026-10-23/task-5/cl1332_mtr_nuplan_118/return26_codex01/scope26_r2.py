"""Static PC evidence. No research loader. T5 cwd."""
from pathlib import Path
import hashlib, re,json
base=Path(__file__).resolve().parent
root=base.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files="""wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/join22.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/points.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/strata.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/fullpass.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/wording.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/a13_22/a13_r2.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/r2/inpass.py
cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/p7_pc/p7.py
cl1330_keyan10/wf/approval22/addenda/after_host22.py
cl1330_keyan10/wf/approval22/addenda/predictions22.py
cl1330_keyan10/wf/approval22/addenda/exposure_r2.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/a13_22/host13.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/r2/adapter.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/r2/postlabel_analysis.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/choice_r2.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/secondary22/secondary_r2.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/a13_22/chain.py
wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/integration.py
cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22/synthetic_r3.py
cl1328_wf_origin/nuplan_s3_pc22/r3/same_pass.py
cl1330_keyan10/wf/approval22/supplement_pc01/all_pc.py
cl1330_keyan10/wf/approval22/supplement_pc01/all01.txt
cl1330_keyan10/wf/approval22/supplement_pc01/post.py
cl1330_keyan10/wf/approval22/supplement_pc01/link.py
cl1330_keyan10/wf/approval22/supplement_pc01/retain_r2.py
cl1330_keyan10/wf/approval22/supplement_pc01/roundtrip_r3.py
cl1330_keyan10/wf/approval22/supplement_pc01/sections.py
cl1330_keyan10/wf/approval22/supplement_pc01/joint_sections.py
cl1330_keyan10/wf/approval22/supplement_pc01/joint_check.py
cl1330_keyan10/wf/approval22/supplement_pc01/joint_sections01.txt
cl1330_keyan10/wf/approval22/calibration_pc01/integrate.py
cl1330_keyan10/wf/approval22/calibration_pc01/flow.py
cl1330_keyan10/wf/approval22/calibration_pc01/means.py
cl1330_keyan10/wf/approval22/calibration_pc01/flow01.txt
cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/cal2_pc/cal2.py
cl1328_wf_origin/nuplan_donor_pc22/calibration_v1/three.py
cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/cosine7b_pc/cosine4.py
cl1328_wf_origin/nuplan_s3_pc22/r3/delta_r2.py
cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_RETURN_20261226.md
cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt
cl1332_mtr_nuplan_118/return26_codex01/PLAN26.md
cl1332_mtr_nuplan_118/return26_codex01/read26.py
cl1332_mtr_nuplan_118/return26_codex01/records/first.txt
cl958_reviewer_tools_v6/r3/gate_all.py
cl958_reviewer_tools_v6/r3/commit_gate.py
cl958_reviewer_tools_v6/r3/README_v6.md
cl635_skills_release_active/ENVIRONMENT.md""".splitlines()
def match(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def run():
    pins={}
    for row in (root/files[38]).read_text('utf-8-sig').splitlines():
        if ' | sha | ' in row:
            key,_,name,h=row.split(' | ')
            pins[int(key[1:])]=root/name[3:]
    for k,name in enumerate(files,50):pins[k]=root/name
    for k,p in pins.items():
        print('C%02d | sha | T5'%k+'\\'+str(p.relative_to(root))+' | '+sha(p))
    for i in (70,78,80):
        match('fixture source '+str(i),sha(pins[i]),pins[i+1 if i!=80 else 83].read_text('utf-8-sig').splitlines()[2 if i!=80 else 0].split()[-1].lower())
    for i in (66,67,68,70,75,78,80,87):
        expected=re.findall('[a-f0-9]{64}',pins[i].read_text('utf-8-sig'))
        print('source text bindings',i,'within listed sources',[(k,sha(p)) for k,p in pins.items() if 50<=k<=87 and sha(p) in expected])
    rel=pins[1].read_text('utf-8-sig').splitlines()
    logs=pins[12].read_text('utf-8-sig').splitlines()
    trail=pins[15].read_text('utf-8-sig').splitlines()
    for job in ('prod_formal_s08','prod_certificate_s08'):
        src=next(x for x in rel if job+'.json' in x and ' | exec | ' in x)
        expected=re.search('[a-f0-9]{64}',src).group()
        record=next(x for x in logs if x.startswith('RESULT ') and job in x)
        match(job+' result receipt job digest',re.search('"job_sha256": "([a-f0-9]{64})"',record).group(1),expected)
        match(job+' observed complete field','"complete": true' in record,True)
        match(job+' observed no labels field','"labels_read": false' in record,True)
        for label,rows,key,suffix in [('production',logs,'end '+job,' rc 0'),('readback',trail,job+' READBACK_EXIT',' 0')]:
            lines=[s for s in rows if key in s]
            match(job+' '+label+' exits',len(lines),1)
            match(lines[0],lines[0].split(key)[-1],suffix)
    for k,rows in [(12,logs),(15,trail)]:
        for i,x in enumerate(rows,1):
            if re.match('^2026-|^RESULT |^PASS SELFTEST|^SSH_EXIT|^PC_END|^AFTER08_END',x):print(k,i,x)
            elif 'full_compare_r2.py ' in x and x.strip()[:1].isdigit(): print(k,i,'full_compare_r2.py active')
    print('Scoped PC admin names, not a live check')
    for p in sorted(pins[12].parent.glob('*08*.txt')):
        if re.search('after08|08_after|08_full|full08|cause08|compare08|08_cause|08_compare|diag08|08_diag',p.name,re.I) and not re.search('truth|真值|sealed|封存|confirmation|judgement|heldout|留出',p.name,re.I):
            print(p.name)
    print('Codex command scan: manually transcribed unique command heads and script source for this dispatch, not historical transcript or embedded research source strings.')
    cmd='Get-FileHash Get-Content Format-List Select-Object Select-String ForEach-Object Get-ChildItem Where-Object Format-Table apply_patch python -IB -X utf8 read26.py python -IB -X utf8 scope26.py'
    pattern=r'(?im)(?:^|[\s;|])(?:remove-item|move-item|del|rm|rmdir|mv|kill|stop-process|ssh|sudo|wsl|git\s+push)\b|[.](?:remove|unlink|rename|replace|rmdir|system|popen)\('
    for n,t in [('tool record',cmd),('read26',pins[91].read_text('utf-8')),('scope26',Path(__file__).read_text('utf-8'))]:
        print('scan',n,re.findall(pattern,t),'expected []')
    print('not covered: full invocation arguments, later report editing and gate (manual record); commands',cmd)
if __name__=='__main__':
    from contextlib import redirect_stdout
    with (base/'records/scope_r2.txt').open('x',encoding='utf-8') as out,redirect_stdout(out):run()
