"""Examine only the names of fields in previously delivered local aggregates. No attempt to reconstruct calibration."""
from pathlib import Path
import hashlib,json,re,datetime
T=Path(__file__).resolve().parents[1]
pairs=[["cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json","1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6"],["cl1324_keyan10/AUTOBOT_MAIN.tsv","748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090"],["cl1323_keyan10/AUTOBOT_WOMD.tsv","4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701"],["cl_mainline_next_after1328_20261218/WAYFORMER_WOMD_FIRST_READ.md","5f42b7040c21f25bc80d2d760c801eabd0b330f185c0b79b3f25084a6d3d8761"],["cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt","75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964"],["cl131_post_seed2_tools/phase_b/ssh_log/10414_10.4.42.241/stdout.txt","8a39d132105ec0404fef79a1957b51ca3a3eec092ed0b61607609194a0531d21"],["cl131_post_seed2_tools/phase_b/ssh_log/10415_10.4.42.241/stdout.txt","cde06e1186d696bffdcfe8f2c8b407344dedbd8299ea85f72306670074767dcd"],["cl131_post_seed2_tools/phase_b/ssh_log/10416_10.4.42.241/stdout.txt","704db1c71828746a8007426d3af8e6393630eaaf9b5fb9df923c017c7378c05f"],["cl131_post_seed2_tools/phase_b/ssh_log/10417_10.4.42.241/stdout.txt","9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b"]]
pattern=re.compile('rho|ρ|位移|displace|offset|shift|correction|calib|c[_-]?eval|resid|bias|norm',re.I)
def collect(z,names):
 if isinstance(z,dict):
  for k,v in z.items():
   if not k.isnumeric():names.add(k)
   collect(v,names)
 elif isinstance(z,list):
  for v in z:collect(v,names)
for n,(p,h) in enumerate(pairs,1):
 raw=(T/p).read_bytes()
 real=hashlib.sha256(raw).hexdigest()
 assert real==h
 fields=set()
 text=raw.decode('utf-8-sig')
 if p.endswith('.tsv'):
  lines=[s.split('\t') for s in text.splitlines() if s]
  fields.update(lines[0])
  if '对照' in lines[0]:fields.update(r[lines[0].index('对照')] for r in lines[1:] if len(r)>2)
 elif p.endswith('.md'):
  fields.update(x.strip() for row in text.splitlines() if row.startswith('|') for x in row.split('|') if x.strip())
 else:
  count=0
  for i in re.finditer(r'(?m)^[^{\r\n]*\{',text):
   try:z,_=json.JSONDecoder().raw_decode(text,i.end()-1)
   except ValueError:continue
   collect(z,fields)
   count+=1
  if count==0:fields.update(re.findall(r'[a-zA-Z][\w.-]+|[\u4e00-\u9fff]+',text))
 print(n,h,real,'n_field_names',len(fields),'matches',sorted(x for x in fields if pattern.search(x) and len(x)<110))
 print('candidate',sorted(x for x in fields if re.search('rho|ρ|位移|displace|offset|shift|corr(?:ection)?_norm|bias_norm',x,re.I) and len(x)<110))
print('Names only. A miss is not evidence about any data not provided.',datetime.datetime.now().astimezone().isoformat())
