"""usage: python -I -B make_send08.py"""
import hashlib
from pathlib import Path
sha = lambda b: hashlib.sha256(b).hexdigest()
t = '''set -eu
# 241, CL1191 section 2: places the waiter of seed 08 outside its package, looks once at the real log (reading only) and arms only when the answer is "not over". No labels, deletes nothing
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; D=$X/s08_wait_r2; echo "SEND $(date -Iseconds)"; grep -nE ' ZQ_START |^RUN_241_END' $X/run_s06/queue.log | cut -c1-120; tmux ls | grep -E 'mtr06_gpu1_run|mtr08' ; mkdir $D; cd $D
'''
for n in ("wait_241_s08_r2.py", "wait_rounds_s08.sh", "arm_241_s08_r5.sh", "look_s08.py"):
    b = Path(n).read_bytes(); assert b"\r" not in b and b.endswith(b"\n") and b"\nFILEEND" not in b
    t += "cat > %s <<'FILEEND'\n%sFILEEND\n[ \"$(sha256sum < %s | cut -d' ' -f1)\" = %s ]\n" % (n, b.decode(), n, sha(b))
t += '''echo DIGESTS_OK; bash -n wait_rounds_s08.sh; bash -n arm_241_s08_r5.sh
a=$(cd /; /usr/bin/python3 -I -B $D/look_s08.py); echo "$a"
case "$(echo "$a" | grep '^LOOK NEW ')" in "LOOK NEW | seed 06 is not over (running) "*) ;; *) echo "NOT_ARMED the answer is another one"; exit 3 ;; esac
bash $D/arm_241_s08_r5.sh; tmux ls | grep mtr; echo "SEND_END $(date -Iseconds)"
'''
Path("send_s08.sh").write_bytes(t.encode()); print(sha(t.encode()), "send_s08.sh"); print(sha(Path("look_s08.py").read_bytes()), "look_s08.py")
