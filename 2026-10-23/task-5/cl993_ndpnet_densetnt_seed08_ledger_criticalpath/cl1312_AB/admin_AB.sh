nvidia-smi --query-gpu=index,uuid,utilization.gpu --format=csv,noheader
set -eu
date -Is
hostname
id -un
test "$(id -un)" = thsxw
local_ip=$(printf '%s\n' "$SSH_CONNECTION" | awk '{print $3}')
case "$local_ip" in
  10.2.15.118) peer=10.4.42.241; root=/home/thsxw; py=/home/thsxw/cl820/cl823/venv/bin/python ;;
  10.4.42.241) peer=10.2.15.118; root=/home/thsxw/womd_recv_v1; py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python ;;
  *) echo WRONG_SITE; exit 1 ;;
esac
printf 'ADMIN_LOCAL %s TARGET %s\n' "$local_ip" "$peer"
# Routing table selection only. No packets, listener or peer login.
if command -v ip >/dev/null; then
  if out=$(ip -4 route get "$peer" 2>/dev/null); then
    printf '%s\n' "$out" | awk 'NR==1 {for(i=1;i<NF;i++) if($i=="src") print "ROUTE_LOCAL",$((i+1))}'
  else echo ROUTE_UNCONFIRMED; fi
else echo ROUTE_TOOL_ABSENT; fi
# Peer-specific public host lookup only. Suppress all key material.
if command -v ssh-keygen >/dev/null; then
  if ssh-keygen -F "$peer" >/dev/null 2>&1; then echo LOCAL_PUBLIC_PEER_RECORD; else echo NO_CONFIRMED_PUBLIC_PEER_RECORD; fi
fi
if command -v quota >/dev/null; then quota -l -s 2>/dev/null || echo QUOTA_UNCONFIRMED; else echo NO_QUOTA_TOOL; fi
df -B1 "$root"; df -i "$root"; stat -fc 'block=%S' "$root"
if test "$local_ip" = 10.2.15.118; then
  df -B1 /mnt/renegade/thsxw; df -i /mnt/renegade/thsxw
else
  p=$root/densetnt_b_cl1308
  if test -e "$p" || test -L "$p"; then echo DEST_OCCUPIED; else echo DEST_ABSENT; fi
  if test -w "$root" && test -x "$root" && test -O "$root"; then echo PARENT_WRITABLE_OWNED; else echo PARENT_UNCONFIRMED; fi
fi
for x in /usr/bin/python3 "$py"; do
  if test -x "$x"; then
    "$x" -I -B - <<'PY'
import os,sys,ssl,importlib.util
print('RUNTIME',sys.executable,sys.version.split()[0],ssl.OPENSSL_VERSION,'TLS13',ssl.HAS_TLSv1_3,'memfd',hasattr(os,'memfd_create'))
for k in ('cryptography','numpy'):
    print('MODULE',k,'available' if importlib.util.find_spec(k) is not None else 'not_found')
PY
  else echo RUNTIME_ABSENT "$x"; fi
done
date -Is
