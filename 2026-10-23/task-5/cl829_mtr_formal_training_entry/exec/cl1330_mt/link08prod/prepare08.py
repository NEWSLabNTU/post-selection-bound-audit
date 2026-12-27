"""Offline delivery package for reviewed 07B exception. No dispatch or scientific clearance."""
from pathlib import Path
import hashlib,io,tarfile,sys,json,shlex,re
w=Path(__file__).resolve().parent;t=w.parent;x=t.parent
j=x/'cl1311_mtr139_r2';review=x.parents[1]/'cl1311_139_independent_review'
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p,h):
 b=p.read_bytes()
 if sha(b)!=h:raise ValueError(p.name)
 return b
def save(n,raw):
 with (w/n).open('xb') as f:f.write(raw)
 print(n,sha(raw))
delta='714a2425e37d03737f2f29d42a26be91d3f2186f76818fd97d4b5c36c1ac6cab'
package='420fcf5c676b9a23cabc12ef25c2a980b8e1d0509a1f025d186d9952b7658e92'
reviewsha='3a7874fc7ea6e6b65a214e9856a1c0ea19b386c5f4bbcc5b266d69bde9f87aec'
run='MT139-CL1311-07-a01'
files={}
def include(d,root,key,h):
 data=get(root/key,h)
 if d+'/'+key in files:assert files[d+'/'+key]==data
 files[d+'/'+key]=data
 return data
for sub,src,n,pin,sep in [('auto139',w/'auto139','DELTA.tsv',delta,'\t'),('source',j,'CHAIN.sha256','8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0','  '),('source',j,'PACKAGE.sha256','b0fd73f4b0f228be0cd7aca7fe7d439b5901aee80c73a33cb49a5af171cb7965','  '),('overlay',w/'overlay','PACKAGE.sha256',package,'  ')]:
 for line in include(sub,src,n,pin).decode().splitlines():
  h,name=line.split(sep)
  assert Path(name).name==name
  if sub=='overlay' and not (src/name).exists():assert sha(files['source/'+name])==h
  else:include(sub,src,name,h)
include('source',j,'release07.json','c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d')
for f,pin in [('CHAIN_139_CL1311_r2_review2.md','522fab41d42be08682ad34ae3e8fa2a29f406ff954930b63b24995ffd7d8a407'),('CLAIMS_CHAIN_139_CL1311_r2_review2.txt','4abe61de2eac9ff45a018b0258b694f148ac3160babddff3827d0a5651ed39df'),('DECISION_139_CL1311_r2.json','cb2957497fba907c6aa303531f0158e5be1b8ea11dbd3800874eec13e497253e')]:
 include('reviews',review,f,pin)
get(x.parents[1]/'cl1330_keyan10/mt/REVIEW08.txt',reviewsha)
if len(sys.argv)>1:
 _,_,_,reviewsha=sys.argv
 assert re.fullmatch('[0-9a-f]{64}',reviewsha)
 mt=x.parents[1]/'cl1330_keyan10/mt'
 get(mt/'REVIEW08WD.txt','42c551d2e8b0f8573a1b238781f6ef3e9eb2498f585d7999b6b55873c2d9e136')
 files['request08']=get(mt/'DECISION_07B.md','bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb')
 files['owner08']=get(mt/'OWNER08P_r2.txt','aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2')
 files['review08']=get(mt/'REVIEW08P.txt',reviewsha)
assert files['overlay/terminal07.py']==files['auto139/terminal07.py']
print('base administrative files',len(files))
if len(sys.argv)==1:sys.exit(0)
tag,pin=sys.argv[1:3]
assert re.fullmatch('receipt07b[0-9]{2}',tag)
result=json.loads(get(t/'final07b'/(tag+'.out'),pin).splitlines()[1])
assert result['state']=='SEALED' and result['C_exit']==1 and result['C_end']=='UNKNOWN' and result['release'] is False
assert result['census']['hold_N4'] is False and result['metrics']['actions']==3150786
s=result['receipt'];assert re.fullmatch('[a-f0-9]{64}',s)
auth=dict(run=run,next_run='MT139-CL1311-08-a01',owner='SOLE_139',pc='RETIRED',transfer='d19ad556e7186c3d92715e74207e3aeffec5bdf3694fcb85a1e342e0040a425d',delta=delta,package08=package,supplement=s,issue08='UNUSED',review08=reviewsha,scope='PRODUCTION_ONLY_PENDING_CAUSE')
files['transfer.json']=(json.dumps(auth,sort_keys=True,separators=(',',':'))+'\n').encode()
buf=io.BytesIO()
with tarfile.open(fileobj=buf,mode='w') as tf:
 for n,b in files.items():
  item=tarfile.TarInfo(n);item.size=len(b);item.mode=0o400
  tf.addfile(item,io.BytesIO(b))
pins=''.join(sha(b)+'  '+n+'\n' for n,b in files.items())
job=f"""set -uC
umask 077
exec >parent.receipt 2>parent.errors
trap 'rc=$?; echo "$rc" >parent.exit' EXIT
date -Is
/usr/bin/python3 -IB auto139/entry.py {delta} handoff {sha(files['transfer.json'])}
exit $?"""
cmd=f"""set -euC
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
date -Is
for f in {run}.CL1330_08 {run}.CL1323 {run}.CL1324/reserved/issue08.once {run}.CL1324/clearance.json {run}/COMMON_STOP MT139-CL1311-08-a01 /var/tmp/MT139-CL1311-08-a01 /mnt/wd/thsxw/MT139-CL1311-08-a01;do
if test -e "$f" || test -L "$f";then exit 39;fi
done
test "$(cat MT_CL1330_07B/EXIT)" = 0
test "$(sha256sum {run}.CL1330_07B/SUPPLEMENT|cut -c1-64)" = {s}
test "$(sha256sum {run}.CL1324/reserved/transfer|cut -c1-64)" = {auth['transfer']}
mkdir -m700 {run}.CL1330_08
cd {run}.CL1330_08
mkdir -m700 auto139 reviews source overlay
tar --keep-old-files -xf -
sha256sum --quiet -c - <<'PINS'
{pins}PINS
sha256sum auto139/DELTA.tsv overlay/PACKAGE.sha256 transfer.json
tmux new-session -d -s MT_CL1330_08_parent -c "$PWD" /bin/bash --noprofile --norc -c {shlex.quote(job)}
echo HANDOFF_PARENT_ONLY
"""
save('transfer.json',files['transfer.json'])
save('handoff.sh',cmd.encode())
save('handoff.tar',buf.getvalue())
