R=$PWD/tmpq; mkdir -p $R/reh; tmux() { :; }; sleep() { :; }
L_a=linea; REL_a=rela
L_b=lineb; REL_b=relb
L_c=linec; REL_c=relc
L_d=lined; REL_d=reld
L_e=linee; REL_e=rele
{ echo "R=$R"; for k in a b c d e; do eval "echo REL_$k=\$REL_$k L_$k=\$L_$k"; done; cat <<'X'
for k in a b c d e; do
  eval "rel=\$REL_$k; line=\$L_$k"; echo "== $k $(date -Iseconds)"
  bash $R/launch/call_$k.sh $R/reh/rel/$k.md $rel $line < /dev/null; echo "caller rc=$?"
  for i in $(seq 1 5000); do ls $R/reh/${k}_launch/*/COMPLETE $R/reh/${k}_launch/*/EVIDENCE_INCOMPLETE $R/reh/${k}_launch/*/REFUSED.txt $R/reh/${k}_launch/REFUSALS.txt 2>/dev/null | grep -q . && break; sleep 5; done
  cat $R/reh/${k}_launch/*/EXIT
done
echo "ALL ENDED $(date -Iseconds)"
X
} > $R/reh/run_all.sh
cat $R/reh/run_all.sh
tmux new-session -d -s ho_reh_queue "bash $R/reh/run_all.sh 2>&1 | tee $R/reh/run_all.log"
sleep 60; cat $R/reh/run_all.log
