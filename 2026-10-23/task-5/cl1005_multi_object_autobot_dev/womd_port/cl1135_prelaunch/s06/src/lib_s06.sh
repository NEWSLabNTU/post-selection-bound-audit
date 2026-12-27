# Shared by the two chains of this round.  call_formal.sh, make_release.py and shared_log.py (formal) are not run.
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135/s06; V=$W/v4; R=$D/reh
REG=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json; REGSHA=6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588
NOTE=$D/NOT_A_RULING.txt; CS=$(sha256sum $D/config_reh.json | cut -c1-64)
umask 077
P="/usr/bin/python3 -I -S -B"; EVP="$P $D/wmo_evidence.py"
say() { echo "$(date -Iseconds) $*"; }
stop() { say "CHAIN STOP: $*"; exit 1; }
py() { ( . $V/env.sh && cd $V && ionice -c2 -n7 nice -n 19 python -B "$@" ); }
is() { echo "$1 | expected [$2] | observed [$3] | $([ "$2" = "$3" ] && echo OK || echo DIFFERENT)"; }
has() { echo "$1 | expected rc=$2 and [$3] | observed rc=$4 [$(echo "$5" | tail -4 | tr '\n' ';' | cut -c1-400)] | $([ "$4" -eq "$2" ] && [[ $5 == *"$3"* ]] && echo OK || echo DIFFERENT)"; }
ended() { local i; for i in $(seq 1 "$2"); do { [ -e "$1/COMPLETE" ] || [ -e "$1/EVIDENCE_INCOMPLETE" ]; } && break; sleep 2; done; sleep 3; }
folder() { ls -d $D/$1/formal_launch/2*; }
look() { ( cd "$1" && find . -path './again_*' -prune -o -type f -printf '%P %m %s %T@\n' | LC_ALL=C sort; find . -path './again_*' -prune -o -type f -exec sha256sum {} + | LC_ALL=C sort ) | sha256sum | cut -c1-64; }
formal() { is "names that begin with formal in the work folder" "" "$(ls $W | grep '^formal' | tr '\n' ' ')"; }
labels() { ps -eo args | grep '^python -B wmo_label.py' | grep -c "$1"; }        # label processes of this run root
fresh() {  # CALLER REL REL_SHA LINE: a new folder made by the common file's own function, as the outer call makes it; prints folder and token
  ( eval "$(sed -n '/^# ---- literals/,/^COMMON=/p' $1)"; . "$COMMON"; ME=$1; REL=$2; REL_SHA=$3; LINE_SHA=$4; wmo_folder; echo "$EV $TOKEN" ); }
