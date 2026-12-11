#!/usr/bin/env bash
# CL125 launch on 10.4.42.241: prechecks, write job files under /mnt/evo/thsxw/cl125_transfer, start the job with nohup setsid. One-shot.
# Derived from CL118 launch_139.sh (8287a525...). Source is 139 (read-only, rsync sender only); key ~/.ssh/id_pull139 configured by the user.
# Every subcommand that could read stdin gets -n and/or < /dev/null (this script itself arrives on stdin via "bash -s").
set -u
export LC_ALL=C
# --- header (local tests replace only this block) ---
EVO=/mnt/evo
RUN=/mnt/evo/thsxw/cl125_transfer
DEST=/mnt/evo/thsxw/unitraj_av2_v1
KEY="$HOME/.ssh/id_pull139"
SRC_RUN=/mnt/wd/thsxw/cl118_transfer
# --- end header ---
H5=$DEST/data/h5_trainorder
TOTAL=470598864951                      # roots 0002-0020 (h5_stat_139.txt)
NEED=$((TOTAL + 100000000000))          # + keep >=100 GB free for other users
stop() { echo "STOP: $*"; echo "=== end"; exit 3; }
echo "=== gpu (checked first)"; nvidia-smi < /dev/null 2>&1; nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv < /dev/null 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv < /dev/null 2>&1
echo "=== host"; hostname < /dev/null; date -Is < /dev/null
echo "=== precheck"
if [ -e "$RUN" ]; then stop "$RUN already exists"; fi
if [ ! -f "$KEY" ]; then stop "$KEY missing"; fi
echo "--- key test: ssh -n -o BatchMode=yes -o StrictHostKeyChecking=yes -i ~/.ssh/id_pull139 thsxw@10.4.42.139 hostname"
H139=$(ssh -n -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -i "$KEY" thsxw@10.4.42.139 hostname < /dev/null 2>&1)
krc=$?
echo "rc=$krc out=$H139"
if [ "$krc" -ne 0 ] || [ "$H139" != "newslab-server139" ]; then stop "key test did not return newslab-server139"; fi
echo "--- 139 cl118_transfer STATUS and verify.txt (read-only, same key)"
R139=$(ssh -n -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -i "$KEY" thsxw@10.4.42.139 "cat $SRC_RUN/STATUS; echo ===VERIFY; cat $SRC_RUN/verify.txt" < /dev/null 2>&1)
src=$?
echo "$R139"
echo "rc=$src"
ST139=$(printf '%s\n' "$R139" | sed -n '1p')
VER139=$(printf '%s\n' "$R139" | sed '1,/^===VERIFY$/d')
VLINES=$(printf '%s\n' "$VER139" | grep -c . )
VOK=$(printf '%s\n' "$VER139" | grep -c ': OK$')
echo "status139=$ST139 verify_lines=$VLINES verify_ok=$VOK"
if [ "$src" -ne 0 ] || [ "$ST139" != "DONE" ] || [ "$VLINES" -ne 40 ] || [ "$VOK" -ne 40 ]; then stop "139 cl118_transfer is not DONE with 40/40 OK"; fi
df -B1 "$EVO" < /dev/null
AVAIL=$(df -B1 --output=avail "$EVO" < /dev/null | tail -1 | tr -d ' ')
echo "avail=$AVAIL need=$NEED"
if [ "$AVAIL" -lt "$NEED" ]; then stop "not enough space on $EVO"; fi
echo "--- existing roots on 241"
ls -la "$H5" < /dev/null 2>&1
ls -la "$H5/train-s02-batch-0002-autobot-full" < /dev/null 2>&1
for r in train-s02-batch-0003-autobot-full-r2 train-s02-batch-0004-autobot-full train-s02-batch-0005-autobot-full train-s02-batch-0006-autobot-full-r2 \
         train-s02-batch-0007-autobot-full train-s02-batch-0008-autobot-full train-s02-batch-0009-autobot-full train-s02-batch-0010-autobot-full \
         train-s02-batch-0011-autobot-full train-s02-batch-0012-autobot-full train-s02-batch-0013-autobot-full train-s02-batch-0014-autobot-full \
         train-s02-batch-0015-autobot-full train-s02-batch-0016-autobot-full train-s02-batch-0017-autobot-full train-s02-batch-0018-autobot-full \
         train-s02-batch-0019-autobot-full train-s02-batch-0020-autobot-full; do
  if [ -e "$H5/$r" ]; then stop "$H5/$r already exists"; fi
done
echo "roots 0003-0020 absent: yes"
echo "=== write job files"
mkdir -p "$RUN" < /dev/null || stop "mkdir failed"
cat > "$RUN/expected_h5.sha256" <<'EXPECTED_EOF'
80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6  train-s02-batch-0001-autobot-full/0.h5
afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861  train-s02-batch-0001-autobot-full/file_list.pkl
72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae  train-s02-batch-0002-autobot-full/0.h5
ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95  train-s02-batch-0002-autobot-full/file_list.pkl
2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5  train-s02-batch-0003-autobot-full-r2/0.h5
417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e  train-s02-batch-0003-autobot-full-r2/file_list.pkl
012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e  train-s02-batch-0004-autobot-full/0.h5
32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d  train-s02-batch-0004-autobot-full/file_list.pkl
ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643  train-s02-batch-0005-autobot-full/0.h5
4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58  train-s02-batch-0005-autobot-full/file_list.pkl
ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468  train-s02-batch-0006-autobot-full-r2/0.h5
d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980  train-s02-batch-0006-autobot-full-r2/file_list.pkl
c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af  train-s02-batch-0007-autobot-full/0.h5
de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770  train-s02-batch-0007-autobot-full/file_list.pkl
2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22  train-s02-batch-0008-autobot-full/0.h5
844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3  train-s02-batch-0008-autobot-full/file_list.pkl
285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e  train-s02-batch-0009-autobot-full/0.h5
2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f  train-s02-batch-0009-autobot-full/file_list.pkl
f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129  train-s02-batch-0010-autobot-full/0.h5
2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785  train-s02-batch-0010-autobot-full/file_list.pkl
1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31  train-s02-batch-0011-autobot-full/0.h5
1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97  train-s02-batch-0011-autobot-full/file_list.pkl
9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46  train-s02-batch-0012-autobot-full/0.h5
b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c  train-s02-batch-0012-autobot-full/file_list.pkl
d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd  train-s02-batch-0013-autobot-full/0.h5
89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8  train-s02-batch-0013-autobot-full/file_list.pkl
2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49  train-s02-batch-0014-autobot-full/0.h5
a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb  train-s02-batch-0014-autobot-full/file_list.pkl
7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc  train-s02-batch-0015-autobot-full/0.h5
6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc  train-s02-batch-0015-autobot-full/file_list.pkl
02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e  train-s02-batch-0016-autobot-full/0.h5
fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994  train-s02-batch-0016-autobot-full/file_list.pkl
c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13  train-s02-batch-0017-autobot-full/0.h5
1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c  train-s02-batch-0017-autobot-full/file_list.pkl
6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0  train-s02-batch-0018-autobot-full/0.h5
548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469  train-s02-batch-0018-autobot-full/file_list.pkl
98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50  train-s02-batch-0019-autobot-full/0.h5
d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8  train-s02-batch-0019-autobot-full/file_list.pkl
4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544  train-s02-batch-0020-autobot-full/0.h5
03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52  train-s02-batch-0020-autobot-full/file_list.pkl
EXPECTED_EOF
{
printf '#!/usr/bin/env bash\n'
printf 'EVO=%s\nRUN=%s\nDEST=%s\nKEY=%s\n' "$EVO" "$RUN" "$DEST" "$KEY"
cat <<'JOB_EOF'
# CL125 transfer job on 10.4.42.241: pull roots 0002-0020 from 139 with rsync (139 read-only, sender only), then verify all 40 H5 SHA-256. No retries, no cleanup.
set -u
export LC_ALL=C
SRC=thsxw@10.4.42.139
P=/mnt/wd/thsxw/unitraj_av2_v1
SSHCMD="ssh -i $KEY -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10"
log() { echo "$(date -Is) $*" >> "$RUN/events.log"; }
fail() { log "STOP $*"; echo "FAILED: $*" > "$RUN/STATUS"; exit 1; }
echo RUNNING > "$RUN/STATUS"
log "START pid=$$"
# rel  size_bytes (0.h5 + file_list.pkl, from h5_stat_139.txt)
ITEMS=(
  "data/h5_trainorder/train-s02-batch-0002-autobot-full 25432605639"
  "data/h5_trainorder/train-s02-batch-0003-autobot-full-r2 25365141955"
  "data/h5_trainorder/train-s02-batch-0004-autobot-full 23117442990"
  "data/h5_trainorder/train-s02-batch-0005-autobot-full 23382775158"
  "data/h5_trainorder/train-s02-batch-0006-autobot-full-r2 28371767599"
  "data/h5_trainorder/train-s02-batch-0007-autobot-full 25958157561"
  "data/h5_trainorder/train-s02-batch-0008-autobot-full 22905281986"
  "data/h5_trainorder/train-s02-batch-0009-autobot-full 24198591507"
  "data/h5_trainorder/train-s02-batch-0010-autobot-full 23990831866"
  "data/h5_trainorder/train-s02-batch-0011-autobot-full 23800241446"
  "data/h5_trainorder/train-s02-batch-0012-autobot-full 23871187189"
  "data/h5_trainorder/train-s02-batch-0013-autobot-full 23149341683"
  "data/h5_trainorder/train-s02-batch-0014-autobot-full 24158128482"
  "data/h5_trainorder/train-s02-batch-0015-autobot-full 29847067654"
  "data/h5_trainorder/train-s02-batch-0016-autobot-full 21455090323"
  "data/h5_trainorder/train-s02-batch-0017-autobot-full 29031784477"
  "data/h5_trainorder/train-s02-batch-0018-autobot-full 25748573252"
  "data/h5_trainorder/train-s02-batch-0019-autobot-full 25360017783"
  "data/h5_trainorder/train-s02-batch-0020-autobot-full 21454836401"
)
for it in "${ITEMS[@]}"; do
  rel=${it% *}; size=${it##* }
  avail=$(df -B1 --output=avail "$EVO" < /dev/null | tail -1 | tr -d ' ')
  need=$((size + 100000000000))
  [ "$avail" -ge "$need" ] || fail "low space on $EVO avail=$avail need=$need before $rel"
  mkdir -p "$DEST/$rel" < /dev/null || fail "mkdir $rel"
  log "BEGIN $rel size=$size avail=$avail"
  nice -n 19 ionice -c3 rsync -a --partial --stats -e "$SSHCMD" "$SRC:$P/$rel/" "$DEST/$rel/" < /dev/null >> "$RUN/rsync.log" 2>&1
  rc=$?
  log "END $rel rc=$rc"
  [ "$rc" -eq 0 ] || fail "rsync rc=$rc on $rel"
done
log "VERIFY begin"
( cd "$DEST/data/h5_trainorder" && sha256sum -c "$RUN/expected_h5.sha256" ) < /dev/null > "$RUN/verify.txt" 2>&1
vrc=$?
nok=$(grep -c ': OK$' "$RUN/verify.txt" < /dev/null)
log "VERIFY end rc=$vrc ok=$nok"
[ "$vrc" -eq 0 ] && [ "$nok" -eq 40 ] || fail "sha256 verify rc=$vrc ok=$nok"
echo DONE > "$RUN/STATUS"
log DONE
( cd "$DEST/data/h5_trainorder" && stat -c '%s %Y %n' $(awk '{print $2}' "$RUN/expected_h5.sha256" < /dev/null) ) < /dev/null > "$RUN/h5_stat_241.txt" 2>&1
log "STAT rc=$? lines=$(wc -l < "$RUN/h5_stat_241.txt")"
JOB_EOF
} > "$RUN/job.sh"
sha256sum "$RUN/expected_h5.sha256" "$RUN/job.sh" < /dev/null
echo "=== launch"
nohup setsid bash "$RUN/job.sh" > "$RUN/job.out" 2>&1 < /dev/null &
echo "launched_pid=$!"
date -Is < /dev/null
sleep 10 < /dev/null
echo "=== after 10 s"
date -Is < /dev/null
ps -o pid,pgid,sid,etime,stat,cmd -u "$(id -un)" < /dev/null | grep -E 'job\.sh|rsync' | grep -v grep
cat "$RUN/STATUS" < /dev/null 2>&1
cat "$RUN/events.log" < /dev/null 2>&1
echo "=== end"
