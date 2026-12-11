# CL522 section 4, CANDIDATE: NOT APPROVED, NOT RUN on 142.  To be sent once, only after the reviewer approves this file's SHA:
#   python remote/ssh142.py 10.2.15.142 --script remote/hold_sums_v1.sh --timeout 60
# Effect: creates one regular file on /tmp3.  While it exists, repack_daemon.sh:27 does not write SHA256SUMS_LZF.txt, so the formal daemon's
# condition A stays False and it cannot freeze.  No process is touched; nothing is overwritten.  It uses one of the repack job slots (:22).
# Release is a separate, later, approved step: while any *.running exists the launch checker also refuses.
# Read the result from the printed word and the logged remote rc: HOLD_PLACED 0; HOLD_REFUSED 3 (nothing was created);
# HOLD_PLACED_UNVERIFIED 4 (created, but too late to be sure: report).
main() {
  T=${1:-/tmp3/thsxw_wf}
  M=$T/repack/markers
  S=$T/repack/lzf/SHA256SUMS_LZF.txt
  F=$M/HOLD_CL522.running
  nvidia-smi -L > /dev/null || { echo "HOLD_REFUSED nvidia-smi"; exit 3; }
  [ -d "$M" ] || { echo "HOLD_REFUSED no markers directory"; exit 3; }
  for p in "$S" "$S.part" "$F"; do
    if [ -e "$p" ] || [ -L "$p" ]; then echo "HOLD_REFUSED exists $p"; exit 3; fi
  done
  n=$(ls "$M" | grep -c '[.]ok$')
  if [ "$n" -ge 20 ]; then echo "HOLD_REFUSED ok=$n is already 20 or more"; exit 3; fi
  set -C
  if ! echo "CL522 hold: no sums until released by a ruling $(date -Iseconds)" > "$F"; then
    if [ -e "$F" ]; then echo "HOLD_PLACED_UNVERIFIED write failed"; exit 4; fi
    echo "HOLD_REFUSED cannot create"; exit 3
  fi
  n=$(ls "$M" | grep -c '[.]ok$')
  if [ -f "$F" ] && [ ! -e "$S" ] && [ ! -e "$S.part" ] && [ "$n" -lt 20 ]; then
    echo "HOLD_PLACED ok=$n $F"; exit 0
  fi
  echo "HOLD_PLACED_UNVERIFIED ok=$n"; exit 4
}
main "$@"
