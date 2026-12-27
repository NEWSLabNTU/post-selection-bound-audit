from pathlib import Path
import difflib,hashlib,re
D=Path(__file__).resolve().parents[1]
T=D.parents[1]
q=T/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/analysis_spec/REVIEWED_WOMD_ANALYSIS_SPEC_r2.md'
p=D/'WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1041_R2.md'
r=(D/'DRAFT_CONTRACT_R3_20261212_r3b.md').read_bytes()
a=q.read_bytes();b=p.read_bytes()
assert hashlib.sha256(a).hexdigest()=='59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10'
assert hashlib.sha256(r).hexdigest()=='6dd20ff86357e5b6e1108c2109a8e3b81e0fc961615cc301088a3e553637ba0f'
a=a.splitlines(keepends=True)
allow={1,56,59,67,68,69,70,71,72,90,92,93,96}
def unchanged(raw):
    new=raw.splitlines(keepends=True)
    for op,i,j,k,l in difflib.SequenceMatcher(None,a,new,autojunk=False).get_opcodes():
        if op=='equal':continue
        if op=='insert':
            if i not in (4,5,8,9,78,79,80,81,len(a)-1):return False
        elif op not in ('replace',) or not set(range(i+1,j+1))<=allow:
            return False
    return True
def k31(raw):
    tokens=re.findall(rb'<pre>(.*?)</pre>',raw,re.S)
    source=re.findall(rb'<pre>(.*?)</pre>',r,re.S)
    if tokens!=source or len(tokens)!=1:return False
    start=raw.index(tokens[0])
    return raw.index(b'| Next-D H')<start<raw.index(b'Further ideas retained')
assert unchanged(b)
mut=b.replace(a[29],a[29].replace(b'Decision',b'Xecision',1),1)
assert mut!=b and not unchanged(mut)
print('A-1 preserved every unlisted r2 line byte for byte in order; unlisted mutation refused')
assert b.count(b'Kind: version-page\n')==1
assert k31(b) and not k31(b.replace(b'best of 31L',b'best of 31L!',1))
print('A-2 both K31 sentences byte-identical to draft block, in situ; one-character mutation refused')
header=b.splitlines()[0].lower()
assert b'candidate' in header and all(x not in header for x in (b'freeze',b'frozen'))
assert 'CANDIDATE' in p.name and 'FROZEN' not in p.name
print('A-3 candidate naming checked')
x=''.join(difflib.unified_diff([s.decode('utf8') for s in a],b.decode('utf8').splitlines(keepends=True),fromfile=q.name,tofile=p.name))
assert x.encode()==(D/'DIFF_WOMD_CONTRACT_R2_TO_R3_CANDIDATE_CL1041_R2.diff').read_bytes()
extra='\u566a\u58f0\u5165\u53e3\u5199\u51fa\u6270\u52a8\u8d26\u672c\u4e0a\u7684\u573a\u666f\u952e\u3001\u52a8\u4f5c\u952e\u548c\u9010\u52a8\u4f5c ADE \u6807\u91cf'
spec=(D/'R1_READER_SPEC_CANDIDATE_CL1041_R2.md').read_text(encoding='utf8')
assert extra in spec and extra not in b.decode() and b'\nC222 | ' not in b
assert not re.search(rb'\| T[1-4] \|.*\xe2\x80\x99',b)
print('CL1041 four assembly conventions checked; R1 addition is in the companion only')
print('CL1041_CHECK PASS')
