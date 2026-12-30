"""Own Codex-visible 28I command scan. No walking, new experiments or old rechecks."""
import ast
import hashlib
from pathlib import Path
import re
here=Path(__file__).resolve().parent
raw=(here/'records/operations_i.txt').read_text('utf8')
table=(here/'records/premises_i.tsv').read_text('utf8').splitlines()
print('Coverage: 28I Codex-visible commands, first five helper definitions factored once, embedded source payloads represented by files. This does not cover tool internals or hidden history.')
hazard=re.compile(r'(?i)(?:^|[;&|{}\s])(?:rm|mv|del|move|rd|rmdir|remove-item|move-item|clear-content|set-content|out-file|copy-item|ssh|scp|rsync|sftp|curl|wget|invoke-webrequest|invoke-restmethod)(?=\s|$)|(?:\.(?:Delete|Move|Unlink|Replace)\()|(?<!\d)>[> ]')
unsafe=[]
display=[]
for i,line in enumerate(raw.splitlines(),1):
    hits=hazard.findall(line)
    for found in hits:
        if (found=='.Replace(' and line.startswith('6 Select-String -LiteralPath') and
                line.count('.Replace(')==1 and '$_.Line.Replace(' in line):
            display.append(('display-only string replacement',i))
        else:
            unsafe.append(('command',i,found))
print('display operations observed=',display,'expected=one on line 11')
if display!=[('display-only string replacement',11)]:unsafe.append('display-count')
print('transcribed shell commands observed=',len(raw.splitlines())-5,'expected=32')
print('role / assertion / file / scope')
for row in table:
    print(row)
    role,n,f,why=row.split('\t')
    if role=='工具':continue
    if f.startswith('cl'):
        if f in ('cl1330_keyan10/t1/DECISION_T1_r4.md','cl1324_keyan10/AB_COORD24.txt'):
            # Administrative addenda; only document digests, no research inputs.
            print('addendum',f,'observed-file=',(here.parents[1]/f).is_file(),'expected=True')
        continue
    if f.endswith('.py'):
        tree=ast.parse((here/f).read_bytes())
        for item in ast.walk(tree):
            if not isinstance(item,ast.Call):continue
            verb=getattr(item.func,'attr',getattr(item.func,'id',''))
            if verb in ('unlink','remove','rename','replace','rmdir','rmtree','move','connect',
                        'write_text','write_bytes','system','Popen','exec','eval','kill','terminate'):
                unsafe.append(('call',f,item.lineno,verb))
            if verb=='open':
                mode=ast.literal_eval(item.args[0])
                if mode not in ('rb','xb'):unsafe.append(('open',f,item.lineno,mode))
print('mock activity is a fixed-name expansion from proof_i and spend_i, no directory search. Individual observations remain in functional.post.')
def emit(domain,index,files):
    for f in files:
        print('前提','2','mock/lab_'+domain+'/DenseTNT-T3-'+str(index)+'/'+f,'exclusive-create / read',sep='\t')
for name in ('first','second','third'):
    print('前提','2','mock/lab_independent/'+name,'exclusive-create / read',sep='\t')
for j in range(3):
    emit('independent',j,['intent','entered','arm0','arm1','arm2','arm3','return','outer','accepted'])
print('前提','2','mock/lab_orphan/DenseTNT-T3-0','mkdir; no entry expected',sep='\t')
for m in ('cross_seed','wrong_head','missing','cross_arm','members','summary','late','exit7'):
    names=['intent','entered','arm0','arm1','arm3','outer','hold']
    if m!='missing':names.append('arm2')
    if m!='exit7':names.append('return')
    if m=='late':names.append('late')
    emit(m,0,names)
print('Manual after cutoff: exclusive-create operations and premises, audit_i.py (unrun text), operations_i.py (executed), plan, audit.pre/post, document, gate.post, original gate adjacent receipt. Only ordinary hashes and pinpoint readback. No absent required file asserted.')
print('unexplained operations observed=',unsafe,'expected=[]')
if unsafe or len(raw.splitlines())!=37:raise SystemExit(1)
