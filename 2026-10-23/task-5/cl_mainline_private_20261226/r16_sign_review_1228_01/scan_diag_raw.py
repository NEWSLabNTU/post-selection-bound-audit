from pathlib import Path
import sys
print(sys.version)
p=Path(__file__).with_name('scan_signing.py')
raw=p.read_bytes()
print('length',len(raw),'prefix',raw[:20])
for n,s in enumerate(raw.splitlines(True),1):
    if n>=52 or not s.isascii():
        print(n,len(s),s[:30],s[-32:])
        try:print('UTF8 roundtrip',s.decode('utf8').encode('utf8')==s)
        except UnicodeError as e: print(n,repr(e),s[e.start-8:e.start+8])
        if len(s)>512:
            for k in [511,512,1023,1024,2047,2048,4095,4096]:
                print(k,s[k-6:k+7])
print('UTF8 entire roundtrip',raw.decode('utf8').encode('utf8')==raw)
print("long lines lengths in input",max(map(len,raw.splitlines(True))))
