import base64, hashlib, sys
d = open('preflight/preflight_real.py', 'rb').read().replace(b'\r\n', b'\n')
h = hashlib.sha256(d).hexdigest()
n = sys.argv[1]
s = '''W=/home/thsxw/cl131/cl1005_multiobj/womd; V=$W/v4; P=$W/preflight_v4_%s
[ -e $P ] && { echo "STOP: exists"; exit 3; }
mkdir -m 700 $P; echo %s | base64 -d > $P/preflight_real.py
[ "$(sha256sum $P/preflight_real.py | cut -c1-64)" = %s ] || { echo STOP digest; exit 4; }
R=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json
sha256sum $R
cat > $P/run.sh <<RUN
. $V/env.sh
cd $V
date -Iseconds
while :; do F=\\$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); [ "\\$F" -ge 8192 ] && break; sleep 30; done
echo "card free_mib=\\$F"
ionice -c2 -n7 nice -n 19 python -B $P/preflight_real.py $V $W/cfg_v4/config_real.json $W/cfg_v4/config_standin.json $W/rehearsal_v4/full/root/RESULTS_MAIN.json $P/out $(sha256sum $R | cut -c1-64); echo "\\$(date -Iseconds) preflight rc=\\$?"
RUN
bash -n $P/run.sh || exit 4
nohup setsid bash $P/run.sh > $P/run.log 2>&1 < /dev/null &
sleep 75; cut -c1-500 $P/run.log
''' % (n, base64.b64encode(d).decode(), h)
open('remote/w_preflight_%s.sh' % n, 'w', newline='\n').write(s)
print(h)
