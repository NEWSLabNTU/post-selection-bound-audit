"""Sequential dependent stages, explicit durable progress and failures."""
import subprocess,sys,time,traceback
from common import *
def run(script,args):
 key=script.removesuffix('.py')+'_'+'_'.join(args);write(ROOT/'STATUS.json',dict(status='running',stage=key,UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),sealed_access=False))
 with (ROOT/(key+'.log')).open('a',encoding='utf-8') as log:subprocess.run([sys.executable,str(ROOT/script),*args],stdout=log,stderr=subprocess.STDOUT,check=True,cwd=ROOT)
def main():
 try:
  verify_registration();run('tests.py',['preflight'])
  for name in ['SF','WF']:run('data.py',[name])
  run('tests.py',['data']);run('train.py',['inner']);run('choose.py',[]);run('train.py',['refit'])
  for name in ['SF','WF']:run('evaluate.py',[name])
  run('report.py',[]);write(ROOT/'STATUS.json',dict(status='complete',sealed_access=False,UniTraj_executed=False,UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())))
 except Exception as e:
  status=read(ROOT/'STATUS.json');status.update(status='failed',error=repr(e),traceback=traceback.format_exc());write(ROOT/'STATUS.json',status);raise
if __name__=='__main__':main()
