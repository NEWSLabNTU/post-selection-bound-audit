"""Discover already installed local test packages. This does not load either package."""
from importlib.util import find_spec
from importlib import metadata
import sys
print('PC, informational',sys.version)
for name in ('numpy','h5py'):
    try:
        available=bool(find_spec(name))
        print('local package',name,metadata.version(name) if available else 'not present')
    except metadata.PackageNotFoundError:
        print('local package',name,'version metadata unavailable')
