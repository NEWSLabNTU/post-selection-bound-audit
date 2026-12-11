set -u
echo "== read-only probe: can a process-private view show a path under /tmp3 without writing outside the seed root?"
echo "kernel.unprivileged_userns_clone=$(cat /proc/sys/kernel/unprivileged_userns_clone 2>/dev/null || echo n/a)"
echo "user.max_user_namespaces=$(cat /proc/sys/user/max_user_namespaces 2>/dev/null)"
ls -l /usr/bin/bwrap
bwrap --version
args=(--tmpfs /)
for d in /*; do
  case "$d" in /proc|/dev|/tmp3) continue;; esac
  if [ -L "$d" ]; then args+=(--symlink "$(readlink "$d")" "$d"); else args+=(--ro-bind "$d" "$d"); fi
done
args+=(--proc /proc --dev /dev --dir /tmp3/thsxw_wf/probe --ro-bind /home/thsxw/cl812_s07_rehearsal_01/cl1001_exec /tmp3/thsxw_wf/probe)
bwrap "${args[@]}" /bin/sh -c 'ls -l /tmp3/thsxw_wf/probe; sha256sum /tmp3/thsxw_wf/probe/P4_CONFIG_s07_r1.json'
echo "bwrap rc=$?"
echo "== host view after the probe (expect /tmp3 still absent)"
ls -ld /tmp3 2>&1
