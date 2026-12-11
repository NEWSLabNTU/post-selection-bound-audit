"""Audit the new relay's own wrapper receipts, source and data evidence without printing payloads."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

task=Path(__file__).resolve().parents[1]
records=task/'records'
session=records/'S06_TRANSFER_02'
wrappers={'241':'cl131_post_seed2_tools/phase_b/ssh_log','142':'cl471_wayformer_training/remote/ssh142_log'}


def read(p):
    return json.loads(p.read_bytes())


def audit_relay():
    for host,logs in wrappers.items():
        calls=sorted(session.glob('*_'+host+'.json'))
        print('HOST',host,'receipts',len(calls))
        for p in calls:
            m=read(p)
            folder=task.parent/logs/f"{m['n']:04d}_{m['host']}"
            assert read(folder/'meta.json')==m
            print(p.name,folder.relative_to(task.parent),m['start'],m['end'],'rc',m['rc'],m['request_sha256'],m['stdout_sha256'])
            if m['rc']!=0:
                with (folder/'stdout.txt').open('rb') as f:
                    f.seek(max(0,(folder/'stdout.txt').stat().st_size-8192))
                    for line in f.read().splitlines():
                        if line.startswith(b'GUARD_STOP '):print(line.decode())
                print('error', (folder/'stderr.txt').read_bytes()[-1200:].decode('utf-8','replace'))
    for source in ('s06_step0.ps1','s06_boundary.py','s06_source_prefix.py','s06_resume_relay.py','s06_publish_role.py',
                   'guarded_source.py','relay_ledgers.py','s06_final_evidence_241.sh','s06_guard_review.py'):
        p=task/'exec'/source
        print('SOURCE',source,hashlib.sha256(p.read_bytes()).hexdigest())
        for i,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1):
            hits=re.findall(r'\b(?:sudo|rm|rmdir|unlink|mv|kill|pkill|mkdir|open|link|renameat2|copyfileobj|write|fsync)\b',line)
            if hits: print('operation',i,hits,line[:140])


def collect(n):
    folder=task.parent/wrappers['241']/f'{n:04d}_10.4.42.241'
    m=read(folder/'meta.json')
    src=task/'exec/s06_final_evidence_241.sh'
    assert hashlib.sha256(src.read_bytes()).hexdigest()==m['request_sha256'] and m['rc']==0
    raw=(folder/'stdout.txt').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==m['stdout_sha256']
    lines=raw.splitlines()
    meta={}
    for line in lines:
        if line.startswith(b'FILE '):
            _,name,length,sha=line.decode().split()
            meta[name]=(int(length),sha)
        if line.startswith(b'VALUE '):
            _,name,data=line.split(b' ',2)
            name=name.decode()
            payload=data+b'\n'
            want=meta[name]
            assert (len(payload),hashlib.sha256(payload).hexdigest())==want
            output=records/('S06_'+name.replace('/','_'))
            with output.open('xb') as f:f.write(payload)
            print('241 receipt',name,want)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--collect',type=int)
    args=cli.parse_args()
    if args.collect:collect(args.collect)
    else:audit_relay()
