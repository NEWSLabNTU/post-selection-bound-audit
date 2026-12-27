W=/home/thsxw/cl131/cl1005_multiobj/womd; S=$W/cl1135/s06; D=$W/cl1135/s06ab_launch
date -Iseconds; hostname; nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
df -B1 --output=target,avail /home /mnt/evo
[ -e $S/call_formal.sh ] && { echo "STOP: call_formal.sh exists"; exit 3; }
[ -e $D ] && { echo "STOP: exists"; exit 3; }
umask 077 && mkdir $D && cd $D && echo '__B64__' | base64 -d > f1.tar
[ "$(sha256sum f1.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf f1.tar && cp call_formal.sh $S/call_formal.sh && bash -n $S/call_formal.sh || { echo "STOP: placing"; exit 4; }
bad=0
eq() { h=$(sha256sum "$2" | cut -c1-64); [ "$h" = "$1" ] && r=OK || { r=DIFFERENT; bad=1; }; echo "digest $r $h $2"; }
eq 36e874b9afbff46b9729214322039c9155c98e47c814ca88547cee676dd0c7f5 $S/call_formal.sh
eq 0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d $S/wmo_start_common.sh
eq c83294c81a6bdb31a3add2db8631dbba0debd04fec1c389e893b9d9cdc14b0bb $S/wmo_evidence.py
eq ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef $S/verify_release.py
eq eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721 $W/cl1135/s03/sign/make_release_filled_85f3acd5.py
eq 85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af $W/cl1135/s03/sign/SIGNATURE_CL1146_MULTIOBJ_WOMD_SIGN_SHEET_r2.md
eq a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425 $W/v4/env.sh
eq c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73 $W/v4/deploy.tar
eq 60711482a0bf1425452b24aecbd4159a756d823b0278e89eb07cd4159e51107a $W/v4/wmo_label.py
eq 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77 $W/cfg_v4/config_real.json
eq 6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588 /home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json
eq 2279356fddfe64141f403be4be553bf5b863a4eadeefce46a48b15d32824478a $D/a_packages.py
eq 5f0f6a96f39e7e9eb0441f670b2e313331ad3a0e1b4c5d2eef2f04387b76c255 $D/b_states.py
mkdir own_a own_b
ionice -c3 nice -n 19 /usr/bin/python3 -I -S -B a_packages.py $D/own_a $D/A.json > a.log 2>&1; a=$?; echo "A rc=$a"; cat a.log
nice -n 19 /usr/bin/python3 -I -S -B b_states.py $D/own_b $D/B.json > b.log 2>&1; b=$?; echo "B rc=$b"; cat b.log
[ $a = 0 ] && [ $b = 0 ] && grep -q '^A PASS$' a.log && grep -q '^B PASS$' b.log || bad=1
for x in 762449122ed7b5d10cd0fd6c3036ceb7ca9379a0c3a6c5369a4e1b6b66a31fc6 eb566b417665829d9ebd7d5cd91a0cf79d4c6bfe3730243ba824f943bb8c1c06; do grep -q "\"$x\"" a.log && echo "tree digest OK $x" || { echo "tree digest DIFFERENT $x"; bad=1; }; done
grep -q '"763bf2f73292a242500ce75c52280475e2e0e951724d337ff194508f8dfb0e30"' b.log && echo "states digest OK" || { echo "states digest DIFFERENT"; bad=1; }
x=$(ls $W | grep '^formal'); echo "names that begin with formal: [$x]"; [ -z "$x" ] || bad=1
tmux has-session -t =wmo_womd_formal 2>/dev/null && { echo "tmux session there"; bad=1; } || echo "no tmux session wmo_womd_formal"
echo "GPU0 processes before"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read -r p m; do echo "pid=$p user=$(ps -o user:20= -p $p) used=$m"; done
g=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); e=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' '); r=$(awk '/^MemAvailable:/{print $2}' /proc/meminfo)
echo "gates gpu0_free_mib=$g evo_bytes=$e ram_kb=$r"
[ "$g" -ge 8192 ] && [ "$e" -ge 70000000000 ] && [ "$r" -ge 25165824 ] && echo "GATES OK" || echo "GATES NOT MET"
[ $bad = 0 ] && echo "STEP 1 ALL AS APPROVED" || echo "STEP 1 STOP"
date -Iseconds
