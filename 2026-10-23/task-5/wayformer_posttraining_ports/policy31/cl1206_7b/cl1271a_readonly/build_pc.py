"""Generate a plaintext read-only request and evidence on PC. No host invocation."""
import ast,json,shlex
from derive import Z,derive,sha,need
def save(name,b):
    with (Z/name).open('xb') as f:f.write(b)
    print(name,len(b),sha(b))
args,config=derive()
src=(Z/'inspect241.py').read_text(encoding='utf-8')
ast.parse(src)
exe=config['python'][0]
need(exe=='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','executable')
data=json.dumps(config,ensure_ascii=False,separators=(',',':'))
cmd='set -eu\nulimit -c 0\nexec env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= '+exe+' -IBS -c '+shlex.quote(src)+' '+shlex.quote(data)+'\n'
save('ARGUMENTS.tsv',args)
save('PINS.json',(data+'\n').encode())
save('readonly.sh',cmd.encode())
print(args.decode())
