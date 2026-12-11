#!/bin/bash
# Local rehearsal (own tool) of the fm() name filter, taken verbatim from the script given as $1.
# Cases: a recording-shaped token must be masked; a protected-word line must be dropped; a plain line kept;
# two tokens on one line both masked (line counted once). Prints observed vs expected; exit 1 on any mismatch.
set -u
export LC_ALL=C
eval "$(sed -n '/^fm() {/,/END {/p' "$1")"
fail=0
chk() { if [ "$2" = "$3" ]; then echo "PASS $1 | observed: $2"; else echo "FAIL $1 | observed: $2 | expected: $3"; fail=1; fi; }
out=$(printf 'a/2000.01.01.00.00.00_veh-0_00001.db\nsecret_split_name\nplain line\nb 2001.02.03.04.05.06_veh-12 c 2002.02.03.04.05.06_veh-7\nTRUTH x\n' | fm)
chk masked_one "$(printf '%s\n' "$out" | sed -n 1p)" 'a/<REC>_00001.db'
chk plain_kept "$(printf '%s\n' "$out" | sed -n 2p)" 'plain line'
chk masked_two "$(printf '%s\n' "$out" | sed -n 3p)" 'b <REC> c <REC>'
chk summary "$(printf '%s\n' "$out" | sed -n 4p)" '   [filter: dropped 2 protected-word lines; masked recording ids on 2 lines]'
chk line_count "$(printf '%s\n' "$out" | wc -l | tr -d ' ')" '4'
exit $fail
