date -Iseconds
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
V=/home/thsxw/cl131/cl248_fwdinfo/v2; cd $V; for f in tests.rc replay.rc dry.rc stage1.started stage1.done; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -4 tests.log; tail -8 replay.stderr; tail -15 dry.stderr; grep -E "Elapsed|Maximum resident" replay.time dry.time 2>/dev/null; ls -la dry_out replay_out 2>/dev/null
