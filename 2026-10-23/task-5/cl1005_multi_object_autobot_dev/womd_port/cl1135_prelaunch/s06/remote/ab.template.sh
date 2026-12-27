W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135/s06ab
df -B1 --output=target,avail /home /mnt/evo
[ -e $D ] && { echo "STOP: exists"; exit 3; }
umask 077 && mkdir $D && cd $D && echo '__B64__' | base64 -d > s06ab.tar
[ "$(sha256sum s06ab.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf s06ab.tar && sha256sum *.py
mkdir own_a own_b
echo "== A $(date -Iseconds)"; ionice -c3 nice -n 19 /usr/bin/python3 -I -S -B a_packages.py $D/own_a $D/A.json > a.log 2>&1; echo "A rc=$?"; cat a.log
echo "== B $(date -Iseconds)"; nice -n 19 /usr/bin/python3 -I -S -B b_states.py $D/own_b $D/B.json > b.log 2>&1; echo "B rc=$?"; cat b.log
echo "== digests for the approval"; cd $W/v4 && sha256sum env.sh deploy.tar wmo_*.py wmo_sandbox.sh cl1005_core.py ../cfg_v4/config_real.json; sha256sum $W/cl1135/s03/sign/*
sha256sum $D/a.log $D/b.log $D/A.json $D/B.json; echo "end $(date -Iseconds)"
