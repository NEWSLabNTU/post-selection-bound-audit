"""Rounded display estimates from BUDGET, prior record and a planning allowance."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
def v(i):return float(row('X07',i).split('\t')[3])
data=[('output GB',v(14)/1e9,'L14'),('single ledger + cache per seed GB',(v(2)/3+v(3))/1e9,'L2/3+L3'),('top RAM GB',v(15)/1e9,'L15'),('restricted GB',v(20)/1e9,'L20')]
data.extend(('time estimate',v(i),'L%d'%i) for i in (25,26,23,24,27,28,29,30))
data.append(('retired estimate',float(re.search(r'旧 ([\d.]+) 卡时',row('L01',46))[1]),'L01:46'))
data.append(('assumed review days',4/8,'planning assumption, 4 hours at 8 per day'))
table('auto/QUOTED.tsv',[('measure','as printed','source')]+[(k,format(x,'.1f' if i in (1,13) else '.2f'),r) for i,(k,x,r) in enumerate(data)])
