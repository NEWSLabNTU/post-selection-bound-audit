nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
umask 077
cd /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
p="$PWD/known_hosts_241_cl1169"
host=10.4.42.241
key='ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIF+uQC1ws+P1P8dT9vgwXRLMtd1wFRgayIPSu8tvfVwu'
expected='SHA256:VbNtGgPHejm9HI23Eso75wYpexqQh5m6hvj1izW1cW8'
observed=$(printf '%s\n' "$key" | ssh-keygen -E sha256 -lf - | awk '{print $2}')
echo "PUBLIC_KEY expected $expected observed $observed"
test "$observed" = "$expected"
test ! -e "$p" && test ! -L "$p" || exit 38
test "$(df -B1 --output=avail . | tail -1)" -ge 100000000000
set -C
printf '%s %s\n' "$host" "$key" > "$p"
sha256sum "$p"
ssh-keygen -E sha256 -lf "$p"
echo 'Expect matching host public key, then passwordless true exit 0 if account is set up'
set +e
ssh -o BatchMode=yes -o UserKnownHostsFile="$p" -o GlobalKnownHostsFile=/dev/null -o HostKeyAlgorithms=ssh-ed25519 -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ClearAllForwardings=yes -o ForwardAgent=no -o ForwardX11=no -o ConnectTimeout=15 -o ConnectionAttempts=1 -o NumberOfPasswordPrompts=0 thsxw@10.4.42.241 true </dev/null
rc=$?
echo DIRECT_AUTH_EXIT "$rc"
date -Is
exit "$rc"
CL1169_SCRIPT
