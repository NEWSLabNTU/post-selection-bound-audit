O=/home/thsxw/cl436_womd_reader/harness_29
echo "== RC $(cat $O.rc)"; grep -E "Elapsed|Maximum resident" $O.time
echo "== EVIDENCE_SHA $(sha256sum $O/STANDIN_EVIDENCE.json | cut -c1-64)"
echo "== LISTING base/run (relative path, bytes)"
cd $O/base/run && find . -type f -printf '%P %s\n' | sort
echo "== LISTING stop cohorts run/STOP.json"
for d in $O/*/run; do test -f $d/run/STOP.json && echo "$(basename $(dirname $d)) $(tr -d '\n' < $d/run/STOP.json)"; done
echo "== ACCESS files"; find $O -name 'ACCESS_*.jsonl' -printf '%P\n' | sort
echo "== EVIDENCE_B64_BEGIN"; gzip -c $O/STANDIN_EVIDENCE.json | base64 -w0; echo; echo "== EVIDENCE_B64_END"
P=/home/thsxw/cl436_womd_reader/preaccess_29
echo "== PREACCESS_RC $(cat $P.rc)"; grep -E "Elapsed|Maximum resident" $P.time
echo "== PREACCESS_SHA $(sha256sum $P/REAL_PREACCESS_EVIDENCE.json | cut -c1-64)"
echo "== PRE_B64_BEGIN"; gzip -c $P/REAL_PREACCESS_EVIDENCE.json | base64 -w0; echo; echo "== PRE_B64_END"
