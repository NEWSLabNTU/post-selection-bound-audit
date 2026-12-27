import json, os, signal, sys, time
import numpy
if sys.argv[1] == 'sleep': time.sleep(30)
if sys.argv[1] == 'die': os._exit(247)
print(json.dumps(dict(env=sorted(set(os.environ) - {'HOME', 'PATH'}), numpy=numpy.__version__, exe=sys.executable)))
sys.exit(3)
