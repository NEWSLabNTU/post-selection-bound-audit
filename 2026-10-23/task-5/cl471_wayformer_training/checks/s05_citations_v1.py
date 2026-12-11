"""CL471 supplement 05: every line number and count the report cites, found by script in the delivered bytes."""
import difflib
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent


def text(rel):
    return (H / rel).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').split('\n')


def cite(rel, *needles):
    lines = text(rel)
    for n in needles:
        hits = [i + 1 for i, l in enumerate(lines) if n in l]
        print('CITE %s:%s  %s' % (rel, ','.join(map(str, hits)) or 'NOT FOUND', n))


cite('remote/formal_daemon_v3.py', 'os.makedirs(OUT, exist_ok=True)  #', 'frozen file already exists', 'config already exists', 'CHECKER_SHA256 =', 'if sha(checker) != CHECKER_SHA256',
     'def block(', 'def checked_run(', 'def launch(', 'def spawn(', 'subprocess.Popen(', "], 'first')", "], 'restart'):", "], 'third')", "log('loop error'", 'start_new_session=True',
     "with open(OUT + '/%s.INTERRUPTED_UNUSED.txt'")
cite('remote/formal_daemon.py', "with open(OUT + '/%s.INTERRUPTED_UNUSED.txt'", 'launch(s, seed, card, 1)', "launch(s, info['seed']", 'launch(s, THIRD', 'start_new_session=True')
cite('remote/launch_preconditions_v1.py', 'def check_refs', 'def check_frozen', 'def check_batch_set', 'def check_counts', 'def check_data', 'def check_manifest', 'def expected_fields', 'def check_config', 'def check_application', 'def check_paths', 'RULED = {')
cite('remote/make_frozen.py', "with open(bpath, 'w'")
cite('entry/entry_budget.py', "raise BudgetStop('local budget: free space of %s unreadable")
cite('entry/train_entry.py', 'reservation = guard.open(files)', '    except BaseException as exc:', 'settled = _settle_failure(', 'trainer.fit(model=model', 'print(json.dumps(dict(payload, exit_code=code)', 'sys.exit(main())')
cite('remote/watch_launch_v4.sh', 'HOME_LINE=', 'TMP3_BASE=', 'TMP3_PER_BATCH=')

a, b = text('remote/formal_daemon.py'), text('remote/formal_daemon_v3.py')
d = list(difflib.unified_diff(a, b, lineterm=''))
print('v2->v3 (line endings ignored): hunks %d, added %d, removed %d' % (sum(l.startswith('@@') for l in d),
      sum(l.startswith('+') and not l.startswith('+++') for l in d), sum(l.startswith('-') and not l.startswith('---') for l in d)))

cases = re.findall(r'^CASE (\S+)', (H / 'raw/rehearsal_s05_20261122T190841/files/driver.log').read_text(encoding='utf-8'), re.M)
print('cases', len(cases), {k: cases.count(k) for k in sorted(set(cases))})
driver = (H / 'raw/rehearsal_s05_20261122T190841/files/driver.log')
print('driver.log', hashlib.sha256(driver.read_bytes()).hexdigest())
for rel in ('remote/formal_daemon_v3.py', 'remote/launch_preconditions_v1.py', 'remote/watch_launch_v4.sh', 'ref241/configs/formal-s20261007-v1.json',
            'remote/make_frozen.py', 'remote/make_config.py', 'entry/train_entry.py'):
    data = (H / rel).read_bytes()
    print('SHA %s %s CR=%d' % (hashlib.sha256(data).hexdigest(), rel, data.count(b'\r')))
