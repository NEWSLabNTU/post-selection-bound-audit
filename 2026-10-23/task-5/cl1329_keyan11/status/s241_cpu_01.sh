# Read-only, 241: CPU model and vector flags, compiler and libc version. Needed to judge whether the
# one-thread vector routine of the slim timing candidate could be built and loaded on this host.
# Opens no study file, table, label or ledger; writes nothing.
set +e
date +%Y-%m-%dT%H:%M:%S%z
hostname
grep -m1 'model name' /proc/cpuinfo
nproc
for f in avx avx2 avx512f fma; do printf '%s=%s ' "$f" "$(grep -m1 -cw "$f" /proc/cpuinfo)"; done; echo
gcc --version 2>/dev/null | head -n 1
ldd --version 2>/dev/null | head -n 1
exit 0
