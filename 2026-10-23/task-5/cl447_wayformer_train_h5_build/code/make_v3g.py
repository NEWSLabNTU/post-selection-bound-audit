"""CL447 supplement 10: derive wf_driver_v3g.py from the delivered v3f file (which is left untouched)."""
import hashlib
src = open('code/versions/code/wf_driver_v3f.py', 'rb').read()
assert hashlib.sha256(src).hexdigest().startswith('be204dbb')
t = src.decode('utf-8')


def sub(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new)


sub('wait until no other CL447 shell runs, then retry; 3rd -> stop (config prior_kills counts kills before this driver).',
    'wait until no other CL447 shell runs, then retry; 3rd -> stop (config prior_kills counts kills before this driver).\n'
    'v3g (supplement 10): while such a solo retry waits or runs no lane claims another batch, and whichever lane is idle may run it.')
sub("    retries = collections.Counter()\n\n    def worker(lane):",
    "    retries = collections.Counter()\n    solo = set()  # v3g: batches whose retry must run with no other CL447 shell\n\n    def worker(lane):")
sub("                if lane >= lanes(env) or (active['n'] >= 1 and",
    "                if solo:  # v3g: only the solo retry may start, only with nothing else running; any lane may take it\n"
    "                    first = next((e for e in queue if e['batch_id'] in solo), None)\n"
    "                    if first is None or active['n'] >= 1 or other_shells(env):\n"
    "                        entry = None\n"
    "                    else:\n"
    "                        queue.remove(first)\n"
    "                        entry = first\n"
    "                        active['n'] += 1\n"
    "                elif lane >= lanes(env) or (active['n'] >= 1 and")
sub("                    active['n'] -= 1\n",
    "                    active['n'] -= 1\n                    solo.discard(entry['batch_id'])\n")
sub("                            while other_shells(env):\n                                time.sleep(60)\n",
    "                            with LOCK:\n                                solo.add(bid)\n")
open('code/wf_driver_v3g.py', 'x', encoding='utf-8', newline='\n').write(t)
print(hashlib.sha256(t.encode('utf-8')).hexdigest())
