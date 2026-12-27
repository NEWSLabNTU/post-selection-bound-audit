"""PC transport, original ssh_log for each 241 request, CPU only. Manifest locked."""
from pathlib import Path
import os, sys, subprocess, hashlib, json, re, zlib, datetime
HERE=Path(__file__).resolve().parent
wrapper=Path('cl131_post_seed2_tools/phase_b/ssh_log.py').resolve()
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha(wrapper.read_bytes())=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
man=(HERE/'records/inputs.json').read_bytes()
assert sha(man)=='9e46f3b7ea9b894ef9fa05da1df9046c5c23489c98deb797f7d6e127315d3eb1'
records=HERE/'records'
root='/mnt/evo/thsxw/cl1137_reader_real_inputs'
def push(blocks,name):
    path=records/(name+'.sh')
    with path.open('xb') as f:
        f.write(f"""set -euo pipefail
cd {root}
export TMPDIR=$PWD CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
umask 077
nice -n 15 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -c '
import sys,pathlib,shutil,hashlib,zlib,os
assert shutil.disk_usage(".").free >= 81*2**30
for line in sys.stdin.buffer:
    name,offset,expected,size,whole,codec=line.decode().split()
    buf=bytearray()
    for x in sys.stdin.buffer:
        if x==b"END\\n": break
        buf.extend(bytes.fromhex(x.decode()))
    b=zlib.decompress(buf) if codec=="z" else buf
    p=pathlib.Path(name)
    assert hashlib.sha256(b).hexdigest()==expected and p.resolve()==pathlib.Path.cwd()/p
    pos=int(offset)
    with p.open("ab" if pos else "xb") as f:
        assert f.tell()==pos
        assert f.write(b)==len(b)
    print("part",name,pos,len(b),expected,flush=True)
    if pos+len(b)==int(size):
        h=hashlib.sha256()
        with p.open("rb") as inp:
            for data in iter(lambda:inp.read(1048576),b""):h.update(data)
        print("arrived",name,p.stat().st_size,h.hexdigest(),"expected",size,whole,flush=True)
        assert h.hexdigest()==whole and p.stat().st_size==int(size)
print("TRANSFER_OK")
' <<'CL1137DATA'
""".encode())
        for k,off,b,size,h in blocks:
            size0=len(b)
            codec='raw' if k.endswith('.tar') else 'z'
            f.write(f'{k} {off} {sha(b)} {size} {h} {codec}\n'.encode())
            buf=b if codec=='raw' else zlib.compress(b,1)
            for i in range(0,len(buf),8192):
                f.write(buf[i:i+8192].hex().encode()+b'\n')
            f.write(b'END\n')
        f.write(b'CL1137DATA\n')
    print('sending',datetime.datetime.now().astimezone(),path.name,sha(path.read_bytes()),flush=True)
    x=subprocess.run([sys.executable,'-B','-X','utf8',str(wrapper),'10.4.42.241','--script',str(path),'--timeout','900'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    print(x.stdout.decode('utf8','replace'),flush=True)
    assert x.returncode==0 and b'TRANSFER_OK' in x.stdout and re.search(rb'host=10.4.42.241 rc=0',x.stdout)
    if name.startswith('tail_') and blocks[0][1]+len(blocks[0][2])==blocks[0][3]:
        assert ('arrived '+blocks[0][0]+' '+str(blocks[0][3])+' '+blocks[0][4]).encode() in x.stdout
def run():
    m=json.loads(man)
    if sys.argv[1]=='small':
        blocks=[]
        for k,(s,h) in m.items():
            if k.endswith('.tar'):continue
            b=Path(s).read_bytes()
            assert sha(b)==h
            blocks.append((k,0,b,len(b),h))
        push(blocks,'send_meta')
    elif sys.argv[1]=='history':
        k='inputs/native_history_stream_v1.tar'
        s,h=m[k]
        total=Path(s).stat().st_size
        with Path(s).open('rb') as f:
            assert total==2661324800
            for offset in range(1610612736,total,48*2**20):
                assert f.seek(offset)==offset
                b=f.read(48*2**20)
                assert len(b)==min(48*2**20,total-offset)
                push([(k,offset,b,total,h)],'tail_%010d'%offset)
    else:raise ValueError('mode')
if __name__=='__main__':run()
