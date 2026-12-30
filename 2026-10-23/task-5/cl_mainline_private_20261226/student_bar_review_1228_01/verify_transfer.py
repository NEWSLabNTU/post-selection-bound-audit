from pathlib import Path
from hashlib import sha256
here=Path(__file__).resolve().parent
base=here.parents[1]/"cl_mainline_coord_resume_20261226"/"takeover"
def tagged(root,doc_id,ch,dh):
    receipt=root/("CLAIMS_"+doc_id+".txt")
    doc=root/(doc_id+".md")
    print("receipt",receipt.name,"observed exists",receipt.is_file(),"expected True")
    assert receipt.is_file()
    raw=receipt.read_bytes()
    if ch:
        print("receipt observed",sha256(raw).hexdigest(),"expected",ch)
        assert sha256(raw).hexdigest()==ch
    lines=raw.decode("utf-8-sig").splitlines()
    print("final",lines[-1],"expected RESULT: PASS")
    assert lines[-1]=="RESULT: PASS"
    print("digest in receipt observed",any(dh in s.lower() for s in lines),"expected True")
    assert any(dh in s.lower() for s in lines)
    digest=sha256(doc.read_bytes()).hexdigest()
    print(doc.name,"observed",digest,"expected",dh)
    assert digest==dh
    return doc
first=tagged(base,"DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C","b363e19dac743b8636aa6e1ed9826af70551a0a60ea040253d9d56ca1a0e8a51","12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d")
sec=tagged(here,"STUDENT_BAR_REVIEW_20261228_r2",None,"b2b4b0ec85105bb6555849950f7dd6afef3ae5f4e24ef4b01cfd0745382b336a")
old=(here/"STUDENT_BAR_REVIEW_20261228.md").read_text(encoding="utf8").splitlines()
new=sec.read_text(encoding="utf8").splitlines()
diffs=[i for i,(a,b) in enumerate(zip(old,new),1) if a!=b]
print("annotation revision observed",diffs,"and same length",len(old)==len(new),"expected [8] and True")
print(old[7],"->",new[7])
assert diffs==[8] and len(old)==len(new) and new[7]==old[7]+"〔[C02][C44][N02]〕"
print("coordinator dispatch, administrative source body only")
for l in first.read_text(encoding='utf-8-sig').splitlines():
    if l.startswith(("SUPERSEDED-OK","```")): break
    print(l)
print("RESULT: PASS")