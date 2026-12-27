W=/home/thsxw/cl131/cl1005_multiobj/womd
cd $W || exit 1
date -Is
grep -q "chain done" chain_v4.log || { echo "STOP: chain not done"; exit 3; }
cat > $W/tmp/list_v4.txt <<L
free_v4/FREE.json
free_v4/FREE_20261006.json
free_v4/FREE_20261007.json
free_v4/FREE_20261008.json
BATCH_EFFECT_v4.json
batch_effect_v4.log
chain_v4.sh
chain_v4.log
chain_v4.mem
child_b.sh
child_b.log
recompute_v4.log
cfg_free_v4/config_free.json
cfg_v4/config_standin.json
cfg_v4/config_real.json
debug4/unittest.txt
debug4/run.log
L
find free_v4_mustfail -name '*.json' >> tmp/list_v4.txt
find rehearsal_v4 -maxdepth 1 -type f >> tmp/list_v4.txt
find rehearsal_v4_child_b -maxdepth 1 -type f >> tmp/list_v4.txt
find rehearsal_v4/*/ rehearsal_v4_child_b/child_crashes_once -maxdepth 1 -type f \( -name stdout.txt -o -name ACCESS_LOG.jsonl \) >> tmp/list_v4.txt
for f in rehearsal_v4/full/root rehearsal_v4/child_crashes_once/root rehearsal_v4_child_b/child_crashes_once/root; do ls $f/*.json; done >> tmp/list_v4.txt
for f in rehearsal_v4/full/root/run/*; do echo $f; done >> tmp/list_v4.txt
for f in $(cat tmp/list_v4.txt) free_v4/RANDDEL_2026100?.npz v4/deploy.tar; do sha256sum $f; done
du -sh rehearsal_v4 free_v4; df -h /home /mnt/evo | cat
echo "== mine still running"; ps -u thsxw -o pid,lstart,args | grep cl1005_multiobj | grep -v grep | cut -c1-200
tar -czf tmp/fetch_v4.tgz -T tmp/list_v4.txt; ls -l tmp/fetch_v4.tgz; sha256sum tmp/fetch_v4.tgz
echo "B64BEGIN"; base64 -w 0 tmp/fetch_v4.tgz; echo; echo "B64END"
