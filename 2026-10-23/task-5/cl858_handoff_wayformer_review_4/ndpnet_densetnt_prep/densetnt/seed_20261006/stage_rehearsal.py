"""Receive the reviewed controls once, and run only the one-center serial rehearsal."""
import hashlib
import io
import os
from pathlib import Path
import subprocess
import sys
import tarfile

dest=Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007")
body=sys.stdin.buffer.read()
assert hashlib.sha256(body).hexdigest()==sys.argv[1]
dest.mkdir(mode=0o700)
with tarfile.open(fileobj=io.BytesIO(body),mode="r:gz") as archive:
    assert sorted(archive.getnames())==["seed_control.py","seed_preflight.py","seed_worker.py"]
    for entry in archive:
        data=archive.extractfile(entry).read()
        with (dest/entry.name).open("xb") as out:
            out.write(data)
        print("STAGED",entry.name,hashlib.sha256(data).hexdigest(),flush=True)
subprocess.run([sys.executable,"-I","-B",str(dest/"seed_control.py"),"rehearse"],cwd=dest,check=True)
