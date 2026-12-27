"""The digest of code/ as release41 lists it. Usage: manifest_digest.py <folder with code/>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / 'code'))
import release41
from store41 import sha, wire
m = release41.manifest(Path(sys.argv[1]) / 'code')
print('files', len(m), 'digest', sha(wire(m)))
