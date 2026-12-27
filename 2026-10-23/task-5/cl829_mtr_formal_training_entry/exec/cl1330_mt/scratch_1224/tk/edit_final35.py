import sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_bytes().decode('utf-8')
i = t.index('[ "$1" = q ] && one donor_try44')
t = t[:i] + '''[ "$1" = q ] && one donor_try50 "$R/rehearsal/donor_try50.py" "$V/varied_ppp" "$2" "$V/plain_03/root" "$C/donor_$$"
[ "$1" = r ] && one kept_try49 "$R/rehearsal/kept_try49.py" "$V/varied_ppp" "$2" "$C/kept_$$"
[ "$1" = s ] && run beside
if [ "$1" = u ]; then shift; one with_without49 "$R/rehearsal/with_without49.py" "$V" "$V" "$@"; one with_without49_itself "$R/rehearsal/with_without49.py" "$V" "$V" "${1%%=*}"; fi      # the second must fail
if [ "$1" = v ]; then one with_without49_spoiled "$R/rehearsal/with_without49.py" --spoiled "$V" "$V" "$2"; fi
true
'''
p.write_bytes(t.encode('utf-8'))
