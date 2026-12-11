"""Read official ZIP metadata or predeclared members via verified HTTP byte ranges."""
import io,os,json,time,re,urllib.request,zipfile,hashlib,concurrent.futures
from pathlib import Path
ROOT=Path(__file__).absolute().parent
BASE='https://motional-nuplan.s3.ap-northeast-1.amazonaws.com/public/nuplan-v1.1/'
CITIES=['boston','pittsburgh','singapore','vegas_1']
PATTERN=re.compile(r'^(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)(?:_\d+_\d+)?\.db$')
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.partial');q.write_text(json.dumps(v,indent=2),encoding='utf-8');q.replace(p)
class RemoteZIP(io.RawIOBase):
 def __init__(self,url):
  self.url=url;self.pos=0;self.network_bytes=0;self.requests=0;self.cached=None
  with urllib.request.urlopen(urllib.request.Request(url,method='HEAD'),timeout=30) as h:
   assert h.status==200;self.size=int(h.headers['Content-Length']);self.etag=h.headers['ETag'];self.modified=h.headers.get('Last-Modified');assert h.headers.get('Accept-Ranges')=='bytes'
 def seekable(self):return True
 def readable(self):return True
 def tell(self):return self.pos
 def seek(self,p,whence=0):
  self.pos=p if whence==0 else self.pos+p if whence==1 else self.size+p
  if self.pos<0:raise ValueError('negative offset')
  return self.pos
 def read(self,n=-1):
  n=self.size-self.pos if n<0 else n;n=min(n,max(0,self.size-self.pos))
  if not n:return b''
  assert n<=64*1024*1024,'Unexpected full-archive read blocked'
  start=self.pos;end=start+n-1
  if self.cached and self.cached[0]<=start and end<=self.cached[1]:data=self.cached[2][start-self.cached[0]:end-self.cached[0]+1]
  else:
   last=min(self.size-1,max(end,start+65535));req=urllib.request.Request(self.url,headers={'Range':f'bytes={start}-{last}','If-Match':self.etag})
   for attempt in range(4):
    try:
     with urllib.request.urlopen(req,timeout=45) as h:
      assert h.status==206 and h.headers.get('ETag')==self.etag
      assert h.headers['Content-Range']==f'bytes {start}-{last}/{self.size}'
      raw=h.read(last-start+2);assert len(raw)==last-start+1
     break
    except (OSError,urllib.error.URLError):
     if attempt==3:raise
     time.sleep(1+attempt)
   self.network_bytes+=len(raw);self.requests+=1;self.cached=(start,last,raw);data=raw[:n]
  self.pos+=len(data);return data
def catalog(city):
 out=ROOT/'archive_catalogs'/f'{city}.json'
 if out.exists() and json.loads(out.read_text())['passed']:return
 url=BASE+f'nuplan-v1.1_train_{city}.zip';r=RemoteZIP(url)
 with zipfile.ZipFile(r) as z:
  rows=[]
  for i in z.infolist():
   name=Path(i.filename).name;m=PATTERN.match(name)
   if m:rows.append(dict(city=city,member=i.filename,filename=name,group=m.group(1),vehicle_day=m.group(1)[:10]+'|'+m.group(1).split('_veh-')[1],bytes=i.file_size,compressed_bytes=i.compress_size,CRC32=i.CRC,header_offset=i.header_offset,compression=i.compress_type))
 write(out,dict(passed=True,url=url,ETag=r.etag,archive_bytes=r.size,last_modified=r.modified,rows=rows,recordings=len({x['group'] for x in rows}),metadata_only=True,raw_member_opened=False,bytes_downloaded_for_catalog=r.network_bytes,requests=r.requests))
 print('CATALOG',city,len(rows),len({x['group'] for x in rows}),r.network_bytes,flush=True)
def main():
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as p:list(p.map(catalog,CITIES))
if __name__=='__main__':main()
