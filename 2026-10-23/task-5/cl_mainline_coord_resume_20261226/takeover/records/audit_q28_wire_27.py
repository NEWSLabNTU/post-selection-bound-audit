# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2750":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.md","1f1f215757416fd93fe4fd218ad98f032422c539a7b30c359fd311af0ba702b3"],"2751":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.txt","41db74348612c11857a41fa1321281c76a0a0213e231360b01ddc71b8d5cf2eb"],"2773":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WF142_PARENT_JOIN_PC_20261228.md","19676a421e7bc3483a40d5be5501b23331bc669e9bdc7ddcc52beeee790b44f6"],"2774":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WF142_PARENT_JOIN_PC_20261228.txt","f326f2c03ae306ec6166176e4712b728f5eeaf961d7b3b4e1efb8c87bfa6d021"],"2785":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.md","5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde"],"2786":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.txt","14b71ff6034eaa4a335418e352e0c51c7f9e48fa5a177d147f7dd16291beba1f"],"2797":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_R5_BALANCE_ELEVEN_PC_r2_20261228.md","e191fa3415f7b67c1842886eed551623ff5762696c7c3ddcf7ecfac1c41bdd7d"],"2798":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_R5_BALANCE_ELEVEN_PC_r2_20261228.txt","e051d5dc78d6316e8c2a2d7af952ec0c71315c382fbf5e50c57e65f363add1d5"],"2800":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_118_I01.txt","09a68b4b007037ffaf5fc6becbcac197e24e14913809d22ac677c799c46f16be"],"2802":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\records\\receive_I01.txt","4d042b5218c2fadb2a3aedab449e26a3ac4aabfc7b3255c8b2b9f28af90d06ee"],"2822":["cl_mainline_coord_resume_20261226\\takeover\\CLOSE_NDP_ORIGIN_TRACE_PC_20261228.md","f942483fd79c162f9c821cf809b31781c61583a053e1a15b16c508dd00a5cd07"],"2823":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CLOSE_NDP_ORIGIN_TRACE_PC_20261228.txt","3aa9e9d15dc21ce30177ac58ddb4f2bbfba6e341dbe8e0d16be21df3d4ab3fcd"],"2852":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_PLAN_TEXT_MTR_CUSTODY_PC_20261228.md","d38f8c82ba4c552060a4444723d1b3c68cba7cea0b2fca19b30ea346e3f40413"],"2853":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_PLAN_TEXT_MTR_CUSTODY_PC_20261228.txt","11d70987ef6944cd4bf226eb75ae42601be6bca9e4c39f16d208bce402b53243"],"2854":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_118_P01.txt","409561cd487063ce21c7d43425e38c814aceb7cc23f24de9dd7dc5047f34d316"],"2855":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\records\\receive_early_P01.txt","c8d9786111bad35570ab980f74297eda245243535200cc43000a17fd4515fe9c"],"2856":["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\CHECKLIST_FOLD_TOTALS_PC_20261226.md","69d6919d02eae9a3e71691c13e056e535c6c1c0ae39f9c70ed34d911f4de753e"],"2857":["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\CLAIMS_CHECKLIST_FOLD_TOTALS_PC_20261226.txt","091c6311366460339f010ad0a91399f81d8abd507951db29618b4185cef97f0c"],"2858":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01.md","4b6d74ece635e413736f437f75a5518a1b8f3e3083987ddd07536545770eb730"],"2859":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_I01.txt","e70dbf2ddc7de17f252f44c7318c84283964caeb78f3e7d42eb6411990612158"],"2860":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_118_DEV08_REPORT_ONLY_20261228.md","f5cbe3d21c67168628db3c63ccb15bf899a34b6e02315782cd7821422f664f7f"],"2861":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_118_DEV08_REPORT_ONLY_20261228.txt","efa22ae26f70f8ffdbbac6f02d3ea8d26f11b39b8b996b10c886e4c20fb4c799"],"2862":["cl_mainline_coord_resume_20261226\\takeover\\records\\queue28_coord.json","a9c20e72ba4d0bfdc60bc0db4851bd78ab222434aefaef2a66c85fa6afba2e7c"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

for k in [2750,2773,2785,2797,2822,2852,2856,2860]:rc(k)
records=json.loads(buf[2862])
taken={(x['thread'],x['turn']) for x in [*records['latest'].values(),*records['inventory'].values(),records['receipt243']]}
check('dispatch count including desk inquiries and clarifications',len(records['orders']),16)
for tag,order in records['orders'].items():
    sent=json.loads(order['sent'][0]['text'])
    check(tag, (order['thread']==sent['threadId'],(order['thread'],sent['turnId']) in taken,'**D 检索范围。**' in order['prompt']),(True,True,True))
    if tag.startswith('queueorder'):
        k=int(tag[10:14])
        check('both sent',all(pins[str(i)][1] in order['prompt'] for i in [k,k+1]),True)
def get(k,event):
    e,=[json.loads(s.split(' ',1)[1]) for s in lines(k) if s.startswith(event+' ')]
    return e
i=get(2800,'COMPLETE')
check('I01 original and receipt',lines(2802)[108],'complete.json observed '+i['sha']+' expected '+i['sha'])
check('first report keeps text',i['sha'] in lines(2858)[27],True)
check('text refusal',lines(2859)[-1],'RESULT: REFUSE')
p=get(2854,'PACKING')
t=get(2854,'COMPLETE')
check('common',(t['parent'],t['checkpoint_sha256'],t['receipt']),(i['sha'],i['checkpoint_sha256'],p['receipt']))
check('two packing indices',[p[n+'_sha256'] for n in ('certificate','formal')],[i['indices'][n] for n in ('certificate','formal')])
check('exit',(get(2854,'END_08')['rc'],lines(2854)[-2],t['rc']),(0,'SSH_EXIT 0',0))
check('received',lines(2855)[-1],'RECEIVED P01 rc=0 log='+pins['2854'][1])
check('recorded disposition',(t['status'],p['status']),('hold','hold'))
print('admin observed',p['actions'],p['top1_flips'],p['max_xy_mm'],lines(2854)[-1])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
