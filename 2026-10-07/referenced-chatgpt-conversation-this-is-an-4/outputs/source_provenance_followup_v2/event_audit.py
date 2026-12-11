"""Decode historical TensorBoard scalar metadata with stdlib; no ML runtime."""
import collections,csv,hashlib,json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def varint(b,i):
 v=0;shift=0
 while True:
  n=b[i];i+=1;v|=(n&127)<<shift
  if n<128:return v,i
  shift+=7;assert shift<70
def fields(b):
 i=0
 while i<len(b):
  key,i=varint(b,i);field=key>>3;wire=key&7
  if wire==0:v,i=varint(b,i)
  elif wire in [1,5]:n=8 if wire==1 else 4;v=b[i:i+n];i+=n
  elif wire==2:n,i=varint(b,i);v=b[i:i+n];i+=n
  else:raise ValueError('Unexpected protobuf wire '+str(wire))
  assert i<=len(b);yield field,wire,v
def crc32c(data):
 c=0xffffffff
 for n in data:c=CRC_TABLE[(c^n)&255]^(c>>8)
 return c^0xffffffff
CRC_TABLE=[]
for n in range(256):
 c=n
 for _ in range(8):c=(c>>1)^0x82f63b78 if c&1 else c>>1
 CRC_TABLE.append(c)
def masked(data):
 c=crc32c(data);return (((c>>15)|(c<<17))+0xa282ead8)&0xffffffff
def main():
 events=[];tag_counts=collections.Counter();scalars=collections.defaultdict(list);files=[]
 for path in (ROOT/'received').glob('WF_events.out*'):
  b=path.read_bytes();i=0;count=0
  while i<len(b):
   assert i+12<=len(b)
   size=struct.unpack('<Q',b[i:i+8])[0];assert struct.unpack('<I',b[i+8:i+12])[0]==masked(b[i:i+8])
   payload=b[i+12:i+12+size];assert len(payload)==size and struct.unpack('<I',b[i+12+size:i+16+size])[0]==masked(payload)
   event=dict(wall_time=None,step=0)
   for f,w,v in fields(payload):
    if f==1 and w==1:event['wall_time']=struct.unpack('<d',v)[0]
    elif f==2 and w==0:event['step']=v
    elif f==5 and w==2:
     for a,aw,value in fields(v):
      if a!=1 or aw!=2:continue
      tag=None;number=None
      for sf,sw,sv in fields(value):
       if sf==1 and sw==2:tag=sv.decode(errors='replace')
       if sf==2 and sw==5:number=struct.unpack('<f',sv)[0]
      if tag:
       tag_counts[tag]+=1
       if number is not None:scalars[tag].append(dict(**event,value=number))
   events.append(event);count+=1;i+=16+size
  assert i==len(b)
  files.append(dict(path=str(path),sha256=hashlib.sha256(b).hexdigest(),records=count,TFRecord_CRC32C_verified=True))
 csvpath=ROOT/'received/VAE_loss.csv'
 with csvpath.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 vae=dict(path=str(csvpath),sha256=hashlib.sha256(csvpath.read_bytes()).hexdigest(),columns=list(rows[0]),rows=len(rows),first=rows[0],last=rows[-1],contains_source_input_sha_or_manifest=any(any(w in k.lower() for w in ['sha','manifest','source','npy','dataset']) for k in rows[0]))
 out=dict(event_files=files,event_count=len(events),scalar_tags=dict(tag_counts),min_wall_time=min(e['wall_time'] for e in events if e['wall_time']),max_wall_time=max(e['wall_time'] for e in events if e['wall_time']),max_logged_step=max(e['step'] for e in events),scalar_metadata={k:dict(count=len(v),first=v[0],last=v[-1],min=min(x['value'] for x in v),max=max(x['value'] for x in v)) for k,v in scalars.items()},VAE_loss_metadata=vae,event_log_records_data_cache_SHA=False,no_model_import=True,no_model_forward=True,new_recording_access=False,sealed_test_access=False)
 (ROOT/'HISTORICAL_EVENT_AUDIT.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
 print('EVENT_AUDIT',len(events),'max_step',out['max_logged_step'],'tags',list(tag_counts),'VAE_epochs',len(rows),'No_input_manifest_in_CSV',not vae['contains_source_input_sha_or_manifest'])

if __name__=='__main__':main()
