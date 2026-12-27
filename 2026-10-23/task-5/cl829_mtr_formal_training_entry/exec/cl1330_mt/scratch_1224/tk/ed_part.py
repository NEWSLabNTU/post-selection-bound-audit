from pathlib import Path
import sys
p = Path(sys.argv[1]); t = p.read_bytes().decode('utf-8')
i, j = t.index('echo "waiting for the 60 windows and the look for stops'), t.index("now; echo finished > full/FINISHED")
t = t[:i] + '''A=/home/thsxw/cl1344_full_a01/full      # the same made-up set: the generator is the same file, and the version before this one makes it there first
echo "waiting for the 60 windows and the made-up set $(date +%T)"; while [ ! -e probe/FINISHED ] || ! grep -q "^set rc" $A/console.txt; do sleep 20; done
now; $P -B -s rehearsal/programs41.py > full/programs.txt; head -1 full/programs.txt; find code -type f | wc -l; grep "^set rc" $A/console.txt
if grep -q "^set rc 0" $A/console.txt; then B=$A/base; else B=$PWD/full/base; nice -n 19 $P -B -s rehearsal/one_passes45.py set $B 5858 8 > full/set.txt 2>&1; echo "own set rc $? $(tail -1 full/set.txt) $(date +%T)"; fi
nice -n 19 $P -B -s rehearsal/one_passes45.py run $B 5858 > full/run.txt 2>&1; echo "run rc $? $(tail -1 full/run.txt) $(date +%T)"
''' + t[j:]
p.write_bytes(t.encode('utf-8'))
