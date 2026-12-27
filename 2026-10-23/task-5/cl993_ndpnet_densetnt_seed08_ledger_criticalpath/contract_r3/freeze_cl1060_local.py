from hashlib import sha256
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
target=here.parent/'contract_r3_frozen'
sources=(
 ('WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md','WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md','e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd','f9c5a19c8436fe616ecf20b77c31b0b7714e3fec1b00990c33e4369ba374e0c5'),
 ('R1_READER_SPEC_CANDIDATE_CL1057.md','R1_READER_SPEC_R3_FROZEN.md','90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166','8e6e61967fd8cfa3ce15ad572e925baa370b8789e8dfc9c0b8d272aaf678614b'),
)
def require(ok,note):
 if not ok: raise ValueError(note)
def h(data): return sha256(data).hexdigest()
def match(data,want):
 require(h(data)==want,'SHA256 mismatch')
def vacant(p):
 require(not(p.exists() or p.is_symlink()),'destination exists; refuse overwrite')
def rejects(f,token):
 try: f()
 except ValueError as e: require(token in str(e),'wrong negative cause'); print('REJECT',token)
 else: raise ValueError('negative accepted: '+token)
def snapshot():
 work=[]
 for old,new,expected,expected_receipt in sources:
  p=here/old; r=here/('CLAIMS_'+p.stem+'.txt')
  data=p.read_bytes(); rec=r.read_bytes()
  match(data,expected);match(rec,expected_receipt)
  lines=rec.decode('utf8').splitlines()
  require(lines.count('RESULT: PASS')==1 and 'draft sha256 after fill: '+expected in lines,'pass receipt mismatch')
  work.append((new,data,expected,h(rec)))
 return work
before=snapshot()
for new,data,expected,_ in before:
 print('PREFLIGHT',new,expected)
rejects(lambda:match(bytes((before[0][1][0]^1,))+before[0][1][1:],before[0][2]),'SHA256 mismatch')
rejects(lambda:vacant(here/sources[0][0]),'refuse overwrite')
vacant(target)
require(target.resolve().parent==here.parent.resolve(),'outside task directory')
target.mkdir(exist_ok=False)
for new,data,expected,_ in before:
 p=target/new
 with p.open('xb') as f:f.write(data)
 after=p.read_bytes()
 match(after,expected)
 require(after==data,'byte inequality')
 print('FROZEN_MATCH',new,expected)
require(snapshot()==before,'source or receipt changed during freeze')
require({p.name for p in target.iterdir()}=={r[0] for r in before},'unexpected frozen directory member')
print('CL1060_LOCAL_ONLY_PASS')
