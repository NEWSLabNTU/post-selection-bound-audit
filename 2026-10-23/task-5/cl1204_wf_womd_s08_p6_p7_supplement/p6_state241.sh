set -eu
date -Is
hostname
tmux list-sessions -F '#{session_name} #{session_attached}' || :
/usr/bin/python3 -I -S -B - <<'PY'
import os,re
for d in os.listdir('/proc'):
 if not d.isdigit() or int(d) in [os.getpid(),os.getppid()]:continue
 p='/proc/'+d
 try:
  if os.stat(p).st_uid!=os.getuid():continue
  cmd=open(p+'/cmdline','rb').read().replace(b'\x00',b' ').decode(errors='replace')
  hits=set(re.findall('wf_p[67]_cl1020|p6_s0[78]|wfp[67]|WOMD08_142|make_p6|P1_TERMINAL|poll_warm08|womd-s20261008|wf_gpu1',cmd,re.I))
  if hits:print('MATCH',d,open(p+'/comm').read().strip(),sorted(hits))
 except OSError:pass
print('PROC_END')
PY
cd /mnt/evo/thsxw/womd_eval
df -B1 wf_p6_cl1020 /home/thsxw
ls -1 wf_p6_cl1020
for f in wf_p6_cl1020/s08 wf_p6_cl1020/s08/MANIFEST.json wf_p7_cl1020/waiter_s07_later/EXIT.json wf_p7_cl1020/waiter_s08_later /home/thsxw/wf_p7_cl1020/sets;do if test -e "$f";then echo PRESENT "$f";else echo ABSENT "$f";fi;done
ls -1 wf_p7_cl1020 | grep -E 's08|S08|cl1204' || echo NO_08_CONTROL
