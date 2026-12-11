from pathlib import Path
import base64, json, shlex, subprocess, zlib
C=Path(__file__).resolve().parent
T=C.parent
cfg=json.loads((T/'amendment04/config.json').read_bytes())
script=(C/'remote_environment.py').read_text(encoding='utf-8').replace('cfg = json.loads(sys.stdin.read())', 'cfg = json.loads(' + repr(json.dumps(cfg)) + ')').encode()
command=shlex.join(['ionice','-c','3','nice','-n','19',cfg['launch']['python'],'-B','-c',
    "import base64,zlib;exec(compile(zlib.decompress(base64.b64decode("+repr(base64.b64encode(zlib.compress(script)).decode())+")),'<rehearsal-environment>','exec'))"])
argv=[cfg['desktop']['ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20',cfg['desktop']['target'],command]
(C/'241_environment_command.json').write_text(json.dumps(dict(argv=argv,state='started'),indent=2)+'\n',encoding='utf-8')
r=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,timeout=60)
(C/'241_environment.stdout.json').write_bytes(r.stdout)
(C/'241_environment.stderr.txt').write_bytes(r.stderr)
(C/'241_environment_command.json').write_text(json.dumps(dict(argv=argv,exit_code=r.returncode),indent=2)+'\n',encoding='utf-8')
assert r.returncode==0,r.stderr.decode(errors='replace')
v=json.loads(r.stdout)
print(json.dumps({k:v[k] for k in ('python','executable','uid','packages','all_dependencies_match','rehearsal_directory_exists','nice','io_class','free_bytes')}))
print('Unmatched dependencies:',[x['path'] for x in v['dependencies'] if not x['passed']])
print('Missing paths:',{k:x for k,x in v['data_path_metadata_only'].items() if not x['exists']})
print('CL308 command metadata:', '\n'.join(line for line in v['CL308_processes'].splitlines() if 'cl308' in line.lower()))
