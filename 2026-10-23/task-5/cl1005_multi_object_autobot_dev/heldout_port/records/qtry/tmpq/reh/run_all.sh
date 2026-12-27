R=/d/Codex/2026-10-23/task-5/cl1005_multi_object_autobot_dev/heldout_port/records/qtry/tmpq
REL_a=rela L_a=linea
REL_b=relb L_b=lineb
REL_c=relc L_c=linec
REL_d=reld L_d=lined
REL_e=rele L_e=linee
for k in a b c d e; do
  eval "rel=\$REL_$k; line=\$L_$k"; echo "== $k $(date -Iseconds)"
  bash $R/launch/call_$k.sh $R/reh/rel/$k.md $rel $line < /dev/null; echo "caller rc=$?"
  for i in $(seq 1 5000); do ls $R/reh/${k}_launch/*/COMPLETE $R/reh/${k}_launch/*/EVIDENCE_INCOMPLETE $R/reh/${k}_launch/*/REFUSED.txt $R/reh/${k}_launch/REFUSALS.txt 2>/dev/null | grep -q . && break; sleep 5; done
  cat $R/reh/${k}_launch/*/EXIT
done
echo "ALL ENDED $(date -Iseconds)"
