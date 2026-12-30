"""Six named advisory documents from r12 and the exact timing formula. No station or protected inputs."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timedelta
import os
adv=Path(r'cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md')
content=adv.read_bytes()
print('note expected/seen','a6d50594ede8e7d8341a821b55bf0420d3d4dd116ff2ffa73db2af07d1195bed',sha256(content).hexdigest())
assert sha256(content).hexdigest()=='a6d50594ede8e7d8341a821b55bf0420d3d4dd116ff2ffa73db2af07d1195bed'
for j,line in enumerate(content.decode('utf8').splitlines(),1):
    if j not in [64,65,69,71,72,74]: continue
    n,kind,file,num,needle=line.split(' | ')
    p=Path(file[3:]);buf=p.read_bytes()
    observed=buf.decode('utf-8-sig').splitlines()[int(num)-1]
    print('reference',n,j,num,'expected',needle,'seen',observed)
    assert needle[10:-1] in observed
    print('bound',str(p),sha256(buf).hexdigest())
print('schedule estimate from note, not a calendar promise')
for f,k in [(12.6,60.6),(20.4,135.2)]:
    h=13.8+.25+f+1.25+k+7.8+.83
    print(f,k,'sum hrs',round(h,3),'with 43.1',round(h+43.1,3),'days',(h+43.1)/24, 'hypothetical midnight Jan14 minus full lead',datetime(2027,1,14)-timedelta(hours=h+43.1))
print('done')