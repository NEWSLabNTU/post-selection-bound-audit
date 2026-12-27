nvidia-smi --help >/dev/null || exit 20
set -eu
ulimit -c 0
exec /usr/bin/env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= /usr/bin/python3 -IBS - <<'PY_OWNER'
"""Single-purpose review candidate. No call on import. The request template supplies a public key."""
import hashlib
import os
import re
import stat
import subprocess
import sys

SOURCE='/home/thsxw/cl1329_b2_01/item4run03/out/densetnt/item4_densetnt.txt'
FILE_SHA='1a86f225e609a3dd1bf6a1971b7aac9803495f63fd141ab35a54540dfbce28ec'
SIZE=16937
OPENSSL='/usr/bin/openssl'
LABEL=b'T5-DONOR-v1\x00'
NUM=rb'-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:e[+-][0-9]+)?'
ROW=re.compile(rb'I4_SMINUS DenseTNT all Sdonor\|F0 (diff=(?:NA|'+NUM+rb') A95=(?:NA|'+NUM+rb','+NUM+rb')) SIM95=NA')

class Closed(Exception):
    pass

def require(ok,category):
    if not ok:
        raise Closed(category)

def inspect_meta(st,uid):
    require(stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600
            and st.st_size==SIZE and st.st_uid==uid and st.st_nlink==1,'metadata')
    return (st.st_dev,st.st_ino,st.st_mtime_ns,st.st_ctime_ns)

def extract(buf,expected):
    require(len(buf)==SIZE,'length')
    require(hashlib.sha256(buf).hexdigest()==expected,'identity')
    # Match line starts only. No decoding, splitting or inspection of unrelated quantities.
    hits=list(re.finditer(rb'^I4_SMINUS DenseTNT all Sdonor',buf,re.M))
    require(len(hits)==1,'count')
    start=hits[0].start()
    end=buf.find(b'\n',start)
    require(end>=0,'format')
    matched=ROW.fullmatch(buf,start,end)
    require(matched is not None,'format')
    ns=[m.end() for m in re.finditer(rb'^I4_Q DenseTNT all(?=\s|$)',buf,re.M)]
    require(ns and all(buf.startswith(b' n=5858 ',i) for i in ns),'support')
    return matched.group(1)

def once():
    require(os.path.realpath(SOURCE)==SOURCE,'path')
    uid=os.geteuid()
    before=inspect_meta(os.stat(SOURCE,follow_symlinks=False),uid)
    flags=os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK
    with os.fdopen(os.open(SOURCE,flags),'rb') as f:
        require(before==inspect_meta(os.fstat(f.fileno()),uid),'binding')
        buf=f.read(SIZE+1)
        require(before==inspect_meta(os.fstat(f.fileno()),uid),'binding')
        require(before==inspect_meta(os.stat(SOURCE,follow_symlinks=False),uid),'binding')
    return extract(buf,FILE_SHA)

def encrypt(exe,keypath,row,options):
    require(0<len(row)<=200,'size')
    padded=(LABEL+row).ljust(256,b'\x00')
    cmd=[exe,'pkeyutl','-encrypt','-pubin','-keyform','DER','-inkey',keypath,
         '-pkeyopt','rsa_padding_mode:oaep','-pkeyopt','rsa_oaep_md:sha256',
         '-pkeyopt','rsa_mgf1_md:sha256']
    p=subprocess.run(cmd,input=padded,capture_output=True,timeout=15,**options)
    require(p.returncode==0 and not p.stderr and len(p.stdout)==384,'envelope')
    return p.stdout

def seal(der,row):
    # Public key only via inherited descriptor. Plaintext only on local process stdin.
    r,w=os.pipe()
    try:
        try:
            require(os.write(w,der)==len(der),'public')
        finally:
            os.close(w)
        return encrypt(OPENSSL,'/dev/fd/'+str(r),row,dict(pass_fds=(r,)))
    finally:
        os.close(r)

def main(public_hex):
    try:
        der=bytes.fromhex(public_hex)
        require(len(der)==422,'key')
        seal(der,b'preflight')
        cipher=seal(der,once())
        sys.stdout.buffer.write(b'DONOR_V1 OK rows=1 sha_match=yes box='+cipher.hex().encode('ascii')+b'\n')
        sys.stdout.buffer.flush()
        return 0
    except BaseException:
        # No exception data or plaintext in either stream.
        return 21

sys.exit(main('308201a2300d06092a864886f70d01010105000382018f003082018a0282018100cfa612cf63c2d59bfdc12f942dd78d0701a58c66e4520540a21bcccdf0d80629e5da603900e3f3947799f1aec58d3ead44dfd570b37208a01840b26942bff212800f1a9dbd893a62b0ce9361b1d0462f69e01e84654bc6f372ea77b1108b61576f663ca1f8a50d11aae44c96bab1b2f38885a23527ec0b0c5307710ceb6310f5f042972b7ed6675792ff0c17d6b7ed435f0b8fefe5cfc13eb4a1aa37ca95cde6a564decbcab3897172567227b11a455175e396c815646cbd061506830cf368e5d48aa1dceb84677a2e600aa978c86a1207ba46f7de8e3a27a6d96061c194a62f72e0c7b3e588e19296bcd5aa762f4299d21be099ddd3418defaa2dbc6faf29711f12a3b8ccc22f5b059f34f8de557535dc6c13f2120ae7ef577e10558c634106fdac92dbe822a11640cf7a129c7b9a899b1fd1f007cd00ea87cfbfb451f0d33046a39c24aa239a4beaf74dea33841e25fa80dd4305292e8e8ac75e3f1a297b988e64f5a69b8e3544f4812aab0683badadc5b473ef2fb6ead8785ec703ba013910203010001'))
PY_OWNER
