"""Project only grant, timing, exit, digest and counts of the requested training stage."""
import os,json,sys,socket,hashlib
from pathlib import Path
def need(b):
 if not b:raise ValueError('status')
def sha(b):return hashlib.sha256(b).hexdigest()
def raw(p):
 need(p.is_file() and p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and p.stat().st_size<524288)
 return p.read_bytes()
def obj(p):return json.loads(raw(p))
def receipt(tag,digest):
 need(tag in ('p06','p07','p08','c06','c07','c08'))
 seed=int('202610'+tag[1:])
 predict=tag[0]=='p'
 role='predict' if predict else 'pair'
 root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
 stage=root/(str(seed)+'_'+role)
 g=root/(stage.name+'.grant.json')
 need(sha(raw(g))==digest)
 record=root/(tag+'.receipt');exit=root/(tag+'.exit')
 if not exit.exists():
  return dict(stage=tag,state='PENDING',started=(stage/'START.json').is_file(),hold=(stage/'HOLD.json').exists())
 rc=raw(exit)
 if rc!=b'0\n' or (stage/'HOLD.json').exists():
  return dict(stage=tag,state='HOLD',parent_exit=int(rc),started=(stage/'START.json').is_file(),codes=obj(stage/'EXIT.json')['codes'] if (stage/'EXIT.json').is_file() else None)
 notes=raw(record).splitlines()
 if notes[-1]==b'QUEUED':
  need(not os.path.lexists(stage))
  return dict(stage=tag,state='QUEUED')
 a=raw(stage/'START.json');s=json.loads(a)
 e=raw(stage/'EXIT.json');z=json.loads(e)
 b=raw(stage/'CLOSED.json');u=json.loads(b)
 need(notes[1:]==[b'BEGIN',b'CLOSED '+sha(b).encode()])
 need(z['start']==sha(a) and z['codes']==([0,0] if predict else [0]) and u['exit_sha256']==sha(e))
 q=s['request']
 need(q['seed']==seed and q['role']==role and q['run']=='MT-CL1308-a02' and q['ego']==36854 and q['cut_atol']==q['value_atol']==0)
 need(s['grant']==sha((json.dumps(dict(request=q,release=digest),sort_keys=True,separators=(',',':'))+'\n').encode()))
 need(s['time_ns']<z['time_ns'] and len(u['artifact'])==64 and not os.path.lexists(stage/'HOLD.json'))
 if predict:
  need(sha(raw(stage/'RUNTIME.json'))==u['runtime_sha256'] and obj(stage/'RUNTIME.json')['grant']==s['grant'])
  need(s['admission']['priority']==obj(g)['priority_sha'])
 else:need(q['prediction_close']==obj(g)['prediction_close'])
 return dict(stage=tag,state='CLOSED',start=sha(a),begin=s['time_ns'],end=z['time_ns'],parent_exit=0,codes=z['codes'],exit_sha=sha(e),closed=sha(b),runtime=u.get('runtime_sha256'),rows=q['ego'],grant=digest)
if __name__=='__main__':
 need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
 print(json.dumps(receipt(*sys.argv[1:]),sort_keys=True))
