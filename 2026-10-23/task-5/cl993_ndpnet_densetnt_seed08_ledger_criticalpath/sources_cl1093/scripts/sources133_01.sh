nvidia-smi --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader
# CL1093 section 3: digests and times of the model sources on 133, read-only. No card, no ledger, no label; makes no file.
set -eu
export LC_ALL=C
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
SP=$W/venv/lib/python3.10/site-packages
echo "NOW $(date -Is) EPOCH $(date +%s) HOST $(hostname)"
# type, size, modification time, change time (both in seconds), path, link target
find "$W/sources" -printf 'STAT\t%y\t%s\t%T@\t%C@\t%P\t%l\n'
cd "$W/sources"
find . -type f -print0 | nice -n 19 xargs -0 sha256sum | sed 's/^/SHA /'
# the only environment files with a digest in the manifest: the *.so beside torch_cluster and torch_scatter
for m in torch_cluster torch_scatter; do nice -n 19 sha256sum "$SP/$m"/*.so | sed 's/^/ENV /'; stat -c 'ENVSTAT %.Y %.Z %n' "$SP/$m"/*.so; done
# the numpy folder the ledgers used has no digest in the manifest: number of files and newest times only
cd "$W/runtime/dense06_np1264"
echo "NUMPY files $(find . -type f | wc -l) newest_mtime $(find . -printf '%T@\n' | sort -n | tail -n 1) newest_ctime $(find . -printf '%C@\n' | sort -n | tail -n 1)"
echo "END $(date -Is)"
