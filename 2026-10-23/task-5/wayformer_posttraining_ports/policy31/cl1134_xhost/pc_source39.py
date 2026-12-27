from pathlib import Path
import csv,os,hashlib,re,collections
q=Path(__file__).resolve().parent
t=q.parents[2]
refs=list(csv.DictReader((q.parent/'cl1116_xhost/STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv').open(),delimiter='\t'))
dig={r[k]:k for r in refs for k in r if k.endswith('_sha256')}
roots=['cl443_wayformer_plan_v0_3/out','cl471_wayformer_training','cl704_wayformer_line_roadmap','wayformer_posttraining_ports','cl1116_dispatch_wf_nuplan_cross_host_forward_check','cl1134_dispatch_wf_nuplan_xhost_step2_118_243','cl1139_supp_cl1134_route_118_and_243_first']
bad=re.compile('(?i)label|truth|seal|held.?out|hold.?out|confirm|scor|cl1085_d2b_formal|真值|封存|留出|ssh142_log|ssh_log|cl1134_xhost|^\\.git$')
for root in roots:
 counts=collections.Counter()
 for dr,dirs,files in os.walk(t/root,onerror=lambda ex:print('walk error',ex.errno)):
  dirs[:]=[k for k in dirs if not bad.search(k) and not Path(dr,k).is_symlink()]
  for name in files:
   p=Path(dr,name)
   if bad.search(name) or p.is_symlink():continue
   n=p.stat().st_size
   counts['files']+=1
   if n>=40000000 or p.suffix.lower() in ('.pt','.pth','.ckpt','.safetensors','.tar','.gz','.zip','.7z','.zst','.bin','.whl'):
    print('candidate',p.relative_to(t),n)
   if n<10000000 or n>=40000000 or p.suffix.lower() in ('.pt','.pth','.ckpt','.safetensors','.bin'):
    h=hashlib.sha256()
    with p.open('rb') as f:
     for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    counts['hashed']+=1
    k=h.hexdigest()
    if k in dig:print('MATCH',dig[k],p.relative_to(t),k)
   if p.suffix in ('.md','.json','.txt','.sh') and n<5000000:
    for i,line in enumerate(p.read_text(encoding='utf-8-sig',errors='replace').splitlines(),1):
     if any(r['checkpoint_sha256'] in line for r in refs) and re.search(r'\.ckpt|\.pt\b|/mnt/|/tmp3/|/home/',line):
      m=re.search(r'[^" ,\t\[\]]{0,180}\.(?:ckpt|pt)\b',line)
      if m:print('locator',p.relative_to(t),i,m.group())
 print('ROOT',root,dict(counts))
