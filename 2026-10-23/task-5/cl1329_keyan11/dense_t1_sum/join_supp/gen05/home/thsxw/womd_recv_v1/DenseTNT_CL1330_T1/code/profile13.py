"""DenseTNT A. Only public keys and administrative evidence at the PC."""
import hashlib,json,re
def need(ok):
    if not ok:raise ValueError('HOLD')
def pinned(x):need(isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x))
def ident(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()).hexdigest()
A,I='B3-source','B3-intake'
SEEDS=(20261006,20261007,20261008)
PROFILE='DenseTNT-CL1313-LAB-R9'
LIMITS=(9676711982+8+8388608+8192,2*(8+1024+8192))
FOLLOW='81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493'
SAMPLE='65b9b746bcd663b89ecabc7334ef63c550762a5188ed8a017e8a75874f2e27c3'
SEALED='f980ac9584bff4c93a1bb6a5872a42f582503f3c6681aa747589ec10766edf93'
VAULT='77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1'
HOME='4bf88e7516610117918452d2751989f521852d116f3f68e781276ed27a244981'
CHECK='a2df3865be901d62f752b1487d9ce9c0362887c27206f8641289efef7753d4cd'
BASE='/home/thsxw/labdrive_home/CL1313_private.ZJKolBez/DenseTNT_AB'
ROUTE=ident(dict(profile=PROFILE,authority=FOLLOW,sample=SAMPLE,endpoint=SEALED,vault=VAULT,root=BASE,home=HOME,review=CHECK,
                 source='thsxw@10.2.15.118',intake='thsxw@10.4.42.241',seeds=list(SEEDS),limits=list(LIMITS)))
def spec(pair,s,seconds):
    pinned(pair)
    need(s in SEEDS and type(seconds) is int and 0<seconds<=86400)
    return dict(route=ROUTE,profile=PROFILE,pair=pair,seed=s,seconds=seconds,limits=list(LIMITS))
def valid(x,role,expected):
    need(set(x)=={'spec','source','keys'} and x['source'] is (role==A))
    need(x['spec']==expected and isinstance(x['keys'],str) and re.fullmatch('[0-9a-f]{128}',x['keys']))
