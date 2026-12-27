# Research 11, read-only: print my own compare.json and spec.json (differences and counts only, no coordinates) as base64.
set -eu
B=/mnt/disk1/thsxw/k11_ndp_replay_20261219/real
for f in compare.json spec.json; do echo "FILE $f $(sha256sum $B/$f | cut -c1-64)"; gzip -9c $B/$f | base64 -w 120; echo "END $f"; done
