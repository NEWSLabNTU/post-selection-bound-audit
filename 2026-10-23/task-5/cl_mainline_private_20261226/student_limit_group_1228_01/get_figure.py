from zipfile import ZipFile
from pathlib import Path
import xml.etree.ElementTree as ET
import posixpath
from hashlib import sha256
q=Path(r"C:\Users\12254\Downloads\事後選擇上界的審計：論文與投稿討論.pptx")
assert sha256(q.read_bytes()).hexdigest()=="023039b42cc734bffb87a37ee8d37114c0e3e4cac6f7df5b19acd3fa3e2b133a"
with ZipFile(q) as z:
    for ix in (11,12,17):
        src=ET.fromstring(z.read(f"ppt/slides/_rels/slide{ix}.xml.rels"))
        for rel in src:
            if rel.get("Type").endswith("image"):
                file=posixpath.normpath("ppt/slides/"+rel.get("Target"))
                data=z.read(file)
                out=Path(__file__).parent/("fig"+str(ix)+Path(file).suffix)
                with out.open('xb') as f:f.write(data)
                print("slide",ix,file,"as supplied",out.name,len(data),sha256(data).hexdigest())