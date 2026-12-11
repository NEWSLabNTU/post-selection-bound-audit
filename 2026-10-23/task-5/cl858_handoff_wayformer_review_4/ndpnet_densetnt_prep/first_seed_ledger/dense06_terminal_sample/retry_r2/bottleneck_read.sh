python3 -B - <<'PY'
import pathlib,time,json,os,subprocess,datetime
p=pathlib.Path('/proc/631116')
def snap():
 s=(p/'stat').read_text().split(); return dict(time=datetime.datetime.now().astimezone().isoformat(),ticks=[int(s[i]) for i in [13,14,41]],io=(p/'io').read_text(),sched=(p/'schedstat').read_text(),status=[x for x in (p/'status').read_text().splitlines() if x.startswith(('Threads:','Cpus_allowed_list:'))],disk=pathlib.Path('/proc/diskstats').read_text())
a=snap();print('A',json.dumps(a),flush=True)
print(subprocess.run(['nvidia-smi','pmon','-c','5','-s','um'],capture_output=True,text=True).stdout,flush=True)
time.sleep(5)
print('B',json.dumps(snap()),flush=True);print('HZ',os.sysconf('SC_CLK_TCK'))
w=pathlib.Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
for name in ['entry/predict_ledger_133.py','sources/densetnt/formal/scenario_to_m2i.py','sources/densetnt/formal/womd_dense.py']:
 f=w/name
 print('SOURCE',f);print(f.read_text() if f.exists() else 'MISSING')
print('NATIVE_FILES');print('\n'.join(str(x) for x in (w/'sources/densetnt/formal').glob('**/*') if x.name in ['vectornet.py','decoder.py']))
PY
