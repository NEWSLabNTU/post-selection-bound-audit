"""Harmless local interpreter mechanism probe; never imports candidate or connects remotely."""
from pathlib import Path
import json,subprocess,sys,hashlib
R=Path(__file__).resolve().parent/'mechanism_probe';R.mkdir()
source="import argparse,sys\ndef native_function(): pass\nprint('BEFORE',__name__,globals().get('__file__'),flush=True)\nargparse.ArgumentParser().parse_args()\n"
p=R/'toy.py';p.write_text(source,encoding='utf8')
command="import sys,json; m=sys.modules['__main__']; print('AFTER '+json.dumps(dict(has_file=hasattr(m,'__file__'),name=m.__name__,function_file=m.native_function.__code__.co_filename,function_module=m.native_function.__module__,spec=str(m.__spec__))))\n"
rows=[]
for name,args in [('help',['--help']),('normal',[])]:
 q=subprocess.run([sys.executable,'-B','-i',str(p),*args],input=command,text=True,capture_output=True,timeout=15)
 (R/(name+'.stdout.txt')).write_text(q.stdout,encoding='utf8');(R/(name+'.stderr.txt')).write_text(q.stderr,encoding='utf8')
 observed=json.loads(next(x[6:] for x in q.stdout.splitlines() if x.startswith('AFTER ')))
 rows.append(dict(case=name,rc=q.returncode,observed=observed,expected=dict(name='__main__',function_file=str(p),function_module='__main__',spec='None',has_file=False),match=observed==dict(name='__main__',function_file=str(p),function_module='__main__',spec='None',has_file=False)))
out=dict(interpreter=sys.executable,version=sys.version,platform=sys.platform,rows=rows,source_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
(R/'RESULT.json').write_text(json.dumps(out,indent=2),encoding='utf8');print(json.dumps(out))
