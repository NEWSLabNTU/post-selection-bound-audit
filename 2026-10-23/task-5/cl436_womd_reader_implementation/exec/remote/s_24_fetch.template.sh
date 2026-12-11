O=/home/thsxw/cl436_womd_reader/harness___TAG__
echo "== RC $(cat $O.rc)"; grep -E "Elapsed|Maximum resident" $O.time
echo "== EVIDENCE_SHA $(sha256sum $O/STANDIN_EVIDENCE.json | cut -c1-64)"
echo "== LISTING base/run (relative path, bytes)"
cd $O/base/run && find . -type f -printf '%P %s\n' | sort
echo "== LISTING stop cohorts run/STOP.json"
for d in $O/*/run; do test -f $d/run/STOP.json && echo "$(basename $(dirname $d)) $(tr -d '\n' < $d/run/STOP.json)"; done
echo "== ACCESS files"; find $O -name 'ACCESS_*.jsonl' -printf '%P\n' | sort
echo "== EVIDENCE_B64_BEGIN"; gzip -c $O/STANDIN_EVIDENCE.json | base64 -w0; echo; echo "== EVIDENCE_B64_END"
