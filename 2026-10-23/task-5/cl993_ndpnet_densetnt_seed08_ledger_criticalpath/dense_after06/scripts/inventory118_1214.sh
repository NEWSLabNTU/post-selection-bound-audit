set -eu
cd /home/thsxw/dense_main118_20261214
date -Is
for s in "$@"; do
  case "$s" in 06|07|08) ;; *) exit 1;; esac
  for k in {00..11}; do
    tag=202610${s}_s$k
    read -r ts path < "done/$tag"
    grep -F " SHARD_CHECK ${path##*/} rc=0 " job.log | cut -d' ' -f1-4
    cat "checks/${path##*/}.json"
    echo
  done
done
date -Is
