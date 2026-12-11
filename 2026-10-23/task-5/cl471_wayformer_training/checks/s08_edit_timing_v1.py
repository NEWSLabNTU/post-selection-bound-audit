"""CL471 rule-12 follow-up: was the start report's Edit (seen by the scan at 13:03:41 UTC) made before that report's SHA list was cut?
Compares: the report's and the list's modification times, the report's SHA now against the list's entry, and the list's own SHA as delivered.
Reads only."""
import datetime
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rep, lst = H / 'REPORT_CL471_START_20261122.md', H / 'SHA256SUMS_CL471_START_20261122.txt'
DELIVERED = '61e432cdd9a54054b1b06f227a9f61f932f47fb2d3bfceb57a30b138c61aa861'


def mtime(p):
    return datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(timespec='seconds')


entry = re.search(r'^([0-9a-f]{64}) \*?%s$' % re.escape(rep.name), lst.read_text(encoding='utf-8'), re.M).group(1)
now = hashlib.sha256(rep.read_bytes()).hexdigest()
print('report mtime %s sha %s' % (mtime(rep), now))
print('list   mtime %s sha %s' % (mtime(lst), hashlib.sha256(lst.read_bytes()).hexdigest()))
print('report last written before the list: %s' % (rep.stat().st_mtime <= lst.stat().st_mtime))
print('report equals the list entry: %s' % (entry == now))
print('list equals the delivered SHA: %s' % (hashlib.sha256(lst.read_bytes()).hexdigest() == DELIVERED))
