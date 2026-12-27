"""CL1185 section 1 step 1: the two-window trial again, waiting for card memory only (16,000 MiB). Made from trial243_card_01.sh by replacements that must match once; my own waiting trial is ended first (TERM to the one bash whose command line is exactly 'bash <job>/trial/trial.sh', and only while it has started no forward) and its folder renamed."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = (H / 'scripts/trial243_card_01.sh').read_bytes().decode()
stop = '''if grep -q TRIAL_START $J/trial/trial.log; then echo REFUSED_a_forward_was_started; exit 1; fi; p=""; for q in $(pgrep -u "$(id -u)" -f 'trial/trial\\.sh'); do [ "$(tr '\\0' ' ' < /proc/$q/cmdline)" = "bash $J/trial/trial.sh " ] && p="$p$q"; done
case "$p" in ''|*[!0-9]*) echo "REFUSED_pid [$p]"; exit 1 ;; esac; ps -o pid,ppid,user,lstart,cmd -p "$p"; kill -TERM "$p"; sleep 3; if tmux has-session -t "=cl1180_card" 2>/dev/null; then echo REFUSED_session_still_there; exit 1; fi; echo "STOPPED my waiting trial $p"; mv -n $J/trial $J/trial_not_started_01; test -e $J/trial && exit 1
'''
R = [('# CL1180 section 3 item 3 on 243, tmux cl1180_card: waits (60 s steps, until 22:00) until the Wayformer subset starter is gone and 8,000 MiB of card memory are free,', '# CL1185 section 1 step 1 on 243, tmux cl1180_card: ends my own waiting trial (no forward started), then waits (60 s steps, until 22:00) until 16,000 MiB of card memory are free,'),
     ('Stops nothing.\n', "Stops nothing but my own waiting trial.\n"), ('test -e $J/trial && { echo REFUSED_exists; exit 1; }; mkdir $J/trial\n', stop + 'mkdir $J/trial\n'),
     ("&& ! pgrep -f 'start60\\.py' > /dev/null && ", '&& '), ('--format=csv,noheader,nounits)" -ge 8000 ]', '--format=csv,noheader,nounits)" -ge 16000 ]'), ("TRIAL_WAIT starter [$(pgrep -f 'start60\\.py' | tr '\\n' ' ')] free", 'TRIAL_WAIT free')]
for a, b in R: assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
(H / 'scripts/trial243_card_02.sh').open('xb').write(t.encode()); print(hashlib.sha256(t.encode()).hexdigest()); print(t[:2600])
