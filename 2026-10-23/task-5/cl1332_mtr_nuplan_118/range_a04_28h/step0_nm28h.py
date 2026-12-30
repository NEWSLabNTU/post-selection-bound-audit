"""28H NM, fixed PC administrative inputs only. No dependency traversal."""
from pathlib import Path
import hashlib, sys
W=Path(__file__).resolve().parent
T=W.parents[1]
B={
 "Order": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_RANGE_AND_SOURCES_28H.md",
  "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
 ],
 "Receipt": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
  "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
 ],
 "C716": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
  "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
 ],
 "C716R": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt",
  "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
 ],
 "C780": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md",
  "4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e"
 ],
 "C780R": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt",
  "d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"
 ],
 "C1714": [
  "cl1329_keyan11/range_a04_28d/HANDOFF_A04_28D.md",
  "66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"
 ],
 "C1714R": [
  "cl1329_keyan11/range_a04_28d/CLAIMS_HANDOFF_A04_28D.txt",
  "42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"
 ],
 "C1758": [
  "cl1329_keyan11/range_a04_28d_distance/HANDOFF_A04_DISTANCE_28D_01.md",
  "ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c"
 ],
 "C1758R": [
  "cl1329_keyan11/range_a04_28d_distance/CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt",
  "3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e"
 ],
 "C1804": [
  "cl1329_keyan11/range_a04_28e/HANDOFF_COUNTS_28E.md",
  "2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae"
 ],
 "C1804R": [
  "cl1329_keyan11/range_a04_28e/CLAIMS_HANDOFF_COUNTS_28E.txt",
  "ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114"
 ],
 "C1712": [
  "cl1332_mtr_nuplan_118/range_a04_28d/HANDOFF_NM_A04_28D.md",
  "ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577"
 ],
 "C1712R": [
  "cl1332_mtr_nuplan_118/range_a04_28d/CLAIMS_HANDOFF_NM_A04_28D.txt",
  "a3b9052fd12fb93e278e7d049b87108ac01b8ddba951bd6b8b8164b7a0a1e078"
 ],
 "C1090": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_resume_28h.json",
  "29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "Core": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "Analysis": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ]
}
def sha(raw): return hashlib.sha256(raw).hexdigest()
with (W/'records/step0_nm28h.txt').open('x', encoding='utf-8') as out:
    def same(k,got,want):
        print(k,'observed',got,'expected',want,file=out,flush=True)
        if got!=want: raise SystemExit('STOP '+k)
    def read(k):
        p,h=B[k]
        same(k+' exists',(T / p).is_file(),True)
        data=(T / p).read_bytes()
        same(k+' '+p,sha(data),h)
        return data.decode('utf-8-sig').splitlines()
    def pair(doc,receipt):
        rows=read(receipt)
        same(receipt+' end',rows[-1],'RESULT: PASS')
        same(receipt+' filled',[r for r in rows if r.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+B[doc][1]])
        return read(doc)
    d=pair('Order','Receipt')
    same('self before',sha(Path(__file__).read_bytes()),sys.argv[1])
    same('PC scope 28H L11','MTR nuPlan 开发核构建原序、录制和车日、两组掩码与资格' in d[10], True)
    same('no new noise evidence search L16','不准对该支新开件' in d[15],True)
    same('fixture only L18','只验新增路由、保序和单错拒绝' in d[17],True)
    for n in ('C716','C780','C1714','C1758','C1804','C1712'):
        pair(n,n+'R')
    for n in ('C1090','C1800','Core','Analysis'):
        read(n)
    print('16 named administrative sources, including 7 document-receipt pairs. Two skills. No further addresses followed. NM only.',file=out)
    same('self after',sha(Path(__file__).read_bytes()),sys.argv[1])
print('NM 28H PC step 0 bindings verified')
