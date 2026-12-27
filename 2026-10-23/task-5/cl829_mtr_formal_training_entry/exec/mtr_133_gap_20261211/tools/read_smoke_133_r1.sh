set -u
# CL1017-07 read-only: results of the CPU mechanics smoke in the own 133 directory. No writes.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D/smoke" || exit 3
date -Iseconds
cat smoke.log
for f in zero_syn_01.log noise_syn_a.log noise_syn_b.log noise_syn_c.log; do echo "-- $f"; [ -f "$f" ] && grep -E '^(ZERO_N2|NOISE)_' "$f" | cut -c1-900; grep -E 'Traceback|Error' "$f" | head -5; done
echo "-- noise_syn tree"; for k in n1 n1b n2; do echo "$k $(ls noise_syn/$k/w 2>/dev/null | wc -l) shards $(wc -l < noise_syn/$k/LEDGER.jsonl 2>/dev/null) lines"; done
ls noise_syn noise_syn_stop 2>&1 | head -20
echo CL1017_07_SMOKE_READ_END
