# 243, READ-ONLY, research 11: my own result files of the four-window check as base64 tar. Counts, differences, scores; no coordinates, no sqlite.
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
cd $D
L=$(ls -d chain.log tests_01.log tables.log tables/tables.json s18.log s18/shard.json s18/windows.txt s18/compare.json s18/compare.txt s18/checks/*.json s17.log s17/shard.json s17/compare.json s17/compare.txt s17/checks/*.json ALLOW_17.txt 2>/dev/null)
sha256sum $L
echo "@@TAR"; tar czf - $L | base64 -w 160; echo "@@END"
