# Second part: the next start line, after the first was closed on the PC with 0 openings.  One whole normal run.  usage: chain_b.sh L2
. /home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/lib_s06.sh; L2=$1
trap 'touch $D/CHAIN_B_DONE' EXIT
formal
f=$(/usr/bin/nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); say "gpu0 free_mib=$f"; [[ $f =~ ^[0-9]+$ ]] && [ "$f" -ge 8192 ] || stop "card"
o=$($P $D/make_release_rehearsal.py $NOTE $L2 $CS $REG $REGSHA); r=$?; has "a second release at the same place" 3 "release file exists" $r "$o"
$P $D/make_release_rehearsal_2.py $NOTE $L2 $CS $REG $REGSHA; echo "release 2 rc=$?"
REL=$R/formal_release_2/RELEASE.json; QS=$(sha256sum $REL | cut -c1-64); A=($REL $QS $L2)
say "== refused at a gate, no report asked, the same start line again"
o=$(bash $D/call_reh_low.sh "${A[@]}"); r=$?; has "keep 1: refused at the card gate" 3 "GPU 0 has 100 MiB free" $r "$o"
o=$(bash $D/call_rehearsal.sh "${A[@]}"); r=$?; has "keep 1 and 2: the same call again, with the new start line" 0 "STARTED" $r "$o"; echo "$o"
EV=$(ls -d $R/formal_launch/2* | tail -1); echo "evidence folders: $(ls -d $R/formal_launch/2* | wc -l), this one $EV"
o=$(bash $D/call_rehearsal.sh "${A[@]}"); r=$?; has "second start while it runs" 3 "run root exists" $r "$o"
o=$($EVP again $EV $R/formal); r=$?; has "later reading while it runs" 3 "processes of this start are still there" $r "$o"
ended "$EV" 1800
is "marks" "COMPLETE" "$(ls $EV | grep -E '^(COMPLETE|EVIDENCE_INCOMPLETE)$')"
cat $EV/EXIT $EV/EVIDENCE_CHECK.txt $EV/POST_EXIT.json
o=$($EVP notstarted $R/formal standin $L2 $D/NOT_STARTED_L2_after.json); r=$?; has "the report after the run" 5 "NOT SO   the run root does not exist" $r "$o"
say "== numbers against the third version's rehearsal"; $P $D/compare_numbers.py $W/cl1135/s05/reh/formal/root $R/formal/root; echo "numbers rc=$?"
formal; say "chain b end"
