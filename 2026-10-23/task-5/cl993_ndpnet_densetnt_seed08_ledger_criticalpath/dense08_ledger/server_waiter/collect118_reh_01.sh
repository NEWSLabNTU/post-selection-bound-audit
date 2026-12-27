nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-16 rehearsal, read-only collection on 118: the H1/H2 logs, the NAS rehearsal folders. Writes nothing.
B=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212
NR=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/dense08_handoff_rehearsal_20261212
echo "NOW $(date -Is)"
for t in H1 H2; do echo "=== LOG $t"; cat "$B/reh/$t.log" 2>&1 | cut -c1-700; done
for t in H1 H2; do if test -e "$NR/$t"; then echo "NAS_$t PRESENT"; ls -l "$NR/$t"; else echo "NAS_$t ABSENT"; fi; done
echo "=== NAS H1 handoff.json"; cat "$NR/H1/handoff.json" 2>&1 | head -40
echo "=== NAS H1 sha256"; (cd "$NR/H1" 2>/dev/null && sha256sum last.pt formal_20261008.complete.json handoff.json) 2>&1
echo "=== own tmux"; tmux ls 2>&1
