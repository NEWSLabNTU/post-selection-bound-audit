from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)
def clean(s):
    s=re.sub(r'(?i)[a-z0-9]{30,}', '[pin]',s)
    s=re.sub(r'(?i)(?:[a-z]:|T5)?[/\\][^ ，。；\]\)）\n]*?(?:private|restricted|sealed|custody_27|handoff02)[^ ，。；\]\)）\n]*','[protected]',s)
    s=re.sub(r'(?<!\w)[+-]?\d+\.\d+(?:[eE][-+]?\d+)?','[fraction]',s)
    return s
items=[["DISPATCH_MTR_SAME_SCOPE_R2_20261227","cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c","643ce283d920a4a7f728b639ebb92bdb2015d216ec86a5f7a5d675f192ac630b"],["DISPATCH_SC_GIVEWAY_241_PC_20261227_r3","7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64","d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32"],["DISPATCH_MTR_SCG_RESUME_ONCE_20261227","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de","a210b251d03fbf196bf3c76e9b3c832af06188810b7c37806941a94ac0e9c0f7"],["DISPATCH_MTR_SPEED_CUSTODIAN_20261227","45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d","2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0"],["PREP_SPEED_SOURCE_PC_20261227_r2","e46131064c6865cab8abafde652634cd9a5b2ac7a7e55efa5368c9309d8ce9ba","0532c2b7ff9fb60121147d3c04500969853834791470a86eca05df15b33d2361"],["SUPP_SPEED_SEGMENTS_PC_20261227","32a4361c6470d766d3793fc7a824867101ce9e1be954a436bdd3bdfe79c57a0f","79f324344e42fc026d37233f29048fa83f9ccb0e3e8b09efe05107267fc5e471"],["RECEIPT_JOINT_AND_POSTJOINT_PC_20261227","fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67","17c0b6781a864465edfe36cfa929b9ae9dfc764bba7737fac06d02d171279287"],["RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226","b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d","1518795cf47d34f98aada56ec77b27dffc449292bb7d2df5c01956178c242f1a"],["MTR_SPEED_ROUTE_PC_20261227","07fca56d25913d954a31f72edbfb1513e02b191711ed16be2d71229e27f30c14","38c19e833ee509feb8870bc026d28f53ebf35f8eeec85b736665b04393d97f3a"]]
for k,h,rh in items:
    v=order(k,h,rh)
    say('SOURCE',k)
    for n,l in enumerate(v,1):
        if l.startswith(chr(96)*3+'claims') or l.startswith(chr(96)*3+'access'):break
        if l and not l.startswith(('SUPERSEDED','python ','T5\\')):say(n,clean(l))
    for line in v:
        if ' | sha | ' in line and line.startswith(('C1226 ','C1500 ','C1516 ','C315 ','C505 ','C560 ','C1228 ')):say('cited',line.split(' | ')[0],re.split(r'[/\\]',line.split(' | ')[2])[-1])
ck('after',sha(src.read_bytes()),sys.argv[1])
