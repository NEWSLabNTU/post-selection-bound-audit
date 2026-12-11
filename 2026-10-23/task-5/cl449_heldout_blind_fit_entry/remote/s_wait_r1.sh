R=/home/thsxw/cl131/cl449_blindfit/rehearsal_v3
for i in $(seq 1 40); do grep -q "launch R1" $R/queue.log 2>/dev/null && break; grep -q REFUSED $R/queue.log 2>/dev/null && break; sleep 15; done
cat $R/queue.log; ls -la $R/bindings; date -Iseconds
