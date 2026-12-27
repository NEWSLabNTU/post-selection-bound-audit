from hashlib import sha256
from pathlib import Path
import sys
def examine(files,length):
    print('Python',sys.version)
    for i,(name,pin) in enumerate(files,1):
        p=Path(name)
        ok=[]
        if i<=length:
            for c in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
                suffix=c.stem[len('CLAIMS_'+p.stem):]
                if suffix and not suffix.lstrip('_').isdigit():continue
                ls=c.read_text(encoding='utf-8-sig').strip().splitlines()
                tag=ls[1].split()[-1]
                print('RECEIPT',i,c.name,tag,ls[-1])
                if ls[-1]=='RESULT: PASS' and (not pin or tag==pin):ok.append(tag)
            if not ok:print('STOP no corresponding receipt',name);return 1
        act=sha256(p.read_bytes()).hexdigest()
        print('source',i,name,'observed',act,'expected',pin or ok)
        if (pin and act!=pin) or (i<=length and act not in ok):return 2
    print('RESULT: PASS')
    return 0
if __name__=='__main__':
    for n in ('research-core','research-analysis'):
        print(n,sha256((Path('C:/Users/12254/.codex/skills')/n/'SKILL.md').read_bytes()).hexdigest())
    raise SystemExit(examine([
 [
  "cl_mainline_threeway_20261226/JUDGEMENT_CODEX_STUDENT_AND_FALLBACK_20261226.md",
  "d451ae436a5e5b1d37776066b1e704384f475f426de651463385e37571cfb987"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r4_FIVE_FITS.md",
  "2005758c73b99617a1743b324dd646d6d7a43ae9e4f41eb00120c781c850470e"
 ],
 [
  "cl_mainline_private_20261226/student_value_20261226/STUDENT_AND_FALLBACK_20261226_r3.md",
  "0cb70d410ca6efa3e23aa99377c3ae6ebd25fe955437ddeb04d4ccca3299fc7c"
 ],
 [
  "cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP02_READING_FIX.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_FALLBACK_SAME_WINDOWS_20261226.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226_r2.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/HANDOFF_DONOR_AND_MTR07_START_20261226.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.md",
  ""
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md",
  "a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"
 ],
 [
  "cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md",
  "3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"
 ],
 [
  "cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt",
  "c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py",
  "9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py",
  "cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/STEP1_WOMD_R5_20261226.md",
  "ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"
 ],
 [
  "cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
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
  "cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md",
  "7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a"
 ],
 [
  "cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md",
  "e0565715d8ac5b6b234dfd9d92b73f0adccf5cfee2524b5f8ced3486ce1ef073"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl253_core.py",
  "b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl245_core.py",
  "d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/native.py",
  "93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/features.py",
  "3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a"
 ],
 [
  "cl_mainline_private_20261226/student_value_20261226/speed.py",
  "acc18be8f32718353150521e075af574c7a545b4efac0f5e5a1c9e2c9a7dab45"
 ],
 [
  "cl_mainline_private_20261226/student_value_20261226/records/speed.txt",
  "3a079df57fb1122112ecebb7c74f0f4df4491a8fb9046e9dcbafe28e74f2de5e"
 ],
 [
  "cl_mainline_private_20261226/student_value_20261226/records/examples.txt",
  "e86edfaeefcfd20cb50f35e1c9fc7f665e0d84b1e2a3d95acaa2605f95d7da2a"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.md",
  "d6b68d69092fa996b254358cff3eb0d5f82fc554fb43e469fb4761f4a883f0b5"
 ]
],8))