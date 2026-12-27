# Read-only probe of the r07 supervisor's readings on 241 (research 11, 2026-12-24): runs the exact supervisor text
# (digest __SUP_SHA__) with SUP_PROBE=1, which prints disk, memory, the core choice, the peers-wait lanes, one 20 s S5
# lane reading, the mean parsing and comparison, the chain-end test on three cases and the root names, then exits.
# Writes nothing, starts nothing, signals nothing (the one TERM line of the supervisor text is not reached in probe mode;
# sent with ssh_log.py --allow-term-own because the text holds it).
set -u
date '+PROBE_START %F %T %z'
SUP_PROBE=1 bash <<'SUPEOF'
__SUP__SUPEOF
echo "PROBE_RC $?"
date '+DATE %F %T %z'
