from pathlib import Path
import sys,hashlib,math,json
from decimal import Decimal as D
pins={"Speed":["cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"BC":["cl1329_keyan11/b2_1226/b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],"u2cross":["cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md","b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1"],"Wread":["cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json","1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6"],"r259":["cl259_direction_prior_selection_controls/REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"],"ur2receipt":["cl_mainline_private_20261226/menu_signal_20261226/CLAIMS_TRANSFER_AND_SIGNAL_20261226_r2.txt","7979be619e8c5f900fed1841206cc0e24a678965d571e36efe97f86896d84171"],"mpr2":["cl_mainline_private_20261226/menu_signal_20261226/TRANSFER_AND_SIGNAL_20261226_r2.md","a87da40e0fc53e39b5433391e8dcd1cbb7848c392942d2c6fa8de8afeb546ac4"],"u2crec":["cl_mainline_threeway_20261226/CLAIMS_JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226_2.txt","eb32ae81df6f61bc181b2b6631473874daecf8dccd2c711b85900796ae837d00"],"u2new":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md","f711bb574d2b102bb47cdcdf3430b850da7c5d06d8b5de0630353606306fc529"]}
def ck(t,x,y):
    print(t,'observed',x,'expected',y)
    if x!=y:raise ValueError(t)
print(sys.version)
r=Path(__file__).resolve().parents[2]
d={}
for k,(f,h) in pins.items():
    p=(r/f).read_bytes()
    ck('sha256 '+k,hashlib.sha256(p).hexdigest(),h)
    d[k]=p.decode('utf-8-sig')
for a,b in [('ur2receipt','mpr2'),('u2crec','u2new')]:
    ck(a+' last',d[a].strip().splitlines()[-1],'RESULT: PASS')
    ck(a+' bound','draft sha256 after fill: '+pins[b][1] in d[a],True)
def row(k,i):return [a.strip() for a in d[k].splitlines()[i-1].strip().strip('|').split('|')]
r=row('Speed',155)
n,n1,miss,home,other,m=map(D,r[:6])
slots=D(row('u2cross',94)[2])
ck('support',n,D(row('u2cross',94)[1].replace(',','')))
ck('all donors',n1,n)
ck('missing',miss,0)
ck('donor replaceable',r[6],'yes')
ck('31 slots',slots,31)
ck('counted windows with unequal counts, not unequal products only', 'nR[has] != nR[donor[has]]' in d['BC'].splitlines()[1131],True)
print('different',m,'fraction',m/n,'same',n-m,'mean donor minus own',other-home,'mean ABS difference lower if complete 31 by L',slots*m/n)
print('mean positive difference lower, negative magnitude lower, rounding worst case margin .01 on difference',((slots*m/n)+other-home-D('.01'))/2,((slots*m/n)-other+home-D('.01'))/2)
read=json.loads(d['Wread'])
for t,target in read['step1a']['targets'].items():
    print('AB WOMD ordinary T',t,target['ordinary']['T'])
for i in (28,43,51,53,54,65,66,67,69):
    print('dev',i,row('r259',i)[:3])
print('RESULT: PASS')