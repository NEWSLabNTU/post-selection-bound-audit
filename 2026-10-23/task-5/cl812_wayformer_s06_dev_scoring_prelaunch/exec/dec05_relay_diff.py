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
expected="9e9a7b33f8538999d65b2ff96b3243fd1044d52319bda130c87c4eda85e1a423"
name="compare/DIFFERENCES.jsonl"
assert output(a,"cd "+src+" && sha256sum "+name).decode().split()[0]==expected
size,sha=copy_batch([name])
assert output(b,"cd "+dst+" && sha256sum "+name).decode().split()[0]==expected
(root/"records/DEC05_DIFF_VERIFIED.txt").write_text(f"{size} {sha} {expected} {guard()} training finished\n")