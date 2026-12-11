"""Transfer only the named certificate and receipts, bounded in-memory, after training."""
import hashlib
from pathlib import Path
import re
import shlex
import shutil
import subprocess

root = Path(__file__).resolve().parents[1]
src = '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/certificate_r7_a02'
dst = '/home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01'
ssh = ['ssh', '-oBatchMode=yes', '-oStrictHostKeyChecking=yes', '-oConnectTimeout=15']
a = ssh + ['-oUserKnownHostsFile=' + str(root.parent/'cl471_wayformer_training/remote/known_hosts_142'), 'thsxw@10.2.15.142']
b = ssh + ['thsxw@10.4.42.241']

def output(host, command):
    return subprocess.check_output(host+[command])

def guard():
    free = shutil.disk_usage(root).free
    if free < 80_000_000_000:
        raise ValueError(f'D disk guard {free}')
    return free

def copy_batch(names):
    args = ' '.join(map(shlex.quote, names))
    send = 'cd '+src+' && nice -n 19 ionice -c 3 tar -cf - -- '+args
    recv = 'cd '+dst+' && umask 077 && tar --no-same-owner -xf -'
    h = hashlib.sha256()
    size = 0
    with subprocess.Popen(a+[send], stdout=subprocess.PIPE) as reader, subprocess.Popen(b+[recv], stdin=subprocess.PIPE) as writer:
        while block := reader.stdout.read(1024*1024):
            guard()
            writer.stdin.write(block)
            h.update(block)
            size += len(block)
        writer.stdin.close()
        assert reader.wait()==writer.wait()==0
    return size,h.hexdigest()

guard()
output(b,'umask 077; mkdir -p '+dst+'/ledger '+dst+'/compare')
manifest=(root/'records/DEC05_CERT_SHA256.txt').read_bytes()
assert hashlib.sha256(manifest).hexdigest()=='057de643bce4c9d08351ff649737da1342b86c9bafed6f7e519935e0dca0c1cf'
verified=(root/'records/DEC05_TRANSFER.txt').read_text().splitlines()
end=sum(int(row.split()[1]) for row in verified)
assert [int(row.split()[0]) for row in verified]==list(range(0,end,100))
assert end==3300
want = {}
for row in manifest.decode().splitlines():
    sha,name = row.split()
    assert re.fullmatch(r'ledger/[\w.-]+|access_check\.json|compare/RECEIPT\.json',name)
    want[name]=sha
assert want['ledger/INDEX.json']=='f695e7267eb4c7720dbfd97dc10a0a4c5b301213e4539f47d09ad240732d2d09'
assert want['access_check.json']=='7facdba8f6e367609ccda6de696aa5540353e8b02f7ee1933c5f3b14d62068b7'
assert want['compare/RECEIPT.json']=='03cc9b95659f1ae4efc15584fcc43279adaae6676f444515ed39b9c4d37800cf'
assert manifest == (root/'records/DEC05_CERT_SHA256.txt').read_bytes()
names=list(want)
prefix=''.join(want[n]+'  '+n+'\n' for n in names[:end]).encode()
confirmed=subprocess.run(b+['cd '+dst+' && sha256sum -c --status -'],input=prefix,check=True)
print('verified remote prefix',end,flush=True)
for i in range(end,len(names),100):
    batch=names[i:i+100]
    args=' '.join(map(shlex.quote,batch))
    check='cd '+dst+' && sha256sum -- '+args
    expected=''.join(want[n]+'  '+n+'\n' for n in batch).encode()
    already=subprocess.run(b+[check],capture_output=True)
    if already.returncode==0 and already.stdout==expected:
        with (root/'records/DEC05_TRANSFER.txt').open('a') as out:
            print(i,len(batch),0,hashlib.sha256(expected).hexdigest(),guard(),'verified after interruption',file=out)
        continue
    size,sha=copy_batch(batch)
    assert output(b,check)==expected
    with (root/'records/DEC05_TRANSFER.txt').open('a') as out:
        print(i,len(batch),size,sha,guard(),'verified training finished',file=out)
    print(i,len(names),size,flush=True)
