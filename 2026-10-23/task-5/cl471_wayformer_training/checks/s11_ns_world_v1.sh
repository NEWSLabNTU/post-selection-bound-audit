#!/usr/bin/env bash
# CL528 rehearsals: build the isolated root.  Only called by s11_ns_run_v1.sh, as pid 1 of the new namespace (it reaps the orphans).
# Reads named files only; walks no directory.
H=$1
OUT=$2
DRIVER=$3
shift 3
[ "$$" = 1 ] || { echo "not pid 1 of a new namespace: refusing"; exit 2; }
set -eu
mount -t tmpfs -o mode=755 tmpfs /tmp
S=/tmp/root
mkdir -p "$S"/{usr,etc/alternatives,dev,proc,home,tmp3,tmp,var/tmp,run,pkg,out,opt/stub}
for l in bin sbin lib lib64; do ln -s "usr/$l" "$S/$l"; done
mount --rbind /usr "$S/usr"
mount --rbind /dev "$S/dev"
mount -t proc proc "$S/proc"
mount --bind /etc/alternatives "$S/etc/alternatives"
chmod 1777 "$S/tmp" "$S/var/tmp"
printf 'thsxw:x:0:0::/home/thsxw:/bin/bash\n' > "$S/etc/passwd"
printf 'users:x:0:\n' > "$S/etc/group"
printf 'passwd: files\ngroup: files\n' > "$S/etc/nsswitch.conf"
cp /etc/ld.so.cache "$S/etc/ld.so.cache"
cat > "$S/opt/stub/nvidia-smi" <<'STUB'
#!/bin/sh
case "$*" in
  *query-compute-apps*) : ;;
  *query-gpu=index*) printf '0, 1\n1, 1\n' ;;
  *) echo "GPU 0: stand-in"; echo "GPU 1: stand-in" ;;
esac
exit 0
STUB
chmod 755 "$S/opt/stub/nvidia-smi"
mount --rbind "$H" "$S/pkg"
opts=$(findmnt -n -o OPTIONS --target "$S/pkg" | tail -n 1 | tr ',' '\n' | grep -E '^(nosuid|nodev|noexec|noatime|relatime)$' | tr '\n' ',' || true)
mount -o "remount,bind,${opts}ro" "$S/pkg"
mount --rbind "$OUT" "$S/out"
set +e
chroot "$S" /usr/bin/env -i PATH=/opt/stub:/usr/local/bin:/usr/bin:/bin HOME=/home/thsxw TZ=Asia/Taipei LANG=C.UTF-8 \
  /usr/bin/python3 -B "/pkg/checks/$DRIVER" "$@"
rc=$?
echo "WORLD_DRIVER_EXIT rc=$rc"
exit "$rc"
