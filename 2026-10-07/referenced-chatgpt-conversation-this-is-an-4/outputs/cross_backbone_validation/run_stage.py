"""Run audited phases in separate native processes and retain durable progress."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('stage',choices=['audit','full'])
    parser.add_argument('--config',default='config.server.json')
    args=parser.parse_args()
    root=Path(__file__).absolute().parent
    config=json.loads((root/args.config).read_text(encoding='utf-8'))
    output=Path(config['run_root'])
    env=dict(os.environ,PYTHONPATH=str(root/'legacy')+os.pathsep+str(root),OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',CUBLAS_WORKSPACE_CONFIG=':4096:8')
    phases=[('lock',None),('audit',None),('features',None),('sanity','SF'),('sanity','WF')]
    if args.stage=='full':
        phases += [('gains','SF'),('gains','WF'),('train','SF'),('train','WF'),('report',None),('relevance',None)]
    state=dict(stage=args.stage,pid=os.getpid(),status='running',completed=[])
    output.mkdir(parents=True,exist_ok=True)
    def save():
        temporary=output/'stage_progress.partial'
        temporary.write_text(json.dumps(state,indent=2),encoding='utf-8')
        temporary.replace(output/'stage_progress.json')
    for command,model in phases:
        state['current']=[command,model];save()
        call=[sys.executable,'-u','-m','cross_backbone',command,'--config',args.config]
        if model:call += ['--model',model]
        code=subprocess.run(call,cwd=root,env=env).returncode
        if code:
            state.update(status='failed',exitcode=code);save();raise SystemExit(code)
        state['completed'].append([command,model]);save()
    state.update(status='complete',exitcode=0);save()


if __name__=='__main__':main()
