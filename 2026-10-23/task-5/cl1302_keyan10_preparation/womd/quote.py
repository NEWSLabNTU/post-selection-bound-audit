from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
h0,h1=[float(row('G09',i).split('\t')[1]) for i in [3,4]]
t=float(row('G09',4).split('\t')[2])
r=float(row('D48',6).split('\t')[3])
items=[('train',h0,'G09 L3'),('main and train',h1,'G09 L4'),('main and train wall',t,'G09 L4'),
       ('additional',h1-h0,'G09 L5'),('R9',r,'D48 L6'),('sequential wall',t+r,'sum'),
       ('storage',float(row('G09',4).split('\t')[6])/1e9,'G09 L4'),('R9 size',float(row('G09',4).split('\t')[4])/1e9,'G09 L4')]
table('womd/QUOTED.tsv',[('name','display','source')]+[(k,format(v,'.2f'),q) for k,v,q in items])
print([(k,format(v,'.2f')) for k,v,q in items])
