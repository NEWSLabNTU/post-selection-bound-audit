"""Original v6 for this paper supplement only, plus its adjacent receipt."""
from pathlib import Path
import os,sys,hashlib,subprocess
D=Path(__file__).resolve().parent
T=D.parents[2]
draft=D/'ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.md'
expected='1beedaa50bf252fb867d9684e05f31dcbfd88ff22e025abfc08b31c6ba28fad1'
receipt=D/('CLAIMS_'+draft.stem+'.txt')
pins=[["cl_mainline_coord_resume_20261226/takeover/COORDINATOR_UPDATE_20261226_r3.md","56164e499ec9390d85a9f1df90bef5f8181fd9b03bab355f40ca04bc9f8e9a27","59d65a7f699629ac7267fa28fdba0b4227d313269208898292337b688e4e7cd1"],["cl_mainline_coord_resume_20261226/takeover/PAPER_RECEIPTS_20261226.md","f143aa195d23c233e5d7608f20936a41eb5da0c21b3ca5824ae673b0fa663ed2","102a06d79c1fb6522674c4c0fd9c439e42c540314df6fb16aee0c0ffcb458af8"],["cl1329_keyan11/b2_1226/pc_handover_1226_01/ACCEPTANCE_PLAN_WOMD_R5_20261226.md","aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436","796b490f7d4638a6137a7f87b4355bcadfa52befa778fc5d193ba46cfbfc2f97"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e","8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c"],["cl_mainline_coord_resume_20261226/takeover/BOARD_R5_REVIEW.txt","452b8304327ae842a084ce2a26ed28e7ae8dc84ccf65697ae2662dccae9ce146"],["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]]
def check(n,got,want):
    print(n,'observed',got,'expected',want,flush=True)
    if got!=want:raise SystemExit(1)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def identities():
    for path,want,*receipt_digest in pins:
        p=T/path
        check(str(p),sha(p),want)
        if receipt_digest:
            q=p.with_name('CLAIMS_'+p.stem+'.txt')
            check(str(q),sha(q),receipt_digest[0])
    check(str(draft),sha(draft),expected)
identities()
check('new receipt available',not receipt.exists(),True)
env=dict(os.environ,T5_ROOT=str(T),PYTHONDONTWRITEBYTECODE='1',PYTHONIOENCODING='utf-8')
x=subprocess.run([sys.executable,'-B','-X','utf8',str(T/pins[5][0]),str(draft),'--expect-sha',expected],cwd=T,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
print(x.stdout.decode('utf8','replace'),end='',flush=True)
check('new supplement gate rc',x.returncode,0)
lines=receipt.read_text(encoding='utf8').splitlines()
check('receipt source',lines[0],'commit_gate v6 on '+str(draft))
check('after fill',lines[1],'draft sha256 after fill: '+expected)
check('flags',lines[-2],'flags: 0')
check('tail',lines[-1],'RESULT: PASS')
identities()
print('VERIFIED',draft,sha(draft),receipt,sha(receipt))
