p='code/v1/ho_label.py'; s=open(p,encoding='utf-8').read()
o="    U.need(U.sha_file(a.release) == a.release_sha, 'release digest')\n"
assert s.count(o)==1
s=s.replace(o,o+"    with open(a.release + '.start_line', 'rb') as f:\n        U.need(U.sha_bytes(f.read().rstrip(b'\\n')) == a.shared_line, 'start line digest')\n")
open(p,'w',encoding='utf-8',newline='\n').write(s)
