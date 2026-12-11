N=/home/thsxw/cl131/cl254_trainbias
for i in $(seq 1 50); do test -f $N/pack/pack.rc && break; sleep 10; done
date -Iseconds; echo "pack.rc: $(cat $N/pack/pack.rc 2>/dev/null)"; cat $N/pack/pack.stdout; tail -n 5 $N/pack/pack.stderr | cut -c1-500; ls -la $N/pack
