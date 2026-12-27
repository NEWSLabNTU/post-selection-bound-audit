from pathlib import Path
import difflib,hashlib,re
d=Path(__file__).resolve().parent.parent
bad=d/'DRAFT_CONTRACT_R3_20261212_r3.md'
base=d/'DRAFT_CONTRACT_R3_20261212_r2c.md'
out=d/'DRAFT_CONTRACT_R3_20261212_r3a.md'
diff=d/'DIFF_CL1035_CONTRACT_R3_DRAFT_2_TO_3_r3a.diff'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(bad)=='ea68699b7f2dafd3493062e07c7d9c0129775d97e6c5435cea0b0d6f029d7e1c'
assert sha(base)=='e086cfe39159dd3c4ae431086a751de8e622331237f2dab5ba14c618eacce1e2'
s=bad.read_text(encoding='utf8').splitlines(keepends=True)
assert s[139]=='\x60\x60\x60text\n' and s[142]=='\x60\x60\x60\n'
expected=''.join(s[140:142])
s[139:143]=['<pre>'+s[140],s[141].rstrip('\n')+'</pre><!-- [C212] -->\n']
assert re.search(r'<pre>(.*?)</pre>',''.join(s),re.S).group(1)==expected.rstrip('\n')
for n,old,new in [(229,'Score only the sealed','[C219] Score only the sealed'),(229,'Cross-seed quantities use saved','[C66] Cross-seed quantities use saved'),(230,'All three reads write only','[C66] All three reads write only')]:
    i=n-3
    assert s[i].count(old)==1,(n,s[i])
    s[i]=s[i].replace(old,new)
src=base.read_text(encoding='utf8')
dst=''.join(s)
assert not out.exists() and not diff.exists()
out.write_bytes(dst.encode('utf8'))
diff.write_bytes(''.join(difflib.unified_diff(src.splitlines(keepends=True),s,fromfile=base.name,tofile=out.name)).encode('utf8'))
print('Annotation-only changes: previous lines 140–143, 229 and 230. K2 literal content is unchanged.')
for f in (out,diff): print(f,sha(f),sep='\n')
