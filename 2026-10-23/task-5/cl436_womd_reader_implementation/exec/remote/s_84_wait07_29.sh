R=/home/thsxw/cl436_womd_reader; P=$R/preaccess07_29; WCH=$R/watch07_29
for i in $(seq 1 240); do { [ -f $P.rc ] || [ -f $WCH/gave_up ]; } && break; sleep 300; done
date -Ins; ls $WCH | tr '\n' ' '; echo
echo "seal_seen=$(cat $WCH/seal_seen 2>/dev/null) heartbeat=$(cat $WCH/heartbeat 2>/dev/null)"; cat $WCH/seal_sha256 2>/dev/null; cat $WCH/gave_up 2>/dev/null
echo "PRC07=$(cat $P.rc 2>/dev/null)"; grep -E "Elapsed|Maximum resident" $P.time 2>/dev/null
tail -c 1500 $P.out 2>/dev/null; echo; tail -c 1500 $P.err 2>/dev/null; echo
test -f $P/REAL_PREACCESS_EVIDENCE.json && { echo "== PRE07_SHA $(sha256sum $P/REAL_PREACCESS_EVIDENCE.json | cut -c1-64)"; echo "== PRE07_B64_BEGIN"; gzip -c $P/REAL_PREACCESS_EVIDENCE.json | base64 -w0; echo; echo "== PRE07_B64_END"; }
