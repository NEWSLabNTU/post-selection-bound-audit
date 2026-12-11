"""Read-only identity, progress, and boundary-stop capability snapshot."""
import base64,json,pathlib,shlex,subprocess,sys,zlib
remote=r'''
import hashlib,json,pathlib
runtime=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/runtime/gate_s_full_v0_1')
code=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/code/gate_s_full_v0_1/gate_s_full_launcher.py')
def proc(pid):
 p=pathlib.Path('/proc')/str(pid)
 if not p.exists():return {'pid':pid,'exists':False}
 stat=(p/'stat').read_text().split();status={}
 for line in (p/'status').read_text().splitlines():
  if ':' in line:
   k,v=line.split(':',1);status[k]=v.strip()
 return {'pid':pid,'exists':True,'start_identity':int(stat[21]),'state':stat[2],'cmdline':(p/'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace'),'uid':status.get('Uid')}
events=[]
ep=runtime/'run_events.jsonl'
if ep.exists():
 for line in ep.read_text(errors='replace').splitlines()[-30:]:
  try:events.append(json.loads(line))
  except:events.append({'raw':line})
text=code.read_text();lines=text.splitlines()
print(json.dumps({'python':proc(1219245),'wrapper':proc(1219241),'events_tail':events,'final_exit_code':(runtime/'final_exit_code').read_text().strip() if (runtime/'final_exit_code').exists() else None,'launcher_sha256':hashlib.sha256(code.read_bytes()).hexdigest(),'stop_mechanism_search':{k:[i+1 for i,l in enumerate(lines) if k in l.lower()] for k in ['signal','stop','sentinel','cancel']},'launcher_loop_excerpt':'\n'.join(f'{i+1}: {lines[i]}' for i in range(50,min(76,len(lines))))},sort_keys=True))
'''
enc=base64.urlsafe_b64encode(zlib.compress(remote.encode(),9)).decode();boot=f"import base64,zlib;exec(zlib.decompress(base64.urlsafe_b64decode('{enc}')).decode())"
cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','python3','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=60)
if cp.returncode:sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
path=pathlib.Path(__file__).with_name('FULL_BOUNDARY_PAUSE_CAPABILITY_2026-10-23.json');path.write_text(json.dumps(json.loads(cp.stdout),indent=2,sort_keys=True)+'\n',encoding='utf-8');print(path)
