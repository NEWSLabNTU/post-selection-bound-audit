import json, sys
from pathlib import Path
import numpy as np
p = Path(sys.argv[1]); p.mkdir()
(p / 'excluded.json').write_text(json.dumps(sorted(int(x) for x in np.random.default_rng(3).choice(5867, 9, replace=False))))
