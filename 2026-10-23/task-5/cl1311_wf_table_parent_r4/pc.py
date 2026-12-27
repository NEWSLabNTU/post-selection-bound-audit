"""Local adapter for a later authorized PC operator. No SSH, signing, polling or collector writes.
Import with this reviewed parent directory on the trusted source path.
"""
import base64
import json
import re
import zipfile
from pathlib import Path
from contract import (ADMIN,EXTERNAL,INTENT,MIG,PACKAGE,PY,REVIEW,REVIEW_RECEIPT,RUN,WF,
                      need,now,once,sha,valid,validate,wire)

HERE=Path(__file__).resolve().parent
T5=HERE.parent
ORIGINAL=T5/'cl1307_wf_womd_origin/a01'
LOG=T5/'cl471_wayformer_training/remote/ssh142_log'
OLD=T5/'cl1308_wf_womd_tables'

def checked(p,h):
    b=Path(p).read_bytes()
    need(b and valid(h) and sha(b)==h)
    return b

def trace(d,request):
    need(d.parent==LOG and re.fullmatch(r'\d+_10\.2\.15\.142',d.name))
    meta=(d/'meta.json').read_bytes()
    m=json.loads(meta)
    need(m['host']=='10.2.15.142' and m['n']==int(d.name.split('_')[0]) and m['rc']==0)
    need(m['request_sha256']==request and m['stderr_sha256']==sha(b'') and (d/'stderr.txt').read_bytes()==b'')
    return meta,checked(d/'stdout.txt',m['stdout_sha256'])

ACCEPTED='1c0306a8b210ad44454a2c3b4e3b5c1601fe1fa0f20644523bc28ce914c186f5'
OWNER='9882bd1dc734a2e6ea7846c8d3b9f9d96fe20ecb970ba4ac3eb62316d1928b27'

def original_chain():
    # Exactly the two reconciled communication holds are required. Never clear either.
    need({p.name for p in ORIGINAL.glob('collection*.HOLD*')}==
         {'collection.HOLD','collection_after_3143.HOLD'})
    report=json.loads(checked(T5/'cl1311_wf_origin/WF_T_RECEIPT_CL1311.json',ACCEPTED))
    need(report['status']=='ACCEPTED_PUBLIC_ONLY' and report['run']==WF and report['submit_count']==1)
    need(report['ssh_terminal']==3228 and report['reopened'] is False)
    need(report['PC_only_resumes']==[[3142,3143,3144],[3203,3204,3205]])
    for rel,h in report['sha256_relative_to_T5'].items():
        if rel in {f'cl471_wayformer_training/remote/ssh142_log/{i}_10.2.15.142/stdout.txt' for i in (3142,3203)}:
            need((T5/rel).read_bytes()==b'' and h==sha(b''))
        else:
            checked(T5/rel,h)
    for i in range(3051,3229):
        d=LOG/f'{i}_10.2.15.142'
        meta=(d/'meta.json').read_bytes()
        if i in (3142,3203):
            m=json.loads(meta)
            need(m['rc']==255 and (d/'stdout.txt').read_bytes()==b'')
            checked(d/'stderr.txt',m['stderr_sha256'])
        else:
            need(meta==(ORIGINAL/f'receipt_{i}.json').read_bytes())
            need((d/'stderr.txt').read_bytes()==b'')
    checked(ORIGINAL/'collect.py','077ce65935b54f8048d5224f2b3124368827715235afd066cc1a233487baf879')
    checked(ORIGINAL/(WF+'.ACTIVE.json'),'aabf75d20880c6cd140e6cf0534f65f1491dccbbe06706d841cc6da162c4f34e')
    started=json.loads(checked(ORIGINAL/(WF+'.STARTED.json'),'463e3ba79620dfe20f9e2ab27cb0b92d1a0f7afaf5bf4dbc7554ae225854af1a'))
    need(started['submit_count']==1 and started['pid']==989278 and started['outer_pid']==989273)
    need(started['visible']==MIG and started['intent_sha256']==INTENT)
    _,launch=trace(LOG/'3046_10.2.15.142','fff7ed82350baeea4ee778eb6a45dcf776bdbc361f0d61ee25f2bb4838c99ae8')
    need(sha(launch)=='1a6351463de04482d91017a61b121a4c7ee821a7a682ba553b7d837fabfdc618')
    raw={n:(ORIGINAL/n).read_bytes() for n in ADMIN}
    terminal=json.loads(raw['terminal.json'])
    d=Path(terminal['ssh']).resolve(strict=True)
    meta,out=trace(d,'298528cbe132593873714c56ebae7ca52b630ab4720bb53e000898fb86dd303a')
    need((ORIGINAL/('receipt_'+d.name.split('_')[0]+'.json')).read_bytes()==meta)
    lines=out.decode().splitlines()
    need(lines[1]==INTENT+'  '+WF+'.intent' and lines[2]=='989273 dead=1 rc=0')
    need(lines[3]=='OUTER_START 2026-12-16T04:27:47.773691+00:00 989273' and lines[4]=='SUBMIT_PID 989278')
    need(all(k in launch.decode().splitlines() for k in lines[3:5]))
    need(lines[5]==terminal['exit'] and lines[-3]==terminal['end'])
    public=raw['public.json']
    need(lines[6]==f'PUBLIC_SHA256 {sha(public)} {len(public)}')
    need(all(x.startswith('PUBLIC ') for x in lines[7:-3]))
    need(b''.join(base64.b64decode(x[7:],validate=True) for x in lines[7:-3])==public)
    need(lines[-2]==sha(raw['administrative.json'])+'  '+WF+'.administrative.json')
    need((lines[-1]+'\n').encode()==raw['administrative.json'])
    return raw,sha(meta),sha(out)

def prepare(*,authenticated_record,authenticated_sha256,originals):
    """The operator authenticates scope, dates, signers and originals outside this program.
    Supply the actual external decision binding file and independently authenticated digest.
    The file and hashes alone do not prove authorization. No fabricated decision or default.
    """
    review=T5/'cl1308_wf_tables_independent_review'
    checked(review/'REVIEW_WF_TABLE_CL1308_r2.md',REVIEW)
    checked(review/'CLAIMS_REVIEW_WF_TABLE_CL1308_r2.txt',REVIEW_RECEIPT)
    checked(OLD/'WF_TABLE_REVIEW_CL1308.zip',PACKAGE)
    need(set(originals)==EXTERNAL)
    proof={k:checked(*originals[k]) for k in EXTERNAL}
    need(sha(proof['wft_acceptance'])==ACCEPTED)
    need(sha(proof['owner_freeze'])==sha(proof['table_permission'])==OWNER)
    need(sha(proof['scientific_review'])=='f94750d43a691acc692213555508a001a49ad3037659ee48b6ce24770c64fd04')
    checked(T5/'cl1308_keyan10/WOMD_WF_SIGN_CL1308.md','b42bd1541d4a8e4961a8d2dbe993d9b2c4f0dfe17ea87ca152d6c69044549c0d')
    checked(T5/'cl1308_keyan10/CLAIMS_WOMD_WF_SIGN_CL1308.txt','299b0e369b2c485968a135870d7493291790eee6e76657babf1e5d8d45cea3e9')
    from contract import MODULE,ADDENDUM
    checked(T5/'cl1308_keyan10/wf/MODULE_WOMD_v0_6_CL1308.txt',MODULE)
    checked(T5/'cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md',ADDENDUM)
    manifest=(HERE/'FILES.json').read_bytes()
    mh=sha(manifest)
    # The original-domain operator checks the reviewed package and its exact entry before binding.
    with zipfile.ZipFile(HERE/'PARENT_ENTRY.zip') as z:
        files=json.loads(manifest)
        need(len(z.namelist())==len(files)+1 and set(z.namelist())==set(files)|{'FILES.json'})
        need(z.read('FILES.json')==manifest and all(sha(z.read(n))==h for n,h in files.items()))
        with zipfile.ZipFile(OLD/'WF_TABLE_REVIEW_CL1308.zip') as old:
            for n in files:
                if n.startswith('cl1308_wf_womd_tables/'):need(old.read(n)==z.read(n))
    authority=checked(authenticated_record,authenticated_sha256)
    record=json.loads(authority)
    need(record['proof']=={k:sha(v) for k,v in proof.items()})
    need(record['pc_sha256']==sha(Path(__file__).read_bytes()))
    need(record['contract_sha256']==sha((HERE/'contract.py').read_bytes())==files['contract.py'])
    need('authority_sha256' not in record)
    record['authority_sha256']=sha(authority)
    raw,meta,out=original_chain()
    need(record['ssh_meta']==meta and record['ssh_stdout']==out)
    validate(record,raw,mh)
    # New PC directory is the local exclusive lock. Never reuse an incomplete reservation.
    folder=HERE/RUN
    folder.mkdir()
    active=wire(dict(record=record,reserved=now()))
    once(folder/'ACTIVE.json',active)
    for name,data in raw.items():once(folder/name,data)
    return dict(pc_claim=sha(active),manifest=mh,receipts={k:sha(v) for k,v in raw.items()})

def accept_once(raw_outer, remote_files):
    """Only after the authenticated transport returns the parent process's real exit evidence.
    remote_files are administrative receipts only. Never retrieve table bytes here.
    """
    folder=HERE/RUN
    once(folder/'RETURN_CLAIM.json',wire({'received':now()}))
    once(folder/'OUTER.json',wire(raw_outer))
    active=(folder/'ACTIVE.json').read_bytes()
    record=json.loads(active)['record']
    need(raw_outer['rc']==0 and raw_outer['run']==RUN and raw_outer['pc_claim']==sha(active))
    need(raw_outer['manifest']==record['manifest'])
    need(set(remote_files)=={'start.json','pid.json','claim.json','runtime.json','close.json','raw.json','complete.json'})
    end=json.loads(remote_files['complete.json'])
    need(end['run']==RUN and end['pc_claim']==sha(active) and end['manifest']==record['manifest'])
    need(raw_outer['complete_sha256']==sha(remote_files['complete.json']))
    need(end['receipts']=={k:sha(v) for k,v in remote_files.items() if k!='complete.json'})
    items={k:json.loads(v) for k,v in remote_files.items()}
    need(items['raw.json']['rc']==0 and items['start.json']['pc_claim']==sha(active))
    need(items['start.json']['manifest']==items['claim.json']['manifest']==record['manifest'])
    need(items['claim.json']['pc_claim']==sha(active))
    need(items['runtime.json']['exe']==PY and items['close.json']['independent_match'] is True)
    need(items['claim.json']['terminal_sha256']==items['close.json']['terminal_sha256']==end['terminal_sha256'])
    from contract import ENTRY,stamp
    argv=[PY,'-I','-B',(ENTRY/'supervisor.py').as_posix(),record['manifest'],sha(active),'child']
    need(items['start.json']['argv']==argv and items['start.json']['argv_sha256']==sha(wire(argv)))
    need(stamp(raw_outer['started'])<=stamp(items['start.json']['started'])<=stamp(items['claim.json']['utc'])
         <=stamp(items['close.json']['closed'])<=stamp(items['raw.json']['utc'])<=stamp(end['utc'])<=stamp(raw_outer['finished']))
    need(items['start.json']['outer_pid']==raw_outer['pid']==items['raw.json']['outer_pid'])
    need(len({items[k]['pid'] for k in ('pid.json','claim.json','runtime.json','close.json','raw.json')})==1)
    need(items['close.json']['sha256']==end['sha256'] and end['terminal_sha256']==record['source']['terminal.json'])
    from contract import OUTPUTS
    need(set(end['sha256'])==OUTPUTS and all(valid(h) for h in end['sha256'].values()))
    for name,data in remote_files.items():once(folder/name,data)
    once(folder/'ACCEPTED.json',wire(dict(run=RUN,complete=sha(remote_files['complete.json']),at=now())))
    return dict(run=RUN,terminal_sha256=end['terminal_sha256'],sha256=end['sha256'])
