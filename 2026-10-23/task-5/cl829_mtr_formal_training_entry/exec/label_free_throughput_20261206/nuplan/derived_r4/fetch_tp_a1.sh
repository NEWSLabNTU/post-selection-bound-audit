nvidia-smi -i 1 --query-gpu=uuid,memory.used --format=csv
set -eu
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
A=a1
cd "$R"
test -f "launch_$A/CHAIN_DONE.json"
test ! -e "fetch_$A.tar"
tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner --exclude='*.npz' -cf "fetch_$A.tar" "run_$A" "launch_$A"
sha256sum "fetch_$A.tar"
ls -la "fetch_$A.tar"
echo B32BEGIN
base32 -w 76 "fetch_$A.tar"
echo B32END
