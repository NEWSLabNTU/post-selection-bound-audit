from context8 import *
import ast,json,hashlib,zipfile
for k,receipt in [('XV00','XV01'),('XE01','XE02'),('XW09','XW10'),('XM27','XM28'),('XM02','XM03'),('XV03','XV04'),('XV15','XV16'),('XD05','XD06'),('XN00','XN01'),('XM23','XM24'),('XE12','XE13'),('XW43','XW44')]:
 s=identify(receipt).read_text('utf8').strip()
 assert s.endswith("RESULT: PASS") and 'draft sha256 after fill: '+sha(identify(k)) in s,k
ref=re.findall(r'^\| (\S+) \| ' + chr(96)+r'([^'+chr(96)+']+)'+chr(96)+r' \| '+chr(96)+r'([0-9a-f]{64})'+chr(96)+r' \|',identify('XW07').read_text('utf8'),re.M)
assert len(ref)==41 and len(set(a for a,b,c in ref))==41
for k,n,h in ref:assert sha(T/n)==h,k
assert sha(identify('XW07'))=='b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca'
for code,key,root in [('XR06','path',R),('XD07','path_from_T5',T),('XM05','T5_relative',T)]:
 rows=readtsv(identify(code))
 for x in rows:
  f=root/x[key]
  assert sha(f)==x['sha256'],f
  if f.suffix=='.py':compile(f.read_bytes(),str(f),'exec')
 print(code,len(rows))
for k in ['XW16','XW34','XW37']:
 with zipfile.ZipFile(identify(k))as z:
  assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
  print(k,len(z.namelist()))
for sub in ('wf','auto','mtr','readers','k31'):
 for f in (R/sub).glob('*.py'):compile(f.read_bytes(),str(f),'exec')
for k in ['XV02','XV05','XV06','XV07','XV08','XV09','XV10','XV14','XV17']:
 matches=re.findall(r'(?m)^([A-Za-z]:[\\/].*?)\s*\n([0-9a-f]{64})\s*$',identify(k).read_text('utf8'))
 for path,h in matches:assert sha(Path(path))==h,path
print('Verified versions, pc only, static.')
