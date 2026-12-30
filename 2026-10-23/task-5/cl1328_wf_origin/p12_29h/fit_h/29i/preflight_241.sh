nvidia-smi --help >/dev/null 2>&1 || exit 40
set -eu
ulimit -c 0
export CUDA_VISIBLE_DEVICES=''
exec /usr/bin/python3 -IBS - <<'WF_P12_29I'
import hashlib,json,os,pwd,resource,socket,stat,sys
ROUTE={"app":"/home/thsxw/WF-O-CL1307-a01.entry","code":{"adapter":"21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a","history":"14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f","ledger":"8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a","storage":"3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"},"config_pin":"02a50f672f30d8b7a92e2a2db90cf532145707a75098df613c78bb734248464e","fixed":{"06_HEADER":"/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger/HEADER.json","06_INDEX":"/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger/INDEX.json","07_HEADER":"/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s07_full_actions/ledger/HEADER.json","07_INDEX":"/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s07_full_actions/ledger/INDEX.json","08_HEADER":"/home/thsxw/wf_p7_cl1020/sets/s08_full_actions/ledger/HEADER.json","08_INDEX":"/home/thsxw/wf_p7_cl1020/sets/s08_full_actions/ledger/INDEX.json","F":"/home/thsxw/WF-O-CL1307-a01.entry/F.json","cache":"/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/action_cache/INDEX.json","excluded":"/mnt/evo/thsxw/womd_eval/formal_v1/EXCLUDED_INPUT_WINDOWS.jsonl","stage":"/mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl"},"manifest_pin":"b1579d569a96ab3f9cebd90c76db4246ea9ef9dedeb45386dca5bab41be1173b"}
def identity():
    return (socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()!=0 and
            pwd.getpwuid(os.getuid()).pw_name=='thsxw' and sys.flags.isolated and
            sys.dont_write_bytecode and sys.flags.no_site and not sys.flags.optimize and
            os.environ.get('CUDA_VISIBLE_DEVICES')=='' and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
def require(ok):
    if not ok:raise ValueError()
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def sig(s):
    return s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns,s.st_mode
def fixed(p,software=False):
    require(p.startswith('/') and all(z not in ('','.','..') for z in p.split('/')[1:]))
    parts=p.split('/')[1:]
    dirs=os.O_PATH|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC
    at=os.open('/',dirs)
    try:
        for part in parts[:-1]:
            nxt=os.open(part,dirs,dir_fd=at)
            os.close(at)
            at=nxt
        leaf=parts[-1]
        def stamp():
            s=os.stat(leaf,dir_fd=at,follow_symlinks=False)
            require(stat.S_ISREG(s.st_mode) and s.st_size>0)
            return sig(s)
        before=stamp()
        if not software:
            return 'REGULAR'
        require(before[2] <= 8*1024*1024)
        flags=os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK
        with os.fdopen(os.open(leaf,flags,dir_fd=at),'rb') as f:
            require(sig(os.fstat(f.fileno()))==before)
            b=f.read(before[2]+1)
            require(len(b)==before[2] and stamp()==before==sig(os.fstat(f.fileno())))
            return b
    finally:
        os.close(at)
def check():
    if not identity():return 41,{'identity':'HOLD'}
    d=ROUTE
    out={}
    for role,p in d['fixed'].items():
        try:out[role]=fixed(p)
        except FileNotFoundError:out[role]='ABSENT'
        except Exception:out[role]='HOLD'
    root=d['app']+'/'
    key='source_manifest'
    try:
        raw=fixed(root+'FILES.json',True)
        require(sha(raw)==d['manifest_pin'])
        m=json.loads(raw)
        require(m['F.json']==d['config_pin'])
        out[key]='MATCH'
        for key,want in d['code'].items():
            rel='wfledger/'+key+'.py'
            require(sha(fixed(root+rel,True))==m[rel]==want)
            out[key]='MATCH'
    except Exception:
        out[key]='HOLD'
        return 43,out
    return (0 if all(out[role]=='REGULAR' for role in d['fixed']) else 43),out
def main():
    try:rc,facts=check()
    except Exception:rc,facts=44,{'administrative':'HOLD'}
    print('WF_P12_PREREQ',json.dumps(dict(code=rc,facts=facts,data_opened=False,
          input_digests_checked=False,read_authorized=False),sort_keys=True,separators=(',',':')),flush=True)
    return rc
if __name__=='__main__':
    sys.exit(main())
WF_P12_29I
