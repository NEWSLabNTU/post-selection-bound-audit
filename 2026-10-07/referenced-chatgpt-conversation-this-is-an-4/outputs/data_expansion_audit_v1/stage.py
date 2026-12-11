"""Download only frozen ordinary/held-out DB members; integrity, no SQLite queries."""
import os,sys,time,json,hashlib,struct,zlib,urllib.request,concurrent.futures,threading,shutil
from pathlib import Path
from range_archive import ROOT,write
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def request_range(row,start,end):
 req=urllib.request.Request(row['url'],headers={'Range':f'bytes={start}-{end}','If-Match':row['ETag']})
 h=urllib.request.urlopen(req,timeout=90)
 assert h.status==206 and h.headers.get('ETag')==row['ETag']
 assert h.headers.get('Content-Range')==f'bytes {start}-{end}/{row["archive_bytes"]}'
 return h
def parse_header(header,row):
 assert len(header)==30
 signature,version,flags,method,mt,md,crc,compressed,raw,fn,extra=struct.unpack('<IHHHHHIIIHH',header)
 assert signature==0x04034b50 and not flags&1 and method==row['compression'] and method in [0,8]
 assert crc in [0,row['CRC32']] and compressed in [0,0xffffffff,row['compressed_bytes']] and raw in [0,0xffffffff,row['bytes']]
 return flags,fn,extra
def one(row):
 target=ROOT/'new_data'/row['partition']/row['filename'];receipt=ROOT/'member_receipts'/row['partition']/(row['filename']+'.json');target.parent.mkdir(parents=True,exist_ok=True)
 assert target.resolve().is_relative_to((ROOT/'new_data').resolve()) and Path(row['filename']).name==row['filename']
 if receipt.exists():
  old=read(receipt)
  assert old['row']==row and target.stat().st_size==row['bytes'] and sha(target)==old['sha256'];return old
 started=time.monotonic();offset=row['header_offset']
 with request_range(row,offset,offset+29) as h:header=h.read();flags,fn,extra=parse_header(header,row)
 with request_range(row,offset+30,offset+30+fn+extra-1) as h:variable=h.read()
 assert len(variable)==fn+extra and variable[:fn].decode('utf-8' if flags&0x800 else 'cp437')==row['member']
 start=offset+30+fn+extra;end=start+row['compressed_bytes']-1;partial=target.with_suffix('.db.partial')
 for attempt in range(4):
  try:
   digest=hashlib.sha256();crc=0;count=0;compressed=0;prefix=b'';decoder=zlib.decompressobj(-15) if row['compression']==8 else None
   with request_range(row,start,end) as h,partial.open('wb') as f:
    while True:
     block=h.read(1048576)
     if not block:break
     compressed+=len(block);assert compressed<=row['compressed_bytes'];raw=decoder.decompress(block) if decoder else block
     if len(prefix)<16:prefix=(prefix+raw)[:16]
     count+=len(raw);assert count<=row['bytes'];f.write(raw);digest.update(raw);crc=zlib.crc32(raw,crc)
    tail=decoder.flush() if decoder else b'';count+=len(tail);f.write(tail);digest.update(tail);crc=zlib.crc32(tail,crc)
   assert compressed==row['compressed_bytes'] and count==row['bytes'] and (crc&0xffffffff)==row['CRC32']
   assert prefix==b'SQLite format 3\x00'
   if decoder:assert decoder.eof and not decoder.unused_data
   assert partial.stat().st_size==row['bytes'];partial.replace(target);target.chmod(0o400 if row['partition']=='sealed_confirmation' else 0o600)
   result=dict(passed=True,row=row,path=str(target),sha256=digest.hexdigest(),CRC32=crc&0xffffffff,uncompressed_bytes=count,compressed_bytes=compressed,seconds=time.monotonic()-started,SQL_queries=0,label_fields_read=False,model_forward=False,mechanical_integrity_only=True);write(receipt,result);print('STAGED',row['partition'],row['city'],row['group'],count,flush=True);return result
  except (OSError,urllib.error.URLError) as e:
   if attempt==3:raise
   print('RETRY_SAME_FROZEN_MEMBER',row['filename'],type(e).__name__,flush=True);time.sleep(1+attempt)
def main():
 p=read(ROOT/'NEW_DATA_PARTITION.json');assert p['partition_before_payload'] and p['labels_not_read'] and p['ordinary_not_danger_enriched'];assert p['recordings']==100
 for n,h in p['source_SHA256'].items():assert sha(ROOT/n)==h
 for n,h in p['catalog_SHA256'].items():assert sha(ROOT/'archive_catalogs'/n)==h
 sourcefiles=['stage.py','range_archive.py','audit_partition.py','PROTOCOL.md','tests.py'];gate=dict(UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),partition_sha256=sha(ROOT/'NEW_DATA_PARTITION.json'),source_SHA256={n:sha(ROOT/n) for n in sourcefiles},raw_payload_not_yet_opened=True,confirmation_SQL_or_labels_allowed=False,available_bytes=shutil.disk_usage(ROOT).free,planned_uncompressed_bytes=p['uncompressed_bytes'],planned_compressed_bytes=p['compressed_bytes'])
 registered=ROOT/'PRE_PAYLOAD_REGISTRATION.json'
 if registered.exists():
  original=read(registered);assert original['partition_sha256']==gate['partition_sha256'] and original['source_SHA256']==gate['source_SHA256']
 else:
  assert gate['available_bytes']-p['uncompressed_bytes']>=8*1024**3;write(registered,gate)
 rows=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
  jobs={pool.submit(one,row):row for row in p['rows']}
  for future in concurrent.futures.as_completed(jobs):
   result=future.result();rows.append(result);write(ROOT/'download_progress.json',dict(done=len(rows),total=len(p['rows']),bytes_complete=sum(x['uncompressed_bytes'] for x in rows),complete=False,SQL_queries=0))
 for row in rows:
  assert row['passed'] and sha(row['path'])==row['sha256']
 assert len(rows)==100 and sum(r['uncompressed_bytes'] for r in rows)==p['uncompressed_bytes']
 write(ROOT/'download_complete.json',dict(passed=True,rows=rows,recordings=len(rows),vehicle_days=len({r['row']['vehicle_day'] for r in rows}),ordinary_development=sum(r['row']['partition']=='ordinary_development' for r in rows),sealed_confirmation=sum(r['row']['partition']=='sealed_confirmation' for r in rows),uncompressed_bytes=sum(r['uncompressed_bytes'] for r in rows),compressed_payload_bytes=sum(r['compressed_bytes'] for r in rows),partition_sha256=sha(ROOT/'NEW_DATA_PARTITION.json'),registration_sha256=sha(registered),all_CRC_and_SHA256_passed=True,SQLite_queries=0,label_fields_read=False,model_forward=False,new_training=False,GPU_used=False,confirmation_only_mechanical_integrity=True,existing3_confirmation_unchanged=True))
 print('DOWNLOAD_COMPLETE',len(rows),flush=True)
if __name__=='__main__':main()
