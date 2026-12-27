from c13 import *
import ast,hashlib
L=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1313_dense/lab/standalone'
def sha(b):return hashlib.sha256(b).hexdigest()
f=L/'sample_receipt.txt'
assert h(f)=='65b9b746bcd663b89ecabc7334ef63c550762a5188ed8a017e8a75874f2e27c3'
assert h(L/'sample_pins.txt')=='355d0dba6ba25739523130704d0997da99521dc6562399f17aea1d0cc2131cfc'
pins=claims(L/'sample_pins.txt')
assert len(pins)>=5 and all(h(x)==d for x,d in pins.values())
log=t(f).splitlines()
assert len(log)==8 and 'newslab-118-server thsxw' in log[3] and 'newslab-server-241 thsxw' in log[4]
assert all(l.split(' ',1)[1]=="outer 0 stderr bytes 0 sha "+sha(b'')+" b''" for l in log[6:])
a,b=ast.literal_eval(log[5].split(' observed ')[1].replace('} {','}, {'))
assert a==b and len(a['ciphertext'])==2 and a['drive']['bundles']==3
msg=b'DenseTNT CL1313 public sample only\n'
ack=b'ack '+sha(msg).encode('ascii')
assert a['payload']==sha(msg) and a['bytes']==len(msg) and a['ack']==sha(ack)
for v in (a['channel'],*a['ciphertext'],a['drive']['digest']):assert len(bytes.fromhex(v))==32
n=sum(len(b)+64+2*(13+16) for b in [b'ready',msg,ack])
assert n==474==a['drive']['bytes']
print(len(pins),'pins; both ends match. 5+35+68+192+174 =',n,'bundle bytes only. Both SSH rc 0, stderr empty.')
print('PC L60 refused at 442. Original refusal retained. L62 PC EOF not observed. No public keys retained for independent channel derivation. Server pair close and matching channel reported. This reconciles the sample only. No replay, payload or issuance.')
