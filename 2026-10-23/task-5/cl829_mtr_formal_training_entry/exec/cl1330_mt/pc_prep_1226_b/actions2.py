# Supersedes unexecuted actions.py before first run. say() takes positional arguments only; identical scope.
from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
# Codex current dispatch only. Manual extraction of visible call families plus all actual check bodies.
base=root/'cl131_post_seed2_tools/phase_b/ssh_log/12681_10.4.42.241'
wire=(home/'admin241.sh').read_bytes()
ck('request.txt Windows line endings only',(base/'request.txt').read_bytes().replace(b'\r\n',b'\n')==wire,True)
actions=['functions.exec JS store/load/text + tools.exec_command/tools.apply_patch Add File',
'PowerShell Get-Content Select-String Show-Numbered Get-ChildItem Get-Date Get-FileHash Set-Location Select-Object Where-Object ForEach-Object',
'python -IB local check scripts, ssh_log.py --script admin241.sh once, log 12681',
'planned final Get-Content and Get-FileHash records']
say('Source: current Codex dispatch through note r3; visible call names manually grouped, no raw transcript scan. No prior sessions. Active scripts below. Bound wrapper separately pinned, not executed again.')
say('\n'.join(actions))
pattern=re.compile(r'(?i)\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|scp|rsync|kill|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|reboot)\b|git\s+(?:push|reset|clean)|\bos\.replace\b|\.open\([\'"](?:w|a)')
for x in ['zero.py','bindings.py','note.py','admin241.sh','send241.py','kit.py','evidence.py','actions2.py']:
    f=home/x
    txt=f.read_text('utf8')
    if f==src:txt=txt.split('pattern=re.compile')[0]
    say('tool',x,sha(f.read_bytes()))
    say('matches expected [] observed',pattern.findall(txt))
say('call names expected [] observed',pattern.findall('\n'.join(actions)))
say('PREMISES 1. dispatch+claims and access r3+claims, records/zero.txt, note.txt, bindings.txt lines 1-28, including the 15 local pins and 4 claims. No new access by the other role.')
say('PREMISES 2. #12681 only. ssh_log.py original local command and host times recorded in send241.txt. Server 14:29:41-46 +0800. No other host. Log fields below.')
for x in ['request.txt','stdout.txt','stderr.txt','meta.json']:
    b=(base/x).read_bytes()
    say(base/x,'line range',('1-'+str(len(b.splitlines()))) if b else 'empty',sha(b))
say('PREMISES 3. candidate C37 + 81 filenames/hashes and watch helpers in kit.txt, C73/74, C38, code/ledger41 and downstream. Missing on site in #12681 lstat: code, watch, spare, RELEASE, parent.txt, root. No listing of signed. No fresh ledger measurements.')
say('PREMISES 4. administrative historical refs and planned duty: records/evidence.txt, watch r4 L39-41,75-97. Existing complete per-w byte baseline unconfirmed. Name inventory in kit.txt limited to first_read_* in this task.')
say('BACKGROUND local task: prior pc_sync_1226_a scanner source, public deliveries and old packing/placement, transfer and dress scripts, t01 views only aggregate evidence, no original ledger or raw scientific inputs. User approval minute relayed, formal approval bytes not checked.')
say('TOOLS local scripts and records created exclusively. Bound original SSH wrapper saved request/streams/meta, appended index as designed. No deployment or remote writes. No independent validation of uninterrupted future attendance.')
say('evidence.txt',sha((rec/'evidence.txt').read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
