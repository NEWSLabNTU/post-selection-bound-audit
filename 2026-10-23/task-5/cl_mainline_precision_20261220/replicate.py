"""From T5 use python -IB cl_mainline_precision_20261220/replicate.py. Prints to stdout. No network, no specimen access."""
from pathlib import Path
import hashlib,sys,subprocess
here=Path(__file__).resolve().parent
chunks=[]
for f in ['moments.py','coupling.py','positive.py','bridge.py']:
    o=subprocess.run([sys.executable,'-I','-B',str(here/f)],capture_output=True,check=False)
    if o.stderr:sys.stderr.buffer.write(o.stderr)
    o.check_returncode()
    chunks.extend(['== '+f+' ==',o.stdout.decode('ascii').strip().replace('\r\n','\n')])
print('\n'.join(chunks+['Verified all assertions.']))
