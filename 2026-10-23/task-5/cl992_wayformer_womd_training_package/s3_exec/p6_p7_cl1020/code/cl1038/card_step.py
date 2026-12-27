"""241, in tmux: one step of "main ledgers first" (dispatch CL1038).  usage: card_step.py CONFIG_JSON CONFIG_SHA256     one attempt per work folder
  pause    hold a running chain of segments at a segment boundary: rename its release file, confirm that its waiter has seen that and waits
  start    after the pause: run the released scripts that arm one seed's two main segments, then wait until both are sealed
  resume   after the start step: rename the same release file back, confirm that the chain's waiter accepts it
The waiter in question is the released code_p7g/waiter.py, unchanged: without its release file it starts nothing and goes on waiting.
Any step that finds something else than it expects stops, changes nothing further and writes EXIT.json "stopped"; the next step then stops too.
It sends no signal to any process, deletes nothing and does not look at the card."""
import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

COMMON = {'step', 'work', 'poll_seconds', 'max_polls', 'chain', 'release', 'aside'}
FIELDS = {'pause': COMMON | {'after', 'exact'},
          'start': COMMON | {'before', 'landing', 'manifest_sha256', 'preflight_console', 'scripts', 'segment_1', 'handover', 'main', 'sealed'},
          'resume': COMMON | {'before'}}
MISSING = 'no release file with sidecar'


class Stop(Exception):
    pass


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='milliseconds')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def need(good, why):
    if not good:
        raise Stop(why)


def events(folder):
    """The whole lines of a waiter's events.jsonl; none if there is no file yet."""
    try:
        raw = (Path(folder) / 'events.jsonl').read_bytes()
    except FileNotFoundError:
        return []
    return [json.loads(x) for x in raw[:raw.rfind(b'\n') + 1].splitlines()]


def status(folder):
    try:
        return json.loads((Path(folder) / 'EXIT.json').read_bytes())['status']
    except (FileNotFoundError, ValueError):
        return None


def facts(chain):
    """What the chain's own records say: (events, last started, last ended, launch digest, exit status)"""
    rows = events(chain)
    pick = lambda kind, key: next((e[key] for e in reversed(rows) if e['kind'] == kind), None)
    return rows, pick('segment_start', 'n'), pick('segment_end', 'n'), pick('launch', 'release_sha256'), status(chain)


def alive(rows):
    """The waiter that wrote these events still runs."""
    try:
        return b'waiter.py' in Path('/proc/%d/cmdline' % rows[0]['pid']).read_bytes()
    except (FileNotFoundError, ProcessLookupError, IndexError):
        return False


def held(chain):
    """The waiter waits between two segments and its last reading found no release file."""
    rows, started, ended, _, over = facts(chain)
    return bool(over is None and rows and started == ended and rows[-1]['kind'] == 'state' and rows[-1]['release'] == MISSING and alive(rows))


class Step:
    def __init__(self, c):
        self.c, self.polls = c, 0
        self.work = Path(c['work'])
        self.work.mkdir(parents=True, mode=0o700)
        self.log = (self.work / 'events.jsonl').open('x')

    def event(self, kind, **info):
        self.log.write(json.dumps(dict(info, kind=kind, time=now()), sort_keys=True) + '\n')
        self.log.flush()
        os.fsync(self.log.fileno())
        print(kind, json.dumps(info, sort_keys=True), flush=True)

    def nap(self, seconds=None):
        self.polls += 1
        need(self.c['max_polls'] is None or self.polls < self.c['max_polls'], 'TEST_END')
        time.sleep(self.c['poll_seconds'] if seconds is None else seconds)

    def until(self, look):
        """look() -> a value that ends the wait, or None; changes of what it shows are written down."""
        last, beat = object(), time.monotonic()
        while True:
            value, shown = look()
            if shown != last or time.monotonic() - beat > 3600:
                self.event('state', **shown)
                last, beat = shown, time.monotonic()
            if value is not None:
                return value
            self.nap()

    def before(self):
        """The exit record of the step before this one."""
        def look():
            s = status(self.c['before'])
            need(s in (None, 'completed'), 'the step before this one did not complete')
            return s, dict(step_before=s)
        self.until(look)
        return json.loads((Path(self.c['before']) / 'EXIT.json').read_bytes())

    def pause(self):
        c = self.c
        release, aside = Path(c['release']), Path(c['aside'])

        def boundary():
            rows, started, ended, launched, over = facts(c['chain'])
            shown = dict(chain_exit=over, segment_started=started, segment_ended=ended)
            need(over in (None, 'completed'), 'the chain ended with status %s; nothing was moved' % over)
            if over:
                return 'over', shown
            need(not (c['exact'] and started is not None and started > c['after']), 'segment %s has started already; nothing was moved' % started)
            return ('go' if started is not None and started >= c['after'] else None), shown

        if self.until(boundary) == 'over':
            return dict(result='chain complete')
        rows, started, ended, launched, _ = facts(c['chain'])
        need(alive(rows), 'the waiter of the chain is gone; nothing was moved')
        need(not os.path.lexists(str(aside)), 'a file with the aside name exists; nothing was moved')
        need(release.is_file() and sha(release.read_bytes()) == launched, 'the release file is not the launched one; nothing was moved')
        # The waiter reads the release file only while it waits.  So the file is renamed while a segment runs, or, between two segments,
        # right after a reading was written to decisions.jsonl, when the waiter sleeps.  If that reading started a segment, look again.
        decisions = Path(c['chain']) / 'decisions.jsonl'
        while True:
            _, started, ended, _, over = facts(c['chain'])
            if over:
                return dict(result='chain complete')
            need(not c['exact'] or started == c['after'], 'segment %s has started already; nothing was moved' % started)
            if started != ended:
                break
            size = decisions.stat().st_size
            while decisions.stat().st_size == size and status(c['chain']) is None and facts(c['chain'])[1] == started:
                self.nap(.02)
            if facts(c['chain'])[1] == started and json.loads(decisions.read_text().splitlines()[-1])['result'] != 'launch':
                break
            self.nap(.2)
        count = len(events(c['chain']))
        os.rename(str(release), str(aside))
        self.event('moved_aside', release_sha256=launched, during_segment=started if started != ended else None, last_ended=ended)

        def stopped():
            rows, started, ended, _, over = facts(c['chain'])
            need(over in (None, 'completed'), 'the chain ended with status %s after the release was moved aside' % over)
            if over:
                return 'over', dict(chain_exit=over)
            need(alive(rows), 'the waiter of the chain is gone')
            good = held(c['chain']) and len(rows) > count
            return ('held' if good else None), dict(chain_exit=over, segment_started=started, segment_ended=ended, held=good)

        if self.until(stopped) == 'over':
            return dict(result='chain complete')
        after = facts(c['chain'])[2]
        need(not c['exact'] or after == c['after'], 'the chain stands after segment %s' % after)
        return dict(result='held', after_segment=after, release_sha256=launched)

    def start(self):
        c = self.c
        first = self.before()
        need(first['result'] == 'chain complete' or held(c['chain']) and not os.path.lexists(c['release']), 'the chain is not held')
        receipt = json.loads((Path(c['landing']) / 'LANDING_RECEIPT.json').read_bytes())
        need(receipt['status'] == 'pass' and receipt['manifest_sha256'] == c['manifest_sha256'] == sha((Path(c['landing']) / 'MANIFEST.json').read_bytes()), 'the P6 landing differs')
        need(Path(c['preflight_console']).is_file(), 'no record of the CPU preflight')
        text = Path(c['preflight_console']).read_text()
        need('PREFLIGHT_PASS' in text and 'PREFLIGHT_RC 0' in text, 'the CPU preflight has not passed')
        for path, digest in c['scripts']:
            need(sha(Path(path).read_bytes()) == digest, 'script differs: ' + path)
        for n, (path, _) in enumerate(c['scripts']):
            with (self.work / ('console_%d.txt' % n)).open('xb') as console:
                rc = subprocess.run(['bash', path], stdout=console, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode
            self.event('script', path=path, rc=rc)
            need(rc == 0, 'script ended with rc %d: %s' % (rc, path))

        def look():
            one, two, hand = status(c['segment_1']), status(c['main']), events(c['handover'])
            shown = dict(segment_1=one, handover=hand[-1]['kind'] if hand else None, main=two)
            need(one in (None, 'completed') and two in (None, 'completed') and shown['handover'] not in ('stopped', 'test_end'), 'a main segment or its hand-over stopped: ' + json.dumps(shown))
            return two, shown
        self.until(look)
        for folder in c['sealed']:
            path = Path(folder) / 'SEAL.json'
            need(path.is_file() and path.stat().st_mode & 0o777 == 0o444, 'not sealed: ' + folder)
        return dict(result='main ledger sealed', seals={f: sha((Path(f) / 'SEAL.json').read_bytes()) for f in c['sealed']})

    def resume(self):
        c = self.c
        self.before()
        release, aside = Path(c['release']), Path(c['aside'])
        rows, _, _, launched, over = facts(c['chain'])
        if over == 'completed':
            return dict(result='chain complete')
        need(held(c['chain']), 'the chain is not held by a missing release file')
        need(not os.path.lexists(str(release)), 'a release file is in place already')
        need(aside.is_file() and sha(aside.read_bytes()) == launched, 'the file that was moved aside is not the launched release')
        need(Path(str(release) + '.sha256').read_text().split()[:1] == [launched], 'the sidecar does not name the launched release')
        count = len(rows)
        os.rename(str(aside), str(release))
        self.event('moved_back', release_sha256=launched)

        def look():
            rows, started, _, _, over = facts(c['chain'])
            need(over in (None, 'completed'), 'the chain ended with status %s' % over)
            new = [e for e in rows[count:] if e['kind'] == 'segment_start' or e['kind'] == 'state' and e['release'] == 'ok']
            return ('on' if new or over else None), dict(chain_exit=over, segment_started=started)
        self.until(look)
        return dict(result='chain goes on', release_sha256=launched)


def main():
    raw = Path(sys.argv[1]).read_bytes()
    if sha(raw) != sys.argv[2]:
        raise SystemExit('REFUSED config digest differs')
    c = json.loads(raw)
    if c.get('step') not in FIELDS or set(c) != FIELDS[c['step']]:
        raise SystemExit('REFUSED config fields differ')
    s = Step(c)
    s.event('armed', pid=os.getpid(), config_sha256=sys.argv[2], program_sha256=sha(Path(__file__).read_bytes()), step=c['step'])
    try:
        out = dict(getattr(s, c['step'])(), status='completed')
    except Exception as error:
        out = dict(status='stopped', reason=str(error)[:500] if isinstance(error, Stop) else type(error).__name__ + ': ' + str(error)[:500])
    s.event('end', **out)
    part = s.work / 'EXIT.json.part'
    part.write_text(json.dumps(dict(out, time=now()), sort_keys=True) + '\n')
    os.rename(str(part), str(s.work / 'EXIT.json'))
    return 0 if out['status'] == 'completed' else 1


if __name__ == '__main__':
    sys.exit(main())
