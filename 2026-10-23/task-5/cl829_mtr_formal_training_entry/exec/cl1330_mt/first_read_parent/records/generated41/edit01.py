from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'rehearsal/generated41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("need(sha(data) == pin, 'digest')", "need(sha(data) == pin, 'file_digest')")
sub("""    def get(self, path, pin):
        try:""", """    def get(self, path, pin):
        need(digest(pin), 'file_pin')
        try:""")
sub("from store41 import need, sha, wire", "from store41 import digest, need, sha, wire")
sub("text, digests = self.posts(i, order)", "text, hashes = self.posts(i, order)")
sub("post_ids_sha256=digests, tensor", "post_ids_sha256=hashes, tensor")
p.write_text(t, 'utf-8', newline='\n')
