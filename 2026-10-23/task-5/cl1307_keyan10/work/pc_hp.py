"""PC-only. Compile the reviewed source manifest into a transfer archive without
importing it. Never copy this bundle to cloud. No server action or attempt consumption."""
from context7 import *
import hashlib,json,zipfile
p=R/'hp/files.json'
assert sha(p)=='c130be02853237af3d8cbe63fb4d5e42fa4338f5b6eedbec219e38fa6a5295da'
files=json.loads(p.read_bytes())
assert len(files)==50 and sha(p) in (W/'revhp2.txt').read_text('utf8')
dest=W/'HP07_LOCAL.zip'
with zipfile.ZipFile(dest,'x') as z:
 for t in readtsv(R/'hp/CODE.tsv'):
  k=t['member'];src=T/t['local']
  assert k in files and sha(src)==t['sha256']==files[k]
  z.writestr(zipfile.ZipInfo(k),src.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
 z.writestr(zipfile.ZipInfo('files.json'),p.read_bytes())
with zipfile.ZipFile(dest) as z:
 assert len(z.namelist())==51 and z.testzip()==None
 assert all(hashlib.sha256(z.read(k)).hexdigest()==h for k,h in files.items())
tree=hashlib.sha256((json.dumps(sorted(files.items()),separators=(',',':'))+'\n').encode()).hexdigest()
out('hp/BUILD.sha256',''.join(sha(v)+'  '+v.name+'\n' for v in [p,dest,R/'hp/CODE.tsv',R/'hp/PLAN.tsv',W/'revhp.txt',W/'revhp2.txt',identify('ZH02')])+tree+'  SORTED_TREE\n')
print(sha(dest),tree)
