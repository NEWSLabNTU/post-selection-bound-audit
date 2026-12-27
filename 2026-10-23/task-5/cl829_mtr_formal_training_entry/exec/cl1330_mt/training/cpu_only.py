from pathlib import Path
import os
src=Path(__file__).with_name('follow_cpu.py').read_text()
exec(src[src.index('def live_cpu'):src.index('rows=subprocess.check_output')])
os.getloadavg=lambda:(65,0,0)
for name,idle,wa,swap,result in [('headroom',59,3,0,True),('no_headroom',4,79,0,False),('swap',52,3,1,False)]:
 rows=['','id wa si so bi bo','80 7 0 0 1 1']+[f'{idle} {wa} {swap} 0 2808 43180']*3
 try:live_cpu(rows,24);passed=True
 except SystemExit:passed=False
 assert passed==result
 print(name,passed)
