from c14 import *
import ast,hashlib
r=Y/sys.argv[1]
pin=r/'READS.tsv'
verify14()
items={}
calls=[]
for row in t(pin).splitlines():
 d,x=row.split('\t')
 p=T/x
 assert p not in items and h(p)==d
 items[p]=d
 if p.suffix=='.py':
  a=ast.parse(t(p),feature_version=(3,9))
  for n in ast.walk(a):
   if not(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)):continue
   s=ast.unparse(n.func)
   if not any(w in s.split('.') for w in ('auth','issuer','private','store','proof','authority','site','vault')):continue
   calls.append((x,n.lineno,s,len(n.args),','.join(str(k.arg) for k in n.keywords)))
assert len(items)==67 and WF in items and z(16) in items
def emit(name,cols,rows):
 p=r/name
 with p.open('x',encoding='utf8',newline='\n') as f:
  for a in [cols]+rows:f.write('\t'.join(map(str,a))+'\n')
 print(name,h(p),len(rows))
ranges=[('scientific_scope',z(16),5,157),('execution',z(16),158,172),('wording',z(16),174,185),('main_states',WF,413,485),('aux_rules',WF,238,303)]
for i in (244,248,252,284,286,290,294,298):
 p,n=(z(16),{244:182,248:184}[i]) if i in (244,248) else (WF,i)
 ranges.append(('W'+str(i),p,n,n))
rows=[]
for tag,p,start,end in ranges:
 lines=t(p).splitlines()[start-1:end]
 assert len(lines)==end-start+1
 if tag.startswith('W'):assert '> ' in lines[0]
 b=('\n'.join(lines)+'\n').encode()
 rows.append((tag,p.relative_to(T),start,end,h(p),hashlib.sha256(b).hexdigest()))
emit('TEXT.tsv',['section','relative_to_T5','first','last','file_sha256','utf8_LF_slice_sha256'],rows)
emit('PORTS.tsv',['relative_to_T5','line','call','positional','keywords'],sorted(calls))
print('pins',h(pin),len(items))
