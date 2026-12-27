from ctx10 import *
import re
s=(D/'resume.sh').read_text()
first=(D/'mount_check.sh').read_text().split('nvidia-smi -i 0')[0]
s=s.replace('before_cl1310','before_nas_restore_cl1310').replace('cl1310_c06','cl1310_nas_c06').replace('RESUME_CL1310 ','RESUME_CL1310_NAS ')
for line in doc('ZI32'):
    m=re.fullmatch(r'([0-9a-f]{64})  (EXIT.txt|run.log|verified_inputs.log)',line)
    if m:
        old=re.search(r'^([0-9a-f]{64})  '+re.escape(m[2])+'$',s,re.M)[1]
        s=s.replace(old,m[1])
s=s.replace('exec 8>>process.lock',first+'exec 8>>process.lock')
s=s.replace('test ! -e before_nas_restore_cl1310','test ! -e before_nas_restore_cl1310\nif tmux has-session -t "=cl1310_c06" 2>/dev/null; then exit 45; fi')
s=s.replace('mkdir -m 700 before_nas_restore_cl1310','grep -Fx "STOP certificate rc=1 2026-12-16T16:51:13+08:00" run.log\nmkdir -m 700 before_nas_restore_cl1310')
s=s.replace('tmux list-panes -t \'=cl1310_nas_c06\'', 'tmux list-panes -t cl1310_nas_c06')
f=D/'continue_after_mount.sh'
with f.open('x',encoding='utf8',newline='\n') as w:w.write(s)
print(sha(f))
import difflib
print(''.join(l for l in difflib.unified_diff((D/'resume.sh').read_text().splitlines(keepends=True),s.splitlines(keepends=True),n=0) if l.startswith('+'))[:2400])
