"""DenseTNT A. PC may carry public offers, administrative hashes and encrypted frames only."""
import hashlib,json,re
def need(ok):
    if not ok:raise ValueError('HOLD')
def pinned(x):need(isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x))
def ident(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()).hexdigest()
A,I='B3-source','B3-intake'
SEEDS=(20261006,20261007,20261008)
PROFILE='DenseTNT-CL1313-PC-MEM-R9'
LIMITS=(9676711982+8+8388608+8192,2*(8+1024+8192))
FOLLOW='81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493'
SAMPLE='394f5ebf2c4316f4dbdb63485168d2735a9f65e1c0ec0d851c19338cde114ad2'
SEALED='f980ac9584bff4c93a1bb6a5872a42f582503f3c6681aa747589ec10766edf93'
RELAY='7340cb1eafc93c8d1da6936d652f4fb0a8a26cdab7a77cfb693febd885bee86d'
ROUTE=ident(dict(profile=PROFILE,authority=FOLLOW,sample=SAMPLE,endpoint=SEALED,relay=RELAY,
                 source='thsxw@10.2.15.118',intake='thsxw@10.4.42.241',seeds=list(SEEDS),limits=list(LIMITS)))
def spec(pair,s,seconds):
    pinned(pair)
    need(s in SEEDS and type(seconds) is int and 0<seconds<=86400)
    return dict(route=ROUTE,profile=PROFILE,pair=pair,seed=s,seconds=seconds,limits=list(LIMITS))
def valid(x,role,expected):
    need(set(x)=={'spec','source','keys'} and x['source'] is (role==A))
    need(x['spec']==expected and isinstance(x['keys'],str) and re.fullmatch('[0-9a-f]{128}',x['keys']))
