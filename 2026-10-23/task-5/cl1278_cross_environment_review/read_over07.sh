set -eu
test ! -e /home/thsxw/dense_checks118_20261214/round03/MISMATCH
p=/home/thsxw/dense_main118_20261214/compare133_20261007/out/over.csv
test -f "$p" && test ! -L "$p" || exit 2
echo "55c404fe55ba2d0f65a7220a0b1d10a80079c634b7fdb7449b668d24f9ca2615  $p" | sha256sum --check --quiet -
cat "$p"
