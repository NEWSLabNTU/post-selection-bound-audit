nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
printf '%s\n' 'CHECK cl417-my-smokeb2-s20261007-v3'
(
set +e
#!/usr/bin/env bash
# CL417 cl417-my-smokeb2-s20261007-v3 on 241, seed 20261007: checks, deploys, starts job_formal_local.py detached (CL128 rules). PREPARED ONLY.
set -u
export LC_ALL=C
P=/mnt/evo/thsxw/unitraj_av2_v1
DDIR=/home/thsxw/cl417_exposure/smoke/my_r3_b2/code
WD=/home/thsxw/cl417_exposure/smoke/my_r3_b2/runtime
INPUTS=/home/thsxw/cl417_exposure/my_r3/inputs
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SPACE_PATH=/home/thsxw
FLOOR=150000000000
QUOTA=4294967296
echo "=== gpu (checked first)"; nvidia-smi < /dev/null 2>&1 | head -30
echo "=== host"; hostname < /dev/null; date -Is < /dev/null
echo "=== 1 target directories"
if [ -e "$DDIR" ] || [ -e "$WD" ]; then echo "STOP: target directory already exists: $DDIR or $WD"; echo "=== end"; exit 3; fi
echo "=== 2 the card (CL128 co-run rule): free >= 16384 MiB and no MPS, else bound and the job waits"
idx=1; want=00000000:04:00.0
bus=$(nvidia-smi --id=$idx --query-gpu=pci.bus_id --format=csv,noheader < /dev/null | tr -d ' ')
used=$(nvidia-smi --id=$idx --query-gpu=memory.used --format=csv,noheader,nounits < /dev/null | tr -d ' ')
total=$(nvidia-smi --id=$idx --query-gpu=memory.total --format=csv,noheader,nounits < /dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader < /dev/null | grep -c .)
mps=$(nvidia-smi < /dev/null | sed -n '/Processes:/,$p' | grep -cE ' M |nvidia-cuda-mps-server')
if [ "$bus" != "$want" ]; then echo "STOP: card $idx is on bus $bus, not $want"; echo "=== end"; exit 3; fi
if ! [[ "$used" =~ ^[0-9]+$ && "$total" =~ ^[0-9]+$ ]]; then echo "STOP: invalid GPU memory counters"; echo "=== end"; exit 3; fi
free=$((10#$total - 10#$used)); SNAP="min_free_mib=16384 gpu$idx bus=$bus used_mib=$used total_mib=$total free_mib=$free compute_apps=$napps mps=$mps"; echo "$SNAP"
if [ "$free" -ge 16384 ] && [ "$mps" -eq 0 ]; then REASON=qualified; else REASON=none_qualified_bound_first_card_job_waits; fi; SNAP="$SNAP picked_bus=$want reason=$REASON"; echo "reason=$REASON"
echo "=== 3 space on the output disk"; AVAIL=$(df -B1 --output=avail "$SPACE_PATH" < /dev/null | tail -1 | tr -d ' '); echo "avail=$AVAIL floor=$FLOOR quota=$QUOTA"
if [ -z "$AVAIL" ] || [ $((AVAIL - QUOTA)) -lt "$FLOOR" ]; then echo "STOP: space"; echo "=== end"; exit 3; fi
echo "=== 4 formal H5 size + mtime, and the arm symlinks"
STAT_WANT=$(cat <<'STAT_EOF'
10747758300 1793978524 train-s02-batch-0001-autobot-full/0.h5
25413617154 1793981575 train-s02-batch-0002-autobot-full/0.h5
25346840595 1793989879 train-s02-batch-0003-autobot-full-r2/0.h5
23100894060 1793991886 train-s02-batch-0004-autobot-full/0.h5
23364606944 1793994562 train-s02-batch-0005-autobot-full/0.h5
28349098794 1793999332 train-s02-batch-0006-autobot-full-r2/0.h5
25938982576 1793969108 train-s02-batch-0007-autobot-full/0.h5
22889648729 1794003862 train-s02-batch-0008-autobot-full/0.h5
24180906233 1794006139 train-s02-batch-0009-autobot-full/0.h5
23972397626 1794008641 train-s02-batch-0010-autobot-full/0.h5
23783647788 1794011404 train-s02-batch-0011-autobot-full/0.h5
23853818289 1794013289 train-s02-batch-0012-autobot-full/0.h5
23132929116 1794017137 train-s02-batch-0013-autobot-full/0.h5
24140683565 1794021114 train-s02-batch-0014-autobot-full/0.h5
29823630983 1794025363 train-s02-batch-0015-autobot-full/0.h5
21440997817 1794030107 train-s02-batch-0016-autobot-full/0.h5
29008005853 1794036215 train-s02-batch-0017-autobot-full/0.h5
25728438760 1794047345 train-s02-batch-0018-autobot-full/0.h5
25340712874 1794052742 train-s02-batch-0019-autobot-full/0.h5
21435556341 1794055974 train-s02-batch-0020-autobot-full/0.h5
STAT_EOF
)
STAT_NOW=$(stat -c '%s %Y train-s02-batch-0001-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0002-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0003-autobot-full-r2/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0004-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0005-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0006-autobot-full-r2/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0007-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0008-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0009-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0010-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0011-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0012-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0013-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0014-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0015-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0016-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0017-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0018-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0019-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0020-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5 < /dev/null)
if [ "$STAT_NOW" != "$STAT_WANT" ]; then echo "STOP: formal H5 size or mtime differs"; echo "=== end"; exit 3; fi
LINKS=$(cat <<'LINK_EOF'
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5
LINK_EOF
)
nbad=$(echo "$LINKS" | while read l t; do [ -z "$l" ] && continue; { [ -L "$l" ] && [ "$(readlink "$l")" = "$t" ]; } || echo BAD; done | grep -c BAD); echo "bad_links=$nbad"
if [ "$nbad" != 0 ]; then echo "STOP: a symlink differs"; echo "=== end"; exit 3; fi
echo "=== 5 file_list.pkl SHA-256: 20 formal + 20 filtered"
FL_WANT=$(cat <<'FL_EOF'
afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861  train-s02-batch-0001-autobot-full/file_list.pkl
ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95  train-s02-batch-0002-autobot-full/file_list.pkl
417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e  train-s02-batch-0003-autobot-full-r2/file_list.pkl
32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d  train-s02-batch-0004-autobot-full/file_list.pkl
4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58  train-s02-batch-0005-autobot-full/file_list.pkl
d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980  train-s02-batch-0006-autobot-full-r2/file_list.pkl
de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770  train-s02-batch-0007-autobot-full/file_list.pkl
844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3  train-s02-batch-0008-autobot-full/file_list.pkl
2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f  train-s02-batch-0009-autobot-full/file_list.pkl
2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785  train-s02-batch-0010-autobot-full/file_list.pkl
1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97  train-s02-batch-0011-autobot-full/file_list.pkl
b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c  train-s02-batch-0012-autobot-full/file_list.pkl
89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8  train-s02-batch-0013-autobot-full/file_list.pkl
a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb  train-s02-batch-0014-autobot-full/file_list.pkl
6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc  train-s02-batch-0015-autobot-full/file_list.pkl
fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994  train-s02-batch-0016-autobot-full/file_list.pkl
1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c  train-s02-batch-0017-autobot-full/file_list.pkl
548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469  train-s02-batch-0018-autobot-full/file_list.pkl
d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8  train-s02-batch-0019-autobot-full/file_list.pkl
03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52  train-s02-batch-0020-autobot-full/file_list.pkl
FL_EOF
)
AL_WANT=$(cat <<'AL_EOF'
9c4f8afd1bbb6ca67a5e8b20edc1bbb0af14bd42332da3defaab4e187fd3e8a4  train-s02-batch-0001-autobot-full/file_list.pkl
5f7b2805998d42a36c195ab087843e82946d0b7afe2467785e1a8578ed992034  train-s02-batch-0002-autobot-full/file_list.pkl
417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e  train-s02-batch-0003-autobot-full-r2/file_list.pkl
32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d  train-s02-batch-0004-autobot-full/file_list.pkl
826be8b055a8ff72376ed1fbc58909b589a5056aa2f0c406d66ae54a1e8dc80a  train-s02-batch-0005-autobot-full/file_list.pkl
3ae4d7036608313512dc828173f9a296ec79f2cdae1715c11b45f9a9389f4255  train-s02-batch-0006-autobot-full-r2/file_list.pkl
12d1f10695990017c87724ade27fc0a4c0ed7535031d58a2e1e9adf4b7695bb2  train-s02-batch-0007-autobot-full/file_list.pkl
c997172ad910afd1b2435fa7b89fd8f27fc07803fd732ede30d50143f7d4ea11  train-s02-batch-0008-autobot-full/file_list.pkl
c29d11bf313bc8d28c87574dca369c8dbff0b48c9e82d6a064288822ad412bf0  train-s02-batch-0009-autobot-full/file_list.pkl
69592da88e75a08928ff1f8fc1411d30341b9b448c0435b7bb58f7dd25918a42  train-s02-batch-0010-autobot-full/file_list.pkl
ccefc5df6661ebf09010801df100dcdcdf7d665eac0ed6508facab7338903d11  train-s02-batch-0011-autobot-full/file_list.pkl
b5ff64b109f12c699da889be3b1cfe8eab18c72505e006ea395083727945eb59  train-s02-batch-0012-autobot-full/file_list.pkl
819fe3d022c298b9197b7e7fd5349ef74527d84f237a425abbe274ca7c1d8d6f  train-s02-batch-0013-autobot-full/file_list.pkl
8cdb0a2583c43cd5dad310a45db8635ccbf3eccf997c8c59763c00a92ee30c4a  train-s02-batch-0014-autobot-full/file_list.pkl
7be0c80fbf6ea75515c89d3e9776e969c75fb653a2cba52a5e7a7d2e4cf817d0  train-s02-batch-0015-autobot-full/file_list.pkl
b287c88c7962e1c2c42dac479030ea277cca3bd34a318ef860276fb8c8a9b4a8  train-s02-batch-0016-autobot-full/file_list.pkl
af492082615a0a18ca76e136bf93ec2623b1d0b0515d45600d7e0473b1c4fa28  train-s02-batch-0017-autobot-full/file_list.pkl
242b1bd0405da8b0ec5131b14a1295f0b04682e55e05791c36f7dd6551e975f6  train-s02-batch-0018-autobot-full/file_list.pkl
ccb81ad526153c40b82234fd9a868f845537c10a0d71682797b9625e2b6f331b  train-s02-batch-0019-autobot-full/file_list.pkl
8af426acf12320ac82987e93d2d5949359ac10804808bf957a5f7a54eba8aeff  train-s02-batch-0020-autobot-full/file_list.pkl
AL_EOF
)
FL_NOW=$(echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0001-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0002-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/file_list.pkl | cut -c1-64)  train-s02-batch-0003-autobot-full-r2/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0004-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0005-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/file_list.pkl | cut -c1-64)  train-s02-batch-0006-autobot-full-r2/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0007-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0008-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0009-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0010-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0011-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0012-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0013-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0014-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0015-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0016-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0017-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0018-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0019-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0020-autobot-full/file_list.pkl"); AL_NOW=$(cd "$INPUTS/data/h5_trainorder" && sha256sum */file_list.pkl < /dev/null | sed 's/ [*]/  /')
if [ "$FL_NOW" != "$FL_WANT" ] || [ "$AL_NOW" != "$AL_WANT" ]; then echo "STOP: a file_list.pkl differs"; echo "=== end"; exit 3; fi
echo "=== 6 the arm frozen H manifest"; fm=$(sha256sum "$INPUTS/frozen/frozen_h_manifest.jsonl" < /dev/null | cut -c1-64); echo "manifest=$fm"
if [ "$fm" != "27d145bb73e1d8cb1f1535c0e0ca630185752654f62a7c0ad1fd71293bb7c4f9" ]; then echo "STOP: arm manifest differs"; echo "=== end"; exit 3; fi
)
printf '%s\n' 'CHECK cl417-my-smokeb3-s20261007-v3'
(
set +e
#!/usr/bin/env bash
# CL417 cl417-my-smokeb3-s20261007-v3 on 241, seed 20261007: checks, deploys, starts job_formal_local.py detached (CL128 rules). PREPARED ONLY.
set -u
export LC_ALL=C
P=/mnt/evo/thsxw/unitraj_av2_v1
DDIR=/home/thsxw/cl417_exposure/smoke/my_r3_b3/code
WD=/home/thsxw/cl417_exposure/smoke/my_r3_b3/runtime
INPUTS=/home/thsxw/cl417_exposure/my_r3/inputs
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SPACE_PATH=/home/thsxw
FLOOR=150000000000
QUOTA=4294967296
echo "=== gpu (checked first)"; nvidia-smi < /dev/null 2>&1 | head -30
echo "=== host"; hostname < /dev/null; date -Is < /dev/null
echo "=== 1 target directories"
if [ -e "$DDIR" ] || [ -e "$WD" ]; then echo "STOP: target directory already exists: $DDIR or $WD"; echo "=== end"; exit 3; fi
echo "=== 2 the card (CL128 co-run rule): free >= 16384 MiB and no MPS, else bound and the job waits"
idx=1; want=00000000:04:00.0
bus=$(nvidia-smi --id=$idx --query-gpu=pci.bus_id --format=csv,noheader < /dev/null | tr -d ' ')
used=$(nvidia-smi --id=$idx --query-gpu=memory.used --format=csv,noheader,nounits < /dev/null | tr -d ' ')
total=$(nvidia-smi --id=$idx --query-gpu=memory.total --format=csv,noheader,nounits < /dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader < /dev/null | grep -c .)
mps=$(nvidia-smi < /dev/null | sed -n '/Processes:/,$p' | grep -cE ' M |nvidia-cuda-mps-server')
if [ "$bus" != "$want" ]; then echo "STOP: card $idx is on bus $bus, not $want"; echo "=== end"; exit 3; fi
if ! [[ "$used" =~ ^[0-9]+$ && "$total" =~ ^[0-9]+$ ]]; then echo "STOP: invalid GPU memory counters"; echo "=== end"; exit 3; fi
free=$((10#$total - 10#$used)); SNAP="min_free_mib=16384 gpu$idx bus=$bus used_mib=$used total_mib=$total free_mib=$free compute_apps=$napps mps=$mps"; echo "$SNAP"
if [ "$free" -ge 16384 ] && [ "$mps" -eq 0 ]; then REASON=qualified; else REASON=none_qualified_bound_first_card_job_waits; fi; SNAP="$SNAP picked_bus=$want reason=$REASON"; echo "reason=$REASON"
echo "=== 3 space on the output disk"; AVAIL=$(df -B1 --output=avail "$SPACE_PATH" < /dev/null | tail -1 | tr -d ' '); echo "avail=$AVAIL floor=$FLOOR quota=$QUOTA"
if [ -z "$AVAIL" ] || [ $((AVAIL - QUOTA)) -lt "$FLOOR" ]; then echo "STOP: space"; echo "=== end"; exit 3; fi
echo "=== 4 formal H5 size + mtime, and the arm symlinks"
STAT_WANT=$(cat <<'STAT_EOF'
10747758300 1793978524 train-s02-batch-0001-autobot-full/0.h5
25413617154 1793981575 train-s02-batch-0002-autobot-full/0.h5
25346840595 1793989879 train-s02-batch-0003-autobot-full-r2/0.h5
23100894060 1793991886 train-s02-batch-0004-autobot-full/0.h5
23364606944 1793994562 train-s02-batch-0005-autobot-full/0.h5
28349098794 1793999332 train-s02-batch-0006-autobot-full-r2/0.h5
25938982576 1793969108 train-s02-batch-0007-autobot-full/0.h5
22889648729 1794003862 train-s02-batch-0008-autobot-full/0.h5
24180906233 1794006139 train-s02-batch-0009-autobot-full/0.h5
23972397626 1794008641 train-s02-batch-0010-autobot-full/0.h5
23783647788 1794011404 train-s02-batch-0011-autobot-full/0.h5
23853818289 1794013289 train-s02-batch-0012-autobot-full/0.h5
23132929116 1794017137 train-s02-batch-0013-autobot-full/0.h5
24140683565 1794021114 train-s02-batch-0014-autobot-full/0.h5
29823630983 1794025363 train-s02-batch-0015-autobot-full/0.h5
21440997817 1794030107 train-s02-batch-0016-autobot-full/0.h5
29008005853 1794036215 train-s02-batch-0017-autobot-full/0.h5
25728438760 1794047345 train-s02-batch-0018-autobot-full/0.h5
25340712874 1794052742 train-s02-batch-0019-autobot-full/0.h5
21435556341 1794055974 train-s02-batch-0020-autobot-full/0.h5
STAT_EOF
)
STAT_NOW=$(stat -c '%s %Y train-s02-batch-0001-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0002-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0003-autobot-full-r2/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0004-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0005-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0006-autobot-full-r2/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0007-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0008-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0009-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0010-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0011-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0012-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0013-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0014-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0015-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0016-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0017-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0018-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0019-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0020-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5 < /dev/null)
if [ "$STAT_NOW" != "$STAT_WANT" ]; then echo "STOP: formal H5 size or mtime differs"; echo "=== end"; exit 3; fi
LINKS=$(cat <<'LINK_EOF'
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5
LINK_EOF
)
nbad=$(echo "$LINKS" | while read l t; do [ -z "$l" ] && continue; { [ -L "$l" ] && [ "$(readlink "$l")" = "$t" ]; } || echo BAD; done | grep -c BAD); echo "bad_links=$nbad"
if [ "$nbad" != 0 ]; then echo "STOP: a symlink differs"; echo "=== end"; exit 3; fi
echo "=== 5 file_list.pkl SHA-256: 20 formal + 20 filtered"
FL_WANT=$(cat <<'FL_EOF'
afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861  train-s02-batch-0001-autobot-full/file_list.pkl
ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95  train-s02-batch-0002-autobot-full/file_list.pkl
417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e  train-s02-batch-0003-autobot-full-r2/file_list.pkl
32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d  train-s02-batch-0004-autobot-full/file_list.pkl
4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58  train-s02-batch-0005-autobot-full/file_list.pkl
d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980  train-s02-batch-0006-autobot-full-r2/file_list.pkl
de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770  train-s02-batch-0007-autobot-full/file_list.pkl
844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3  train-s02-batch-0008-autobot-full/file_list.pkl
2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f  train-s02-batch-0009-autobot-full/file_list.pkl
2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785  train-s02-batch-0010-autobot-full/file_list.pkl
1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97  train-s02-batch-0011-autobot-full/file_list.pkl
b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c  train-s02-batch-0012-autobot-full/file_list.pkl
89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8  train-s02-batch-0013-autobot-full/file_list.pkl
a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb  train-s02-batch-0014-autobot-full/file_list.pkl
6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc  train-s02-batch-0015-autobot-full/file_list.pkl
fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994  train-s02-batch-0016-autobot-full/file_list.pkl
1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c  train-s02-batch-0017-autobot-full/file_list.pkl
548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469  train-s02-batch-0018-autobot-full/file_list.pkl
d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8  train-s02-batch-0019-autobot-full/file_list.pkl
03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52  train-s02-batch-0020-autobot-full/file_list.pkl
FL_EOF
)
AL_WANT=$(cat <<'AL_EOF'
9c4f8afd1bbb6ca67a5e8b20edc1bbb0af14bd42332da3defaab4e187fd3e8a4  train-s02-batch-0001-autobot-full/file_list.pkl
5f7b2805998d42a36c195ab087843e82946d0b7afe2467785e1a8578ed992034  train-s02-batch-0002-autobot-full/file_list.pkl
417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e  train-s02-batch-0003-autobot-full-r2/file_list.pkl
32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d  train-s02-batch-0004-autobot-full/file_list.pkl
826be8b055a8ff72376ed1fbc58909b589a5056aa2f0c406d66ae54a1e8dc80a  train-s02-batch-0005-autobot-full/file_list.pkl
3ae4d7036608313512dc828173f9a296ec79f2cdae1715c11b45f9a9389f4255  train-s02-batch-0006-autobot-full-r2/file_list.pkl
12d1f10695990017c87724ade27fc0a4c0ed7535031d58a2e1e9adf4b7695bb2  train-s02-batch-0007-autobot-full/file_list.pkl
c997172ad910afd1b2435fa7b89fd8f27fc07803fd732ede30d50143f7d4ea11  train-s02-batch-0008-autobot-full/file_list.pkl
c29d11bf313bc8d28c87574dca369c8dbff0b48c9e82d6a064288822ad412bf0  train-s02-batch-0009-autobot-full/file_list.pkl
69592da88e75a08928ff1f8fc1411d30341b9b448c0435b7bb58f7dd25918a42  train-s02-batch-0010-autobot-full/file_list.pkl
ccefc5df6661ebf09010801df100dcdcdf7d665eac0ed6508facab7338903d11  train-s02-batch-0011-autobot-full/file_list.pkl
b5ff64b109f12c699da889be3b1cfe8eab18c72505e006ea395083727945eb59  train-s02-batch-0012-autobot-full/file_list.pkl
819fe3d022c298b9197b7e7fd5349ef74527d84f237a425abbe274ca7c1d8d6f  train-s02-batch-0013-autobot-full/file_list.pkl
8cdb0a2583c43cd5dad310a45db8635ccbf3eccf997c8c59763c00a92ee30c4a  train-s02-batch-0014-autobot-full/file_list.pkl
7be0c80fbf6ea75515c89d3e9776e969c75fb653a2cba52a5e7a7d2e4cf817d0  train-s02-batch-0015-autobot-full/file_list.pkl
b287c88c7962e1c2c42dac479030ea277cca3bd34a318ef860276fb8c8a9b4a8  train-s02-batch-0016-autobot-full/file_list.pkl
af492082615a0a18ca76e136bf93ec2623b1d0b0515d45600d7e0473b1c4fa28  train-s02-batch-0017-autobot-full/file_list.pkl
242b1bd0405da8b0ec5131b14a1295f0b04682e55e05791c36f7dd6551e975f6  train-s02-batch-0018-autobot-full/file_list.pkl
ccb81ad526153c40b82234fd9a868f845537c10a0d71682797b9625e2b6f331b  train-s02-batch-0019-autobot-full/file_list.pkl
8af426acf12320ac82987e93d2d5949359ac10804808bf957a5f7a54eba8aeff  train-s02-batch-0020-autobot-full/file_list.pkl
AL_EOF
)
FL_NOW=$(echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0001-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0002-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/file_list.pkl | cut -c1-64)  train-s02-batch-0003-autobot-full-r2/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0004-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0005-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/file_list.pkl | cut -c1-64)  train-s02-batch-0006-autobot-full-r2/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0007-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0008-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0009-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0010-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0011-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0012-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0013-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0014-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0015-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0016-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0017-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0018-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0019-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0020-autobot-full/file_list.pkl"); AL_NOW=$(cd "$INPUTS/data/h5_trainorder" && sha256sum */file_list.pkl < /dev/null | sed 's/ [*]/  /')
if [ "$FL_NOW" != "$FL_WANT" ] || [ "$AL_NOW" != "$AL_WANT" ]; then echo "STOP: a file_list.pkl differs"; echo "=== end"; exit 3; fi
echo "=== 6 the arm frozen H manifest"; fm=$(sha256sum "$INPUTS/frozen/frozen_h_manifest.jsonl" < /dev/null | cut -c1-64); echo "manifest=$fm"
if [ "$fm" != "27d145bb73e1d8cb1f1535c0e0ca630185752654f62a7c0ad1fd71293bb7c4f9" ]; then echo "STOP: arm manifest differs"; echo "=== end"; exit 3; fi
)
printf '%s\n' 'CHECK cl417-my-s20261007-v3'
(
set +e
#!/usr/bin/env bash
# CL417 cl417-my-s20261007-v3 on 241, seed 20261007: checks, deploys, starts job_formal_local.py detached (CL128 rules). PREPARED ONLY.
set -u
export LC_ALL=C
P=/mnt/evo/thsxw/unitraj_av2_v1
DDIR=/home/thsxw/cl417_exposure/my_r3/code
WD=/home/thsxw/cl417_exposure/my_r3/runtime
INPUTS=/home/thsxw/cl417_exposure/my_r3/inputs
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SPACE_PATH=/home/thsxw
FLOOR=150000000000
QUOTA=4294967296
echo "=== gpu (checked first)"; nvidia-smi < /dev/null 2>&1 | head -30
echo "=== host"; hostname < /dev/null; date -Is < /dev/null
echo "=== 1 target directories"
if [ -e "$DDIR" ] || [ -e "$WD" ]; then echo "STOP: target directory already exists: $DDIR or $WD"; echo "=== end"; exit 3; fi
echo "=== 2 the card (CL128 co-run rule): free >= 16384 MiB and no MPS, else bound and the job waits"
idx=1; want=00000000:04:00.0
bus=$(nvidia-smi --id=$idx --query-gpu=pci.bus_id --format=csv,noheader < /dev/null | tr -d ' ')
used=$(nvidia-smi --id=$idx --query-gpu=memory.used --format=csv,noheader,nounits < /dev/null | tr -d ' ')
total=$(nvidia-smi --id=$idx --query-gpu=memory.total --format=csv,noheader,nounits < /dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader < /dev/null | grep -c .)
mps=$(nvidia-smi < /dev/null | sed -n '/Processes:/,$p' | grep -cE ' M |nvidia-cuda-mps-server')
if [ "$bus" != "$want" ]; then echo "STOP: card $idx is on bus $bus, not $want"; echo "=== end"; exit 3; fi
if ! [[ "$used" =~ ^[0-9]+$ && "$total" =~ ^[0-9]+$ ]]; then echo "STOP: invalid GPU memory counters"; echo "=== end"; exit 3; fi
free=$((10#$total - 10#$used)); SNAP="min_free_mib=16384 gpu$idx bus=$bus used_mib=$used total_mib=$total free_mib=$free compute_apps=$napps mps=$mps"; echo "$SNAP"
if [ "$free" -ge 16384 ] && [ "$mps" -eq 0 ]; then REASON=qualified; else REASON=none_qualified_bound_first_card_job_waits; fi; SNAP="$SNAP picked_bus=$want reason=$REASON"; echo "reason=$REASON"
echo "=== 3 space on the output disk"; AVAIL=$(df -B1 --output=avail "$SPACE_PATH" < /dev/null | tail -1 | tr -d ' '); echo "avail=$AVAIL floor=$FLOOR quota=$QUOTA"
if [ -z "$AVAIL" ] || [ $((AVAIL - QUOTA)) -lt "$FLOOR" ]; then echo "STOP: space"; echo "=== end"; exit 3; fi
echo "=== 4 formal H5 size + mtime, and the arm symlinks"
STAT_WANT=$(cat <<'STAT_EOF'
10747758300 1793978524 train-s02-batch-0001-autobot-full/0.h5
25413617154 1793981575 train-s02-batch-0002-autobot-full/0.h5
25346840595 1793989879 train-s02-batch-0003-autobot-full-r2/0.h5
23100894060 1793991886 train-s02-batch-0004-autobot-full/0.h5
23364606944 1793994562 train-s02-batch-0005-autobot-full/0.h5
28349098794 1793999332 train-s02-batch-0006-autobot-full-r2/0.h5
25938982576 1793969108 train-s02-batch-0007-autobot-full/0.h5
22889648729 1794003862 train-s02-batch-0008-autobot-full/0.h5
24180906233 1794006139 train-s02-batch-0009-autobot-full/0.h5
23972397626 1794008641 train-s02-batch-0010-autobot-full/0.h5
23783647788 1794011404 train-s02-batch-0011-autobot-full/0.h5
23853818289 1794013289 train-s02-batch-0012-autobot-full/0.h5
23132929116 1794017137 train-s02-batch-0013-autobot-full/0.h5
24140683565 1794021114 train-s02-batch-0014-autobot-full/0.h5
29823630983 1794025363 train-s02-batch-0015-autobot-full/0.h5
21440997817 1794030107 train-s02-batch-0016-autobot-full/0.h5
29008005853 1794036215 train-s02-batch-0017-autobot-full/0.h5
25728438760 1794047345 train-s02-batch-0018-autobot-full/0.h5
25340712874 1794052742 train-s02-batch-0019-autobot-full/0.h5
21435556341 1794055974 train-s02-batch-0020-autobot-full/0.h5
STAT_EOF
)
STAT_NOW=$(stat -c '%s %Y train-s02-batch-0001-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0002-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0003-autobot-full-r2/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0004-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0005-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0006-autobot-full-r2/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0007-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0008-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0009-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0010-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0011-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0012-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0013-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0014-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0015-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0016-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0017-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0018-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0019-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5 < /dev/null; stat -c '%s %Y train-s02-batch-0020-autobot-full/0.h5' /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5 < /dev/null)
if [ "$STAT_NOW" != "$STAT_WANT" ]; then echo "STOP: formal H5 size or mtime differs"; echo "=== end"; exit 3; fi
LINKS=$(cat <<'LINK_EOF'
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5
/home/thsxw/cl417_exposure/my_r3/inputs/data/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5 /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5
LINK_EOF
)
nbad=$(echo "$LINKS" | while read l t; do [ -z "$l" ] && continue; { [ -L "$l" ] && [ "$(readlink "$l")" = "$t" ]; } || echo BAD; done | grep -c BAD); echo "bad_links=$nbad"
if [ "$nbad" != 0 ]; then echo "STOP: a symlink differs"; echo "=== end"; exit 3; fi
echo "=== 5 file_list.pkl SHA-256: 20 formal + 20 filtered"
FL_WANT=$(cat <<'FL_EOF'
afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861  train-s02-batch-0001-autobot-full/file_list.pkl
ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95  train-s02-batch-0002-autobot-full/file_list.pkl
417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e  train-s02-batch-0003-autobot-full-r2/file_list.pkl
32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d  train-s02-batch-0004-autobot-full/file_list.pkl
4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58  train-s02-batch-0005-autobot-full/file_list.pkl
d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980  train-s02-batch-0006-autobot-full-r2/file_list.pkl
de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770  train-s02-batch-0007-autobot-full/file_list.pkl
844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3  train-s02-batch-0008-autobot-full/file_list.pkl
2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f  train-s02-batch-0009-autobot-full/file_list.pkl
2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785  train-s02-batch-0010-autobot-full/file_list.pkl
1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97  train-s02-batch-0011-autobot-full/file_list.pkl
b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c  train-s02-batch-0012-autobot-full/file_list.pkl
89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8  train-s02-batch-0013-autobot-full/file_list.pkl
a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb  train-s02-batch-0014-autobot-full/file_list.pkl
6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc  train-s02-batch-0015-autobot-full/file_list.pkl
fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994  train-s02-batch-0016-autobot-full/file_list.pkl
1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c  train-s02-batch-0017-autobot-full/file_list.pkl
548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469  train-s02-batch-0018-autobot-full/file_list.pkl
d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8  train-s02-batch-0019-autobot-full/file_list.pkl
03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52  train-s02-batch-0020-autobot-full/file_list.pkl
FL_EOF
)
AL_WANT=$(cat <<'AL_EOF'
9c4f8afd1bbb6ca67a5e8b20edc1bbb0af14bd42332da3defaab4e187fd3e8a4  train-s02-batch-0001-autobot-full/file_list.pkl
5f7b2805998d42a36c195ab087843e82946d0b7afe2467785e1a8578ed992034  train-s02-batch-0002-autobot-full/file_list.pkl
417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e  train-s02-batch-0003-autobot-full-r2/file_list.pkl
32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d  train-s02-batch-0004-autobot-full/file_list.pkl
826be8b055a8ff72376ed1fbc58909b589a5056aa2f0c406d66ae54a1e8dc80a  train-s02-batch-0005-autobot-full/file_list.pkl
3ae4d7036608313512dc828173f9a296ec79f2cdae1715c11b45f9a9389f4255  train-s02-batch-0006-autobot-full-r2/file_list.pkl
12d1f10695990017c87724ade27fc0a4c0ed7535031d58a2e1e9adf4b7695bb2  train-s02-batch-0007-autobot-full/file_list.pkl
c997172ad910afd1b2435fa7b89fd8f27fc07803fd732ede30d50143f7d4ea11  train-s02-batch-0008-autobot-full/file_list.pkl
c29d11bf313bc8d28c87574dca369c8dbff0b48c9e82d6a064288822ad412bf0  train-s02-batch-0009-autobot-full/file_list.pkl
69592da88e75a08928ff1f8fc1411d30341b9b448c0435b7bb58f7dd25918a42  train-s02-batch-0010-autobot-full/file_list.pkl
ccefc5df6661ebf09010801df100dcdcdf7d665eac0ed6508facab7338903d11  train-s02-batch-0011-autobot-full/file_list.pkl
b5ff64b109f12c699da889be3b1cfe8eab18c72505e006ea395083727945eb59  train-s02-batch-0012-autobot-full/file_list.pkl
819fe3d022c298b9197b7e7fd5349ef74527d84f237a425abbe274ca7c1d8d6f  train-s02-batch-0013-autobot-full/file_list.pkl
8cdb0a2583c43cd5dad310a45db8635ccbf3eccf997c8c59763c00a92ee30c4a  train-s02-batch-0014-autobot-full/file_list.pkl
7be0c80fbf6ea75515c89d3e9776e969c75fb653a2cba52a5e7a7d2e4cf817d0  train-s02-batch-0015-autobot-full/file_list.pkl
b287c88c7962e1c2c42dac479030ea277cca3bd34a318ef860276fb8c8a9b4a8  train-s02-batch-0016-autobot-full/file_list.pkl
af492082615a0a18ca76e136bf93ec2623b1d0b0515d45600d7e0473b1c4fa28  train-s02-batch-0017-autobot-full/file_list.pkl
242b1bd0405da8b0ec5131b14a1295f0b04682e55e05791c36f7dd6551e975f6  train-s02-batch-0018-autobot-full/file_list.pkl
ccb81ad526153c40b82234fd9a868f845537c10a0d71682797b9625e2b6f331b  train-s02-batch-0019-autobot-full/file_list.pkl
8af426acf12320ac82987e93d2d5949359ac10804808bf957a5f7a54eba8aeff  train-s02-batch-0020-autobot-full/file_list.pkl
AL_EOF
)
FL_NOW=$(echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0001-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0001-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0002-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0002-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0003-autobot-full-r2/file_list.pkl | cut -c1-64)  train-s02-batch-0003-autobot-full-r2/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0004-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0004-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0005-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0005-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0006-autobot-full-r2/file_list.pkl | cut -c1-64)  train-s02-batch-0006-autobot-full-r2/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0007-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0007-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0008-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0008-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0009-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0009-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0010-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0010-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0011-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0011-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0012-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0012-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0013-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0014-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0014-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0015-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0015-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0016-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0016-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0017-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0017-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0018-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0018-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0019-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0019-autobot-full/file_list.pkl"; echo "$(sha256sum < /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0020-autobot-full/file_list.pkl | cut -c1-64)  train-s02-batch-0020-autobot-full/file_list.pkl"); AL_NOW=$(cd "$INPUTS/data/h5_trainorder" && sha256sum */file_list.pkl < /dev/null | sed 's/ [*]/  /')
if [ "$FL_NOW" != "$FL_WANT" ] || [ "$AL_NOW" != "$AL_WANT" ]; then echo "STOP: a file_list.pkl differs"; echo "=== end"; exit 3; fi
echo "=== 6 the arm frozen H manifest"; fm=$(sha256sum "$INPUTS/frozen/frozen_h_manifest.jsonl" < /dev/null | cut -c1-64); echo "manifest=$fm"
if [ "$fm" != "27d145bb73e1d8cb1f1535c0e0ca630185752654f62a7c0ad1fd71293bb7c4f9" ]; then echo "STOP: arm manifest differs"; echo "=== end"; exit 3; fi
)
exec /usr/bin/timeout 45s python3 -I -B -S - <<'MY_PREFLIGHT_PY'
import hashlib
import json
import os
from pathlib import Path
import subprocess

base = Path("/home/thsxw/cl417_exposure")
watch = base / "ctl/watch5"
run = base / "mx_r3/runtime/cl417-mx-s20261007-v3/runs/a93dde243a8a4fddbdc3ff9f5bb9387b"

def sha(path):
    assert path.resolve(strict=True) == path and path.is_file(), path
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            digest.update(block)
    return digest.hexdigest()

targets = {p: os.path.lexists(base / p) for p in
           ("my_r3/code", "my_r3/runtime", "smoke/my_r3_b2", "smoke/my_r3_b3")}
state = json.loads((watch / "state.json").read_bytes())["my"]
release_present = os.path.lexists(watch / "release/my")
gpu = subprocess.check_output(["nvidia-smi", "--query-gpu=index,pci.bus_id,uuid,memory.free",
                              "--format=csv,noheader,nounits", "-i", "1"], text=True).strip().split(", ")
assert gpu[:3] == ["1", "00000000:04:00.0", "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"]
apps = subprocess.check_output(["nvidia-smi", "--query-compute-apps=pid,gpu_uuid",
                               "--format=csv,noheader,nounits"], text=True).splitlines()
owners = {"own": 0, "other": 0, "unknown": 0}
for line in apps:
    pid, device = line.split(", ")
    if device != gpu[2]:
        continue
    try:
        uid = (Path("/proc") / str(int(pid))).stat().st_uid
    except OSError:
        owners["unknown"] += 1
    else:
        owners["own" if uid == os.getuid() else "other"] += 1
result = {"targets_present": targets, "disk_available_bytes": os.statvfs("/home/thsxw").f_bavail *
          os.statvfs("/home/thsxw").f_frsize, "my_phase": state.get("phase"),
          "release_expected": state.get("release_expected"), "release_present": release_present,
          "gpu1_free_mib": int(gpu[3]), "gpu1_compute_processes": owners,
          "manifest_sha256": sha(base / "my_r3/inputs/frozen/frozen_h_manifest.jsonl"),
          "mx_initial_sha256": {name: sha(run / name) for name in
          ("initial_model_state.pt", "initial_state_record.json", "initial_state_first_forward.json")}}
print("MY_PREFLIGHT " + json.dumps(result, sort_keys=True), flush=True)
assert not any(targets.values()) and not release_present
assert state.get("phase") == "waiting_release" and state.get("release_expected")
MY_PREFLIGHT_PY
