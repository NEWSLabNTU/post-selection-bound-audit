from pathlib import Path
W=Path(__file__).resolve().parent
p=W/'site/posix_on_pc.py';s=p.read_text(encoding='utf-8')
a="os.scandir=lambda d='.':[Entry(d,n) for n in os.listdir(d)]\n"
assert s.count(a)==1
p.write_bytes(s.replace(a,"""class Scan(list):
    \"\"\"os.scandir gives an iterator that can also be used with 'with'.\"\"\"
    def __enter__(self):return self
    def __exit__(self,*a):pass
    def close(self):pass
os.scandir=lambda d='.':Scan(Entry(d,n) for n in os.listdir(d))
""").encode());print('ok')
