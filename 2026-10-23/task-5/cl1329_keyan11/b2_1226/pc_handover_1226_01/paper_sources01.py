"""Local document identity audit only. No traversal of receipt references."""
from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
pins="""cl_mainline_coord_resume_20261226/takeover/COORDINATOR_UPDATE_20261226_r3.md 56164e499ec9390d85a9f1df90bef5f8181fd9b03bab355f40ca04bc9f8e9a27 59d65a7f699629ac7267fa28fdba0b4227d313269208898292337b688e4e7cd1
cl_mainline_coord_resume_20261226/takeover/TAKEOVER_RECEIPTS_20261226_r2.md 195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246 6e07d5dfcf603d6401219cc152f09b1867fea35a5ac7beb2c0c4e326fde10e89
cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.md 201ba50c668b1d1e68262f6de0db485742bb49b6b25df757e06a3b39be892fcb 49422c139f2d1e18473943717da7ce390dcd61845da59d7daf926313b4bb5eb4
cl_mainline_coord_resume_20261226/takeover/BOARD_R5_HANDOFF.txt b649d1ec1e5aae4da2247351da2fa94025d0723c03ae2e3914fecb22a2224dca
cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470 ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
cl1329_keyan11/b2_1226/look_i5_02_call01.txt 1efc978ff56f38cbfde540a729b81e9fadeda876702d0cf2cdd8bc8cbdbfc60e
cl_mainline_coord_resume_20261226/takeover/trace_cuts_01.txt e43e28aaae8b77803dbf31ee82ead46c4851382f74f399e25025b5a359be1140
cl958_reviewer_tools_v6/r3/commit_gate.py 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
cl958_reviewer_tools_v6/r3/review_rules.py 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"""
def same(label,x,y):
    print(label,'observed',x,'expected',y)
    if x!=y:raise SystemExit('STOP '+label)
def digest(p,pin):
    b=p.read_bytes()
    same(p.name,hashlib.sha256(b).hexdigest(),pin)
    return b
if __name__=='__main__':
    for line in pins.splitlines():
        f,h,*other=line.split()
        path=T/f
        digest(path,h)
        if other:
            claim=path.with_name('CLAIMS_'+path.stem+'.txt')
            raw=digest(claim,other[0]).decode('utf-8-sig').splitlines()
            same('after fill',raw[1],'draft sha256 after fill: '+h)
            same('last',raw[-1],'RESULT: PASS')
    print('File scope: 8 named local items, 5 adjacent receipts, 2 v6 tool pins. No referenced inputs opened.')
