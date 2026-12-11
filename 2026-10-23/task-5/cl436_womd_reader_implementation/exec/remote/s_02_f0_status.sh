R=/home/thsxw/cl436_womd_reader
date -Ins; echo "rc=$(cat $R/f0.rc 2>/dev/null)"; tail -3 $R/f0.stderr; cat $R/f0.stdout; ls -la $R/f0 2>/dev/null
grep -E "Elapsed|Maximum resident" $R/f0.time 2>/dev/null
