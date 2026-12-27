# Research 11, 118, own folder, READ-ONLY: print the compiled routine of the 118 synthetic trees (treeS1)
# as base64 so that the exact bytes can be bound on the PC. Nothing is created or started.
set -eu
cd /home/thsxw/k11_k6sim
DEV=cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35
date '+%Y-%m-%d %H:%M:%S %z'
sha256sum treeS1/$DEV/cl298/menu28.so treeS1/$DEV/cl298/menu28.c
sha256sum treeE2/$DEV/cl298/menu28.so treeE/$DEV/cl298/menu28.so
stat -c '%s %n' treeS1/$DEV/cl298/menu28.so
echo "BEGIN_SO_BASE64"
base64 -w 76 treeS1/$DEV/cl298/menu28.so
echo "END_SO_BASE64"
readelf -d treeS1/$DEV/cl298/menu28.so | grep -E 'NEEDED|SONAME' || true
readelf -V treeS1/$DEV/cl298/menu28.so | grep -o 'GLIBC_[0-9.]*\|GOMP_[0-9.]*\|OMP_[0-9.]*' | sort -u || true
date '+%Y-%m-%d %H:%M:%S %z'
