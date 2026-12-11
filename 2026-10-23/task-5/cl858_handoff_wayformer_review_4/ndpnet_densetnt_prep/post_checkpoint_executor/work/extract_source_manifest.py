import tarfile,json
from pathlib import Path
w=Path(__file__).parent
with tarfile.open(w/'native_history_stream_v1.tar','r:') as tar:
    for name in ('windows.jsonl','summary.json'):
        raw=tar.extractfile('native_v1/'+name).read();p=w/'source_delivery'/name;p.parent.mkdir(exist_ok=True)
        with p.open('xb') as f:f.write(raw)
        print(name,len(raw))
print((w/'source_delivery/summary.json').read_text())
