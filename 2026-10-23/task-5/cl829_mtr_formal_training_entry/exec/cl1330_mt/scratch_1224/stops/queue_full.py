import sys
a, b = sys.argv[1:]
t = open(a, encoding='utf-8', newline='').read()
old = 'now; $P -B -s rehearsal/programs41.py > full/programs.txt;'
assert t.count(old) == 1 and '\r' not in t
t = t.replace(old, 'echo "waiting for the end of the look for stops, so that the disk is not shared $(date +%T)"; while [ ! -e /home/thsxw/cl1344_stops_a01/MANY_DONE ]; do sleep 20; done\n' + old)
open(b, 'w', encoding='utf-8', newline='').write(t)
print('ok')
