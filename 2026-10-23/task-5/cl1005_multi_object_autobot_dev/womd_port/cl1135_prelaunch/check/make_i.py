import base64, hashlib
b = open('code/diag_p2.py', 'rb').read().replace(b'\r\n', b'\n'); h = hashlib.sha256(b).hexdigest()
open('remote/i_diag_p2.sh', 'x', encoding='utf-8', newline='\n').write('''date -Iseconds
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135; umask 077
[ -e $D/diag_p2.py ] && { echo STOP exists; exit 3; }
echo %s | base64 -d > $D/diag_p2.py; sha256sum $D/diag_p2.py
. $W/v4/env.sh; cd $W/v4
ionice -c2 -n7 nice -n 19 python -B $D/diag_p2.py $W/v4 $W/cfg_v4/config_real.json 100 > $D/diag_p2.log 2>&1; R=$?; echo "rc=$R"; tail -40 $D/diag_p2.log | cut -c1-700
''' % base64.b64encode(b).decode()); print(h)
