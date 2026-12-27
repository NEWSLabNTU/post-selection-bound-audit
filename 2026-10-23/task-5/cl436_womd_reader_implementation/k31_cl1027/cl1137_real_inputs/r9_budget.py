from pathlib import Path
import struct
p=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1118_inputs/FACTS_CL1118_r2.tsv')
s=[l.split('\t') for l in p.read_text(encoding='utf8').splitlines() if '\tledger bytes\t' in l]
print('dense',[(l[1],l[3]) for l in s], 'expected three ledgers')
assert len(s)==3
n=5858+148468*2+2996460
b=struct.calcsize('<IB366d')
print('actions',n,'expected 3299254','bytes/row',b,'expected 2933')
assert n==3299254 and b==2933
print('per seed',b*n,'expected 9676711982','three',b*n*3,'six',b*n*6,'GiB',b*n*6/2**30)
assert b*n==9676711982
print('full dense',sum(int(l[3]) for l in s),'expected',28961202176*3)
assert sum(int(l[3]) for l in s)==28961202176*3
print('PASS')
