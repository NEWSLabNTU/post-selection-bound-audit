"""Read only PC runtime identity and prerequisites. No adapter or test import."""
import sys
import importlib.util
from pathlib import Path
from hashlib import sha256
print("interpreter-version observed=",sys.version_info[:3],"expected=(3, 12, 14)")
print("runtime observed=",sha256(Path(sys.executable).read_bytes()).hexdigest(),"expected=inventory only")
print("signature observed=",zip.__doc__.splitlines()[0],"expected=keyword strict")
for key in ('numpy','psutil'):
    print(key, 'observed=',importlib.util.find_spec(key) is not None,'expected=True')
