W=/home/thsxw/cl131/cl1005_multiobj/womd/rehearsal_v4
date -Is
ls -la $W $W/*/ | cut -c1-160 | head -60
for d in $W/*/; do echo "=== $d"; grep -n 'child_' $d/stdout.txt | cut -c1-260 | head -40; done
echo "=== recovery errors"; for f in $W/*/root/work/child.err; do echo "--- $f"; grep -n -i 'error\|crash\|exit' $f | cut -c1-300 | head; done
