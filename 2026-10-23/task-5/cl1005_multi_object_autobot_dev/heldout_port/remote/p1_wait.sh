# read only: wait up to 25 minutes for the end line of the pre-label program, then show its log
L=/home/thsxw/cl131/cl1005_multiobj/heldout/prelabel/a1.log
for i in $(seq 1 150); do grep -q "^rc=" $L && break; sleep 10; done
date -Iseconds; cat $L; ls -la ${L%.log}
