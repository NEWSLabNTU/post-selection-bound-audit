set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
date -Is
id -u
hostname
uname -m
command -v ssh
ssh -V 2>&1
command -v tmux
sha256sum /usr/bin/ssh /usr/bin/python3 /bin/bash
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub | awk '{print "own_host", $2, $NF}'
if test -r "$HOME/.ssh/known_hosts"; then
 ssh-keygen -F 10.4.42.241 -l -f "$HOME/.ssh/known_hosts" | awk '$1!="#" {print "peer", $2, $3}'
fi
ssh -G -T -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ForwardAgent=no -o ClearAllForwardings=yes -o ControlMaster=no -o ControlPath=none -o PasswordAuthentication=no -o ConnectTimeout=12 thsxw@10.4.42.241 2>/dev/null | awk '$1 ~ /^(hostname|user|port|controlmaster|stricthostkeychecking|forwardagent|batchmode|pubkeyauthentication|updatehostkeys)$/ {print} $1 ~ /^(proxyjump|proxycommand|localcommand|remotecommand)$/ {print $1,"CONFIGURED"}'
CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -I -S -B - <<'PY'
import os,stat,sys
from pathlib import Path
root=Path('/tmp3/thsxw_wf/womd_v1')
print(sys.executable,sys.version.split()[0],root,root.resolve(strict=True)==root,oct(stat.S_IMODE(root.stat().st_mode)),root.stat().st_uid,os.access(root,os.W_OK|os.X_OK))
for x in ['wft_handoff_cl1312_a01','wft_handoff_cl1312_code_a01']:
 print('exists',x,os.path.lexists(root/x))
v=os.statvfs(root)
print('free',v.f_bavail*v.f_frsize,v.f_favail)
PY
if command -v quota >/dev/null; then quota -s 2>/dev/null | awk 'NR<4 {print}' ; else echo 'no quota command'; fi
