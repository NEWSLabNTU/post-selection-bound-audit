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
for n in ('research-core','research-analysis'):
    print(n,sha256((Path('C:/Users/12254/.codex/skills')/n/'SKILL.md').read_bytes()).hexdigest())
raise SystemExit(examine([
 [
  "cl_mainline_threeway_20261226/JUDGEMENT_CODEX_SPEED_AND_FIVE_FITS_20261227.md",
  "b862bab98b816e1bc25f5cf700beb3e9c5a39fb765cc1e0bb343d80b75167c63"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md",
  "338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce"
 ],
 [
  "cl_mainline_private_20261226/five_fits_20261226/SPEED_AND_FIVE_FITS_REVIEW_20261227_r2.md",
  "cb9b0fbe1272e1a101eb3f599fca035acd53f429b769d97344810195d880a895"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r4_FIVE_FITS.md",
  "2005758c73b99617a1743b324dd646d6d7a43ae9e4f41eb00120c781c850470e"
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
  "cl_mainline_consult_deepen_20261225/LEDGER_SNAPSHOT_20261225.txt",
  "d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"
 ],
 [
  "cl_mainline_owner_20261224/OWNER_REPLY_WORDING_H11_20261224.txt",
  "efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4"
 ],
 [
  "cl_mainline_private_20261226/five_fits_20261226/records/marginals.txt",
  "b19f88d6d6d959ded9f73c09bc899175054a71aa39c8edbcb66958fbbf7f6733"
 ],
 [
  "cl_mainline_private_20261226/five_fits_20261226/records/exposure.txt",
  "763a121bfd27af713bcb40140a110788e978b4315e221b23a453a4c9d1d1bbf3"
 ],
 [
  "cl_mainline_private_20261226/five_fits_20261226/records/choices.txt",
  "2226598f097cbc8706c21f6f5cbc305defd05eea638e75883b84369fc74fb7aa"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/QUEUE_FALLBACK_SUPP02_20261226.md",
  "97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72"
 ]
],7))