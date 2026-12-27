from provision26 import *
from decimal import Decimal as Z
a=json.loads(authenticated(9749))
b={row.split(' ',1)[0]:json.loads(row.split(' ',1)[1]) for row in t(log(9748)).splitlines() if ' {' in row}
i=Z(str(a['cache']['init_seconds']))
dt=Z(a['at_ns']-a['cache']['at_ns'])/10**9
limit=(Z(165600)-i)/Z('133.5')
print('I / G ceiling in s',i,limit)
print('cache age scenario only, not G',dt,dt/limit,100*(1-limit/dt),'%')
print('refit window-index tuples',3*2*5*5*3247*8,'no timing inference')
print('fits avoided',3*(60+15),'per group, over full grid',107*225)
m=b['K6_a02']
banks=sum(x[0] for x in m['cache_sizes_allocated'])
anon=int(m['counters']['RssAnon'].split()[0])*1024
used=m['counters']['VmRSS']
floor=74832956439+30*2**30+1
memory=int(b['capacity']['memory']['MemAvailable'].split()[0])*1024
print('memory, base HP, shortfall',memory,floor,floor-memory)
print('anon, banks, release scenario surplus',anon,banks,memory+anon+banks-floor, 'not confirmed')
print('WF+4+K6 balance provision',(98*2**30-anon-banks),'remaining',memory-(98*2**30-anon-banks),'GPU estimate slack',23576-14336,'MiB')
print('disk before other commitments and slot block, max other byte allowance',b['output']['avail'],b['output']['avail']-2**31)
print('MTR06 actions left',3150786-2779184,'MTR07 left',3150786-1459253)
for k,n in [(5159,2779184),(2603,1459253)]:print(k,100*n/3150786)
print('time',datetime.datetime.now().astimezone().isoformat())
