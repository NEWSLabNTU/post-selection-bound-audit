nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s03
df -B1 --output=target,avail /home /mnt/evo
[ -e $D ] && { echo "STOP: exists"; exit 3; }
umask 077 && mkdir $D && cd $D && echo '__B64__' | base64 -d > s03.tar
[ "$(sha256sum s03.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf s03.tar && sha256sum *.py *.sh *.md
mkdir own_a own_b sign
echo "== A $(date -Iseconds)"; ionice -c3 nice -n 19 /usr/bin/python3 -I -S -B a_packages.py $D/own_a $D/A.json > a.log 2>&1; echo "A rc=$?"; cat a.log
echo "== B $(date -Iseconds)"; nice -n 19 /usr/bin/python3 -I -S -B b_states.py $D/own_b $D/B.json > b.log 2>&1; echo "B rc=$?"; cat b.log
echo "== C $(date -Iseconds)"; cp SIGNATURE_CL1146_MULTIOBJ_WOMD_SIGN_SHEET_r2.md sign/; bash c_place.sh $D/sign > c.log 2>&1; echo "C rc=$?"; cat c.log
sha256sum a.log b.log c.log A.json B.json; echo "end $(date -Iseconds)"
ps -u thsxw -o pid,args | grep "cl1005_multiobj" | grep -v "grep\|bash -s" | cut -c1-160
