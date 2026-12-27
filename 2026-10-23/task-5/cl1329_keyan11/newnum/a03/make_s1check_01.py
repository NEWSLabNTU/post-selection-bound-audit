"""Research 11. Writes the read-only 118 script that compares a PC build's numeric tree with treeS1.
Usage: python -I -B make_s1check_01.py <S1_CHECK.sha256> <output .sh (new)>"""
import sys
from pathlib import Path

listing = Path(sys.argv[1]).read_text('utf-8')
assert listing.endswith('\n') and "'" not in listing and 'EOF' not in listing
K = '/home/thsxw/k11_k6sim'
text = """# Research 11, 118, own folder: compare the PC build of the new-number numeric tree with treeS1,
# the tree that produced the synthetic evidence. Reads only; writes three small list files in my folder.
set -u
cd %(K)s/treeS1
date '+%%Y-%%m-%%d %%H:%%M:%%S %%z'
cat > %(K)s/s1check_want.sha256 <<'EOF'
%(listing)sEOF
sha256sum %(K)s/s1check_want.sha256
sha256sum -c --quiet %(K)s/s1check_want.sha256; echo "sha256sum_rc $?"
wc -l < %(K)s/s1check_want.sha256
find . -type f ! -name '*.pyc' | cut -c3- | sort > %(K)s/s1check_have.txt
cut -c67- %(K)s/s1check_want.sha256 | sort > %(K)s/s1check_names.txt
echo "files in treeS1: $(wc -l < %(K)s/s1check_have.txt)"
echo '== in treeS1 but not in the list'; comm -23 %(K)s/s1check_have.txt %(K)s/s1check_names.txt
echo '== in the list but not in treeS1'; comm -13 %(K)s/s1check_have.txt %(K)s/s1check_names.txt
date '+%%Y-%%m-%%d %%H:%%M:%%S %%z'
""" % dict(K=K, listing=listing)
with open(sys.argv[2], 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(len(text), 'bytes,', listing.count('\n'), 'list lines')
