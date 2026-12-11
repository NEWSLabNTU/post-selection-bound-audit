#!/bin/bash
# CL665 writer's rehearsal of send_packet_cl665_r2.py (revision 2 of the send script): modes check and selftest on copies in a scratch folder outside the
# task folder. No request is made by either mode. Each case prints the expected outcome, then the observed exit code.
# usage: rehearse_send_check_cl665.sh <task folder> <scratch folder that does not exist yet>
set -u
T="$1"; S="$2"
mkdir "$S" || exit 9
cp "$T/send_packet_cl665_r2.py" "$T/PACKET_CL665_MTR_REPRODUCIBILITY_r4.md" "$S/"
cd "$S"
run() { echo "== case: $1 | expected exit: $2"; shift 2; "$@" 2>&1 | tail -4; echo "observed exit: ${PIPESTATUS[0]}"; }
run "selftest" 0 python3 send_packet_cl665_r2.py selftest
run "review file absent" nonzero python3 send_packet_cl665_r2.py check
printf 'x\nVERDICT: CLEAN\n' > PRE_SEND_REVIEW_CL665.md
run "single CLEAN line, pinned packet" 0 python3 send_packet_cl665_r2.py check
printf 'x\nVERDICT: REVISE\n' > PRE_SEND_REVIEW_CL665.md
run "verdict REVISE" nonzero python3 send_packet_cl665_r2.py check
printf 'VERDICT: CLEAN\nVERDICT: CLEAN\n' > PRE_SEND_REVIEW_CL665.md
run "two verdict lines" nonzero python3 send_packet_cl665_r2.py check
printf 'x\nVERDICT: CLEAN\n' > PRE_SEND_REVIEW_CL665.md
touch fable.reserved
run "an earlier reservation exists" nonzero python3 send_packet_cl665_r2.py check
mv fable.reserved moved_aside.reserved
printf ' ' >> PACKET_CL665_MTR_REPRODUCIBILITY_r4.md
run "packet with one byte appended" nonzero python3 send_packet_cl665_r2.py check
echo "files left in scratch:"; ls
