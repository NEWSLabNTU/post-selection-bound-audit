import sys,re
sys.stdout.reconfigure(encoding="utf-8")
t=open(sys.argv[1],encoding='utf-8').read().split('\n- ')
for x in t[1:]:
    if re.search(sys.argv[2],x,re.I): print('- '+x.split('\n')[0][:170])
