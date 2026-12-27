from pathlib import Path
import hashlib,re
rec=Path(__file__).resolve().parent/'records'
with Path('cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/native_history_stream_v1.tar').open('rb') as f:
  chunks=[]
  while True:
    b=f.read(48*2**20)
    if not b:break
    chunks.append((len(b),hashlib.sha256(b).hexdigest()))
print('source',len(chunks),sum(k for k,h in chunks),chunks[-1])
for file in ['transfer_history.txt','transfer_history_r2.txt']:
    data=(rec/file).read_text('utf8')
    got=re.findall(r'part inputs/native_history_stream_v1.tar (\d+) (\d+) ([a-f0-9]{64})',data)
    indexes=[chunks.index((int(size),h)) for off,size,h in got]
    print(file,'offset',got[0][0],'length',sum(int(size) for off,size,h in got),'expected from',int(got[0][0])//(48*2**20),'observed zero-based source indexes',indexes)
    print('observed range digest',hashlib.sha256(''.join(h for _,_,h in got).encode()).hexdigest())
