"""Run the accepted wfledger.packing.compare_ledgers on two indexed ledgers and report time and memory.  Label-free.
usage: python -B compare_packing.py FORMAL_INDEX FSHA CERT_INDEX CSHA DESTINATION"""
import json
import resource
import sys
import time

from wfledger.packing import compare_ledgers

t = time.time()
r = compare_ledgers(*sys.argv[1:6])
print('PACKING', json.dumps(r, sort_keys=True), 'seconds', round(time.time() - t), 'max_rss_mb', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, flush=True)
