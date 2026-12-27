#!/bin/bash
set -euCo pipefail
umask 077
trap 'rc=$?; echo "$(date -Is) $rc" > EXIT.txt' EXIT
date -Is
/usr/bin/sha256sum -c inputs.sha256 > checked_files.txt
export PATH=/usr/bin:/bin LC_ALL=C.UTF-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
case "$1" in
241) seeds=06; nw=3;;
139) seeds="07 08"; nw=5;;
*) exit 4;;
esac
for s in $seeds; do
    /usr/bin/nice -n 15 /usr/bin/python3 -IBu pair44.py "$s" "$nw"
    /usr/bin/nice -n 15 /usr/bin/python3 -IBu summary44.py "$s"
    /usr/bin/sha256sum "action$s.bin" "checked$s.tsv" "schema$s.json" "summary$s.tsv" "unmatched$s.jsonl" > "results$s.sha256"
    cat "results$s.sha256"
done
date -Is
