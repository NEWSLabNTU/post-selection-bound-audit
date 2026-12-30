nvidia-smi --help >/dev/null 2>&1 || exit 71
exec nice -n 19 python3 -I -B -S -X utf8 - <<'PY'
import os, stat, pwd, re, json, sys
BASE='/home/thsxw/womd_recv_v1/ndpnet/'
INPUT='/mnt/evo/thsxw/cl1137_reader_real_inputs/'
REF='/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/ledger_refs.json'
MARK=BASE+'LANDED_CL1169.json'
KEYS=('20261006','20261007','20261008')
def check(ok,code):
    if not ok: raise RuntimeError(code)
def host(connection,uid,euid,user):
    v=connection.split()
    check(len(v)==4 and v[2]=='10.4.42.241','host')
    check(uid==euid and uid!=0 and user=='thsxw','account')
def unique(pairs):
    d=dict(pairs)
    check(len(d)==len(pairs),'duplicate')
    return d
def observe(path,body):
    check(not body or path in (REF,MARK),'scope')
    parts=path.split('/')
    check(parts[0]=='' and all(k not in ('','.','..') for k in parts[1:]),'path')
    flags=os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY
    fd=os.open('/',flags)
    try:
        for k in parts[1:-1]:
            child=os.open(k,flags,dir_fd=fd)
            os.close(fd)
            fd=child
        name=parts[-1]
        s=os.stat(name,dir_fd=fd,follow_symlinks=False)
        check(stat.S_ISREG(s.st_mode) and s.st_size>0,'regular')
        sig=lambda st:(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)
        if not body:return sig(s)
        check(s.st_size<=1048576,'admin-size')
        with os.fdopen(os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd),'rb') as h:
            check(sig(os.fstat(h.fileno()))==sig(s),'changed')
            raw=h.read(s.st_size+1)
            check(len(raw)==s.st_size and sig(os.fstat(h.fileno()))==sig(s),'changed')
        return json.loads(raw,object_pairs_hook=unique)
    finally:os.close(fd)
def inspect_pair(read):
    refs=read(REF,True)
    landed=read(MARK,True)
    check(set(refs)==set(KEYS) and landed['model']=='ndpnet' and landed['verified'] is True,'records')
    files=landed['files']
    check(tuple(t['seed'] for t in files)==tuple(map(int,KEYS)),'seed-order')
    todo=[(INPUT+k,None) for k in ('inputs/windows.jsonl','inputs/indexes/cache/WINDOWS.jsonl','k31_a.jsonl')]
    for key,t in zip(KEYS,files):
        b=refs[key]
        stem='ndpnet_'+key
        check(b['manifest']==t['manifest']==stem+'.manifest.json' and t['file']==stem+'.bin','names')
        check(all(type(b[k]) is str and re.fullmatch('[0-9a-f]{64}',b[k])
                  for k in ('payload','manifest_sha','checkpoint','S0_F0_sha')),'format')
        check(b['manifest_sha']==t['manifest_sha256'] and b['payload']==t['sha256'],'binding')
        check(t['bytes']==3299254*2933 and type(t['manifest_bytes']) is int and t['manifest_bytes']>0,'extent')
        todo.extend([(BASE+stem+'.manifest.json',t['manifest_bytes']),(BASE+stem+'.bin',t['bytes'])])
    check(len({b['checkpoint'] for b in refs.values()})==3,'seed-checkpoints')
    nodes=set()
    for path,size in todo:
        dev,ino,n,_=read(path,False)
        check(n>0 and (size is None or size==n),'size')
        check((dev,ino) not in nodes,'alias')
        nodes.add((dev,ino))
    check(len(nodes)==9,'count')
    return 'NDP_ADMIN_ONLY pair=2 seeds=3 metadata=9'
def main():
    host(os.environ.get('SSH_CONNECTION',''),os.getuid(),os.geteuid(),pwd.getpwuid(os.geteuid()).pw_name)
    print(inspect_pair(observe))
if __name__=='__main__':
    try:main()
    except RuntimeError as exc:
        why=str(exc)
        print('STOP',why if why in ('host','account','scope','path','regular','admin-size','changed','duplicate','records','seed-order','names','format','binding','extent','seed-checkpoints','size','alias','count') else 'runtime')
        sys.exit(1)
    except Exception as exc:
        print('STOP',type(exc).__name__)
        sys.exit(1)
PY
