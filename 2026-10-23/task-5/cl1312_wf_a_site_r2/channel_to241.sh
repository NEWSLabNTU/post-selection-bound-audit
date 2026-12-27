set -eu
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -I -B - <<'PY'
import ssl,sys,importlib.util
print(ssl.OPENSSL_VERSION,ssl.HAS_TLSv1_3)
if importlib.util.find_spec("cryptography"):
 import cryptography
 print('cryptography',cryptography.__version__)
else:print('no python cryptography')
PY
rc=0
/usr/bin/ssh -T -n -o ConnectTimeout=9 -o ConnectionAttempts=1 -o BatchMode=yes -o PreferredAuthentications=publickey -o PasswordAuthentication=no -o ForwardAgent=no -o ControlMaster=no -o ControlPath=none -o ClearAllForwardings=yes -o StrictHostKeyChecking=yes -o HostKeyAlgorithms=ssh-ed25519 -o UpdateHostKeys=no -o "KnownHostsCommand=/usr/bin/echo 10.4.42.241 ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIF+uQC1ws+P1P8dT9vgwXRLMtd1wFRgayIPSu8tvfVwu" thsxw@10.4.42.241 'id -un; hostname; date -Is' || rc=$?
echo "direct_ssh_identity_rc=$rc"
