from target import remote,r
from stage import stage
from pathlib import Path
import json,sys,hashlib,shlex
mode=sys.argv[1]
ex=r.parents[1]
a='ref_a' if mode in ('resume','identical') else 'native_a'
b={'resume':'ref_c','identical':'ref_b','native-description':'native_b'}[mode]
def output(arm): return json.loads((r/arm/'s2_bound.json').read_bytes())['fields']['output_dir']['value']
arg=' --parameter-names "$(find '+output(a)+'/runs -name parameter_names.json)"' if mode=='native-description' else ''
ref=(ex/'compare_acceptance.py').read_text(encoding='utf8')
command="set -eu\ncd "+stage+"\ncat > compare_"+b+".py <<'PY'\n"+ref+"\nPY\nexport HOME="+stage+"/"+a+"/home PYTHONPATH="+stage+"/"+a+"/entry CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1\n/home/thsxw/cl464/venv310/bin/python -B compare_"+b+".py "+mode+" "+output(a)+" "+output(b)+" --epoch 2"+arg+"\n"

if mode=='identical':
    invocation=command.splitlines()[-1]
    command=command[:-len(invocation)-1]+invocation.replace('--epoch 2','--epoch 1')+'\n'+invocation+'\n'
remote('compare_'+b,command,600)
