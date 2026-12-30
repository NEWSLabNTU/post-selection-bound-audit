from pathlib import Path
from hashlib import sha256
p=Path(__file__).resolve().parent
root=p.parents[1]
def check(label,v,w):
    print(label,'observed',v,'expected',w,flush=True)
    if v!=w:raise ValueError(label)
def read(k,expected):
    data=(root/k).read_bytes()
    check(str(k),sha256(data).hexdigest(),expected)
    return data
inputs=[["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_2.md","c3e71f40486cfdadf084ea0f25dcfa88d14f2927473c91dbfffd32df26e34558","CLAIMS_MAINLINE_BOARD_6_20261228_r7_2.txt"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_BOARD6_R7_MERGED_20261228.md","bcd0a3880dca40c1d9a1bb4d84a36dbbfcc42cc3b2ee3a15216c757bddd8b623","CLAIMS_JUDGEMENT_BOARD6_R7_MERGED_20261228.txt"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752","CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9","CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt"],["cl_mainline_private_20261226\\ROUTE_AND_SPEED_20261226.md","9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c","CLAIMS_ROUTE_AND_SPEED_20261226.txt"],["cl_mainline_private_20261226\\mtr_sci_review_1227_01\\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md","25dd9892d50df094b02269286ab532373cebf9e728d99fd8a0f0e0e9acc21658","CLAIMS_MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.txt"],["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17","CLAIMS_READING_MTR_S_CG_20261227_2.txt"]]
def verify(i):
    path,digest,receipt=inputs[i]
    doc=root/path
    rb=doc.with_name(receipt).read_bytes()
    r=rb.decode('utf-8-sig').splitlines()
    check(receipt,r[-1],'RESULT: PASS')
    check('source SHA receipt '+str(i),r[1].split()[-1],digest)
    print('RECEIPT SHA',receipt,sha256(rb).hexdigest())
    return read(path,digest).decode('utf-8-sig')

for i in range(len(inputs)):verify(i)
for skill in ['research-core','research-analysis']:
    path=Path(r'C:\Users\12254\.codex\skills')/skill/'SKILL.md'
    print('skill',skill,sha256(path.read_bytes()).hexdigest())
print('PASS')