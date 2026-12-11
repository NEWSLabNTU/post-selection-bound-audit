"""Report interpreter details without importing the candidate or reading inputs."""

import json
import sys

print(json.dumps({'executable': sys.executable, 'version': sys.version,
                  'version_info': list(sys.version_info), 'zip_doc': zip.__doc__}, sort_keys=True))
