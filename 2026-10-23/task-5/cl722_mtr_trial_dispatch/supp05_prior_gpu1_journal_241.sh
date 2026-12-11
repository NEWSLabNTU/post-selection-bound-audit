set -euo pipefail
nvidia-smi -L
date -Ins
printf 'SUPP05_HISTORY_START 3236535 1000090 22:14:55-22:56:03\n'
journalctl --quiet --no-pager --since '2026-11-29 22:14:55' --until '2026-11-29 22:56:03' \
    --output=json --output-fields=_PID,_UID,_COMM,_EXE,_CMDLINE -n 5 _PID=3236535 _UID=1000090
printf 'SUPP05_HISTORY_END\n'
date -Ins
