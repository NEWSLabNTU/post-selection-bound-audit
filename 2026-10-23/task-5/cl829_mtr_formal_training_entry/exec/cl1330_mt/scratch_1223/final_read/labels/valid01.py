"""The digest the qualification receipt must carry if every one of the 30 future frames of all 5,867 scenes is valid (adapter.py:172, cursor.py:116)."""
import hashlib

import numpy as np

one = np.ones(30, np.bool_).tobytes()
print('5867 scenes', hashlib.sha256(one * 5867).hexdigest())
print('5858 scenes', hashlib.sha256(one * 5858).hexdigest())
