from pathlib import Path
import hashlib,base64
p=Path(__file__).resolve().parent
w=p.parent
r=w.parent/'n0_entry/records'
a=p/'archives'
items=[(a/'runtime.tar.gz','/mnt/wd/thsxw/n0_ndp08_139/runtime.tar.gz','e4c4b06c2aef740ebda128641d0798ddd16c670af8eccea06c45cc1728336dc0'),(a/'bundle139.tar','/mnt/wd/thsxw/n0_ndp08_139/bundle139.tar','de8964a55abddb5a7c8c887fe1ff683a023c36d705ca35126d3bc9d75ca6d3f2'),(a/'sources139.tar','/mnt/wd/thsxw/n0_ndp08_139/sources139.tar','dd7aeaeee1d71e6ff96376089a2703d203c110796229d07989fea4c40c5b7392'),(w/'epoch32.ckpt','/mnt/wd/thsxw/n0_ndp08_139/job/epoch32.ckpt','91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17')]
def digest(f):
 h=hashlib.sha256()
 with f.open('rb') as g:
  for b in iter(lambda:g.read(4194304),b''):h.update(b)
 return h.hexdigest()
for file,start,end,i in [('cl1201_sendenv133_15103600',b'TAR_BEGIN',b'TAR_END',0),('cl1201_pull118_15101614',b'FILE epoch32.ckpt',b'END',3)]:
 f=r/file
 h=hashlib.sha256()
 raw=hashlib.sha256()
 with f.open('rb') as g,(p/'records'/(file+'.metadata')).open('xb') as out:
  for line in g:
   raw.update(line);out.write(line)
   if line.strip()==start:break
  for line in g:
   raw.update(line)
   if line.strip()==end:break
   h.update(base64.b64decode(line.strip(),validate=True))
  assert h.hexdigest()==items[i][2]
  out.write(b'[base64 payload removed, decoded SHA256 '+h.hexdigest().encode()+b']\n'+line)
  tail=g.read();raw.update(tail);out.write(tail)
  assert b'EXIT 0' in tail
 items.append((f,items[i][1]+' (base64 relay)',raw.hexdigest()))
with (p/'records/relay_inventory.tsv').open('x') as out:
 for f,dst,h in items:
  assert digest(f)==h
  print(f,f.stat().st_size,h,dst,sep='\t',file=out)
print(sum(f.stat().st_size for f,_,_ in items))
