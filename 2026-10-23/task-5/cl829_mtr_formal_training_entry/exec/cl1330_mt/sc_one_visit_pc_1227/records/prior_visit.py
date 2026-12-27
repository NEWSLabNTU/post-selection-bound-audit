from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
p,h=["cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt","8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"]
b=(root/p).read_bytes()
ck('administrative 12741 via C1509 L21-22',sha(b),h)
for i,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
    say('12741',i,l[:900])
p,h=["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"]
b=(root/p).read_bytes()
ck('release',sha(b),h)
d=json.loads(b)
say('order control type and length',type(d['order_control']),len(d['order_control']))
say('conditions names',str(d['conditions'])[:380])
say('input category names only',list(d['inputs'])[:20] if isinstance(d['inputs'],dict) else 'list')
say('ledger admin keys only',list(d['ledgers']['20261006']['F']))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
