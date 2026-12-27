# 243, READ-ONLY, research 11: my own result files of the table readings (6f176f41) as base64 tar. Counts, differences, scores of single rows; no coordinates, no keys, no sqlite.
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
cd $D
date -Is >&2; cat chain.log >&2
L=$(ls -d chain.log tests_01.log rows.log out/rows.json ledger_2026100?.log out/ledger_2026100?.json tests_10.log GO_S3.txt s3.log s3/spec.json s3/windows.txt s3/compare.json s3/compare.txt s3/checks/*.json 2>/dev/null)
sha256sum $L
echo "@@TAR"; tar czf - $L | base64 -w 160; echo "@@END"
