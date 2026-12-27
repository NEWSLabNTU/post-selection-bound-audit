from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

pins={"C301":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt","8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"],"C350":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md","fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67"],"C617":["cl_mainline_coord_resume_20261226\\takeover\\POSTJOINT_REVIEW_20261227.md","d7c33cd5f6a7491536091bba7ddad08af61aebcd72d150ae5121b677d8a37745"],"C74":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md","bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"],"C906":["cl_mainline_owner_mtr_womd_20261226\\OWNER_RULING_MTR_WOMD_20261226_1421.md","c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"],"C910":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MAIN_HELD_20261227.json","83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb"],"C92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"]}
for k,(name,expected) in pins.items():
    b=(root/name).read_bytes()
    ck(k+" "+name,sha(b),expected)
    if k=='C92':
        doc=json.loads(b)
        say(k,'keys',sorted(doc))
        for key in ('root','run','code'):
            if key in doc:
                q=doc[key]
                say(k,key,sorted(q) if type(q) is dict else q if type(q) is str else type(q).__name__)
        continue
    for i,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if l.startswith('~~~') or l.startswith(chr(96)*3):break
        if k in ('C350','C617','C910','C301') or re.search('主表|保留|HELD|验收码|合并|受限|获准|交付|交还|原表',l):
            say(k,i,l)
for folder in ('first_read_two_kept','first_read_two_kept/code','first_read_pre06','run1_1226_pc','postjoint_pc_1227'):
    d=mt/folder
    say('PC only',folder,'direct software and administrative titles',
        sorted(p.name for p in d.iterdir() if p.name.endswith(('.py','.ps1','.md')) and
               not p.name.startswith('CLAIMS_') and p.is_file()))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
