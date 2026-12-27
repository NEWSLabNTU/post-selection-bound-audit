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
cd /tmp3/thsxw_wf/womd_v1
sha256sum configs/application_womd-s20261008-v1.json configs/womd-s20261008-v1-application-corrected.json
ls -1 train/womd-s20261008-v1/runs/f41ce3af9768476eb73998c11e868ab3 | grep 'run_end' || echo NO_END
tail -n 2 /home/thsxw/cl1203_wf_gpu1/*.log
