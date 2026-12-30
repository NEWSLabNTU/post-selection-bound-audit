from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "948": [
    "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r8.html",
    "9a542726aa6afbec6f24fc6834220053abec6d1d107eb5573f407dbf950ac466"
  ],
  "1006": [
    "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r9.html",
    "3928872306a1989146d9fa10b9e4c9706ca6e8439206d4b2ddcbd133638087da"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


refs={"734":"owner_28f.json","740":"DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md","772":"HANDOFF_T2_28F.md","775":"check_draw_contract_28f.txt","778":"HANDOFF_WF_WOMD_TABLE2_28F.md","787":"AB_OFFSET_28F_COORD_PATHS.md","802":"review_layer_axes28f.txt","806":"HANDOFF_MORE_28F.md","810":"review_handoffs28f.txt","830":"owner_28g.json","831":"DISPATCH_THREE_WOMD_ORIGINAL_28G.md","844":"REPORT_AB_MENU_KEYS_28G.md","852":"audit_28g_ab_and_columns.txt","877":"HANDOFF_WF_SCORED_SCHEMA_28G.md","881":"MATCH_WF_SEED_BEFORE_28G.md","903":"check_last_package28g.txt","904":"PLAN_G_WF_HEADER.md","906":"check_g_wf.txt","910":"verify_issue28g.txt","917":"RUN_WOMD_THREE_ORIGINAL_28G_r3.md","918":"CLAIMS_RUN_WOMD_THREE_ORIGINAL_28G_r3.txt","922":"DEFAULT_PERMISSION_W28G_01.md","938":"check_w28g01_transport.txt","939":"W28G_NET01_AND_LOCAL_RECOVERY.md","947":"verify_w28g_net.txt","948":"AUX_BOARD_20261228_r8.html","951":"receive_g_resume.py","959":"verify_resume28g.txt","972":"RECEIPT_WOMD_TABLES_AND_TRANSPORT_28G_r3.md","978":"net_both_vpn_after.txt","981":"owner_resume_28g.json","983":"pre_resume_28g.txt","986":"RESUME_WOMD_THREE_ORIGINAL_28G_r2.md","987":"CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt","991":"resume01_before.txt","995":"check_intake_28g_resume.txt","997":"check_result_28g_resume.txt","1001":"admin_g_resume.json","1003":"resume01_end.txt","1004":"resume01_call.json","1006":"AUX_BOARD_20261228_r9.html"}
def read(k):return json.loads(v[k].split('<script id="source" type="application/json">')[1].split('</script>')[0])
old,cur=read(948),read(1006)
new=['A31','A32','A33','A34']
rows=cur['rows']
check("tasks",len(rows),87)
check("IDs",len({r[0] for r in rows}),87)
check("legacy count",len(old['rows']),87)
check("legacy rows",[r for r in rows if r[0] not in new]==[r for r in old['rows'] if r[0] not in new],True)
check("legacy sources",all(cur['src'][k]==s for k,s in old['src'].items()),True)
check("new order",[r[0] for r in rows if r[0] in new],new)
check("old lanes unchanged",cur['lanes']==old['lanes'],True)
aa=[r for r in rows if not r[0].startswith('P')]
done=sum(r[4]=='已收' for r in aa)
totals=[len(aa),done,len(aa)-done,len(rows)-len(aa)]
check('counts',totals,[75,24,51,12])
check('header',list(map(int,re.findall(r'<b>(\d+)</b>',v[1006].split('<header>')[1].split('</header>')[0]))),totals)
for r in rows:
    if r[0] in new:
        check(r[0]+' admin status',r[4],{"A31":"已收","A32":"已收","A33":"已收","A34":"已收"}[r[0]])
        for src in r[-1].split():
            check(r[0]+' source '+src,cur['src'][src],refs[src])
check('new filter',v[1006].split('<script>')[-1]==v[948].split('<script>')[-1],True)
check('new single-click',v[1006].count('data-sel="A31 A32 A33 A34"'),1)
check('old single-click',v[1006].count('data-sel="A04 P12"'),1)
check('CSP',v[1006].split('<header>')[0]==v[948].split('<header>')[0],True)
check('revision', '台北 · r9' in v[1006], True)
check('non-empty IDs', all(j in cur['src'] for r in rows for j in r[8].split()), True)
check('post',sha(script.read_bytes()),sys.argv[1])
