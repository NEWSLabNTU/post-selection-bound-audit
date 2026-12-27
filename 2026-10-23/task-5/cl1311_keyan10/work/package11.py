from c11 import *
import zipfile
def checked(doc,receipt):
 a=t(receipt)
 assert h(doc) in a and 'flags: 0' in a and a.strip().endswith('RESULT: PASS'),doc
 for k,(f,d) in claims(doc).items():
  assert h(f)==d and d in a,(k,f)
 return len(claims(doc))
def finish(rev):
 name='SUMMARY_CL1311_'+rev
 summary=D/(name+'.md')
 receipt=D/('CLAIMS_'+name+'.txt')
 n=checked(summary,receipt)
 public=[summary,receipt]
 for x in ['WFTABLE_RECEIVED_CL1311','FREEZE_WF_CL1311','REQUEST_139_CL1311']:
  doc=D/(x+'.md')
  rc=D/('CLAIMS_'+x+'.txt')
  checked(doc,rc)
  if x=='WFTABLE_RECEIVED_CL1311':public.extend((doc,rc))
 public.append(D/'PROGRESS_9613.txt')
 for fn in ('same_pass.py','check_wiring.py','check_orders.py','WIRING.txt'):
  public.append(D/'reading/r2'/fn)
 proof=j(T/'cl1311_wf_table_ops/SUPPLEMENTARY_DISPOSITION_CL1311.json')
 assert proof['status']=='ADMINISTRATIVE_RECEIPT_CONFIRMED_AFTER_EVIDENCE' and not proof['downstream_release']
 assert proof['production_submissions']==proof['accept_once_calls']==1 and proof['new_acceptances']==proof['new_submissions']==0
 for k,d in proof['sha256_relative_to_T5'].items():assert h(T/k)==d
 index=D/'INDEX_CL1311.tsv'
 with index.open('x',encoding='utf-8',newline='\n') as f:
  f.write('status\trelative_to_T5\tbytes\tsha256\n')
  for item in public:
   f.write(f'package\t{item.relative_to(T)}\t{item.stat().st_size}\t{h(item)}\n')
  for k,(item,d) in claims(summary).items():
   if item not in public:f.write(f'local_ref_{k}\t{item.relative_to(T)}\t{item.stat().st_size}\t{d}\n')
 public.append(index)
 out=D/'CL1311_20261216.zip'
 with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
  for item in public:z.write(item,item.relative_to(D).as_posix())
 with zipfile.ZipFile(out) as z:
  assert len(z.namelist())==len(public) and z.testzip() is None
  for f in public:assert z.read(f.relative_to(D).as_posix())==f.read_bytes()
 print('local PASS',n,len(public),len(proof['sha256_relative_to_T5']))
 print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
if __name__=='__main__':finish(sys.argv[1])
