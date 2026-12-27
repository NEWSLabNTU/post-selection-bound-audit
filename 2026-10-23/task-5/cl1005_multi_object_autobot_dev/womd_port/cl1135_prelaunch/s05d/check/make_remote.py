import base64, hashlib
a, b = open('src/try_points.py', 'rb').read(), open('../s05/stage/shared_log_rehearsal.py', 'rb').read()
t = '''set -u
umask 077
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135/s05; N=$W/cl1135/s05d
date -Iseconds; df -B1 --output=avail $W | tail -1
(cd $D && sha256sum wmo_evidence.py wmo_start_common.sh)
mkdir $N || exit 3
echo %s | base64 -d > $N/try_points.py
echo %s | base64 -d > $N/shared_log_rehearsal.py
sha256sum $N/*.py
nice -n 19 /usr/bin/python3 -I -S -B $N/try_points.py $D $N/out $N/shared_log_rehearsal.py; echo "rc=$?"
(cd $D && sha256sum wmo_evidence.py wmo_start_common.sh)
echo "== env.sh"; sha256sum $W/v4/env.sh; stat -c '%%y' $W/v4/env.sh; wc -l $W/v4/env.sh; grep -nE 'set |shopt|setsid|exec' $W/v4/env.sh; echo "grep rc=$?"
type -a setsid; echo "names that begin with formal: [$(ls $W | grep '^formal')]"
date -Iseconds
''' % (base64.b64encode(a).decode(), base64.b64encode(b).decode())
open('remote/r1_try.sh', 'x', encoding='utf-8', newline='\n').write(t)
print(hashlib.sha256(a).hexdigest(), hashlib.sha256(b).hexdigest())
