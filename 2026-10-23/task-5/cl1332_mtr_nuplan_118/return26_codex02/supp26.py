from pathlib import Path
import hashlib, re
from contextlib import redirect_stdout
base=Path(__file__).resolve().parent
out=base/'records'
out.mkdir(exist_ok=True)
root=base.parents[1]
note=root/'cl_mainline_coord_resume_20261226/takeover/NOTE_NUPLAN_RETURN_TEST_20261226.md'
claim=root/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_NOTE_NUPLAN_RETURN_TEST_20261226.txt'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def main():
    check('claims',sha(claim),'d2e5c8b6c2536f3e7c51f4d966d62225ce0424679c5adad50eb2a0863381bb53')
    check('note',sha(note),'579e04861116879bfa28db60f7eafb802d2dfc699d9495287a21f8a8b328a283')
    rows=claim.read_text(encoding='utf-8-sig').splitlines()
    check('filled',rows[1],'draft sha256 after fill: '+sha(note))
    check('end',rows[-1],'RESULT: PASS')
    files={}
    for row in note.read_text(encoding='utf-8-sig').splitlines():
        if ' | sha | ' in row:
            k,_,s,h=row.split(' | ')
            files[k]=root/s[3:]
            check(k+' '+s,sha(files[k]),h)
    test=files['C05'].read_text('utf-8-sig').splitlines()
    check('test L19',test[18],"end=load(D/'after_host22.py','"+sha(files['C04'])+"')")
    print('modes L8',test[7])
    for i,t in enumerate(files['C04'].read_text('utf-8-sig').splitlines(),1):
        if 7<=i<=17:print('implementation',i,t)
    admin=root/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
    print('nonrecursive administrative names *08*.txt after/full/compare/diag/cause or time >= 14, no research file content')
    for p in sorted(admin.glob('*08*.txt')):
        if re.search('truth|真值|sealed|封存|confirmation|judgement|heldout|留出',p.name,re.I):continue
        if re.search('after08|08_after|08_full|full08|08_cause|compare08|08_compare|08_diag|08.*26(1[4-9]|2[0-3])',p.name,re.I):print(p.name)
    for line in files['C06'].read_text('utf-8-sig').splitlines():
        if line.startswith(('C12 | sha |','C15 | sha |')):
            k,_,s,h=line.split(' | ')
            p=root/s[3:]
            check(k+' '+s,sha(p),h)
            for i,t in enumerate(p.read_text('utf-8-sig').splitlines(),1):
                if t.startswith(('2026-','SSH_EXIT','PC_END')):print(i,t)
                if t.strip()[:1].isdigit() and 'full_compare_r2.py ' in t:print(i,'full_compare_r2.py')
    commands='Get-FileHash Format-List Get-Content Get-ChildItem Where-Object Select-Object apply_patch python -IB -X utf8 supp26.py'
    print('Codex supplement transcript command heads, manual extraction',commands)
    print('destructive heads',re.findall(r'(?i)\b(?:rm|mv|del|rmdir|kill|sudo|ssh|remove-item|move-item|stop-process|wsl)\b',commands),'expected []')
with (out/'supp26.txt').open('x',encoding='utf-8') as dest,redirect_stdout(dest):main()
