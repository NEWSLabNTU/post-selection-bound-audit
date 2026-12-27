from hashlib import sha256
from pathlib import Path
import sys
print('python',sys.version)
for n in ('research-core','research-analysis'):
    print(n,sha256((Path('C:/Users/12254/.codex/skills')/n/'SKILL.md').read_bytes()).hexdigest())
files=[
 [
  "cl_mainline_threeway_20261226/JUDGEMENT_CODEX_SPEED_AND_CALIBRATION_20261227.md",
  "9ed6f2a512c0fd9688aa708bca91746009046ba12fcc7fd42359052b37bedfeb"
 ],
 [
  "cl_mainline_private_20261226/fixed_decisions_20261227/SPEED_AND_CALIBRATION_REVIEW_20261227.md",
  "556a8e61d11cfe8d42e18d443f229c082593e9ebec75a37bab10e1c1dea65b4e"
 ],
 [
  "cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md",
  "3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"
 ],
 [
  "cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
 ],
 [
  "cl_mainline_private_20261226/ROUTE_AND_SPEED_20261226.md",
  "9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md",
  "338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md",
  "e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e"
 ],
 [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 [
  "cl1329_keyan11/b2_1226/look_item4b_02_done.txt",
  "ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b"
 ],
 [
  "cl_mainline_consult_deepen_20261225/LEDGER_SNAPSHOT_20261225.txt",
  "d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"
 ],
 [
  "cl_mainline_owner_20261224/OWNER_REPLY_WORDING_H11_20261224.txt",
  "efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4"
 ],
 [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py",
  "a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"
 ],
 [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py",
  "1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"
 ],
 [
  "cl_mainline_private_20261226/fixed_decisions_20261227/layer_choice.py",
  "f9303e1bcef56a685695406a5761957f3b457b3098d60f220b34d894d78d68ff"
 ],
 [
  "cl_mainline_private_20261226/fixed_decisions_20261227/records/layer_choice.txt",
  "f1653698b00553fe900aa62ce64d7b800d20dff1862ebe3e3cc405435cb3ef3b"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 [
  "cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt",
  "c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc"
 ],
 [
  "cl_mainline_private_20261226/student_review_20261227/records/speed.txt",
  "4766332f480b7e14963e529647be7f77103273a07f0b81b964b829ba457936f3"
 ]
]
for i,(src,exp) in enumerate(files,1):
    f=Path(src)
    if i<=7:
        receipts=[]
        for c in sorted(f.parent.glob('CLAIMS_'+f.stem+'*.txt')):
            suffix=c.stem[len('CLAIMS_'+f.stem):]
            if suffix and not suffix.lstrip('_').isdigit(): continue
            ls=c.read_text(encoding='utf-8-sig').strip().splitlines()
            if ls[1].split()[-1]==exp: receipts.append([c.name,ls[1],ls[-1]])
        print('Receipt for',i,'observed',receipts,'expected matching digest and RESULT: PASS')
        if not receipts or receipts[-1][-1]!='RESULT: PASS':raise SystemExit(1)
    actual=sha256(f.read_bytes()).hexdigest()
    print(i,src,'observed',actual,'expected',exp)
    if actual!=exp:raise SystemExit(2)
print('RESULT: PASS')