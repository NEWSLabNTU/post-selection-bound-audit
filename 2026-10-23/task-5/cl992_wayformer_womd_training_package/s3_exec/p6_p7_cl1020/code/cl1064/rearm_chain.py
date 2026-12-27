"""241, in tmux: let the rest of a seed's later chain run after one of its segments failed for lack of memory beside another user's jobs (gate CL1064, R-1 to R-7).
usage: rearm_chain.py CONFIG_JSON CONFIG_SHA256        one attempt per work folder
It watches one released chain waiter.  When the chain is complete it ends.  When a segment fails, it goes on only if that segment's console ends with an
out-of-memory error, another user's process was on the card before and after, and the segment left no seal; any other failure, or the third one of the same
segment, stops it and nothing is renamed.  Then: the release file, its sidecar, the failed output folder and the waiter's folder get the ending .failed_N; a
release for the rest is written: the launched one without the sealed segments, where a digest of a sealed segment is the one on disk; the same waiter is started
with the same config file.  It gets that release when the card has held the release's own rule without a break for hold_seconds.
A later step of the next seed that stopped because it saw this chain fail is started again by its own command; its stopped folder gets the ending .stopped_N.
It sends no signal to any process, deletes nothing and starts no program on the card itself."""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import card_step as S
import rearm as R

LATER = re.compile(r'SEAL_OF_SEGMENT_(\d+)')
SAW = 'the chain before this one ended with status failed'
LIMIT = 2


def rest(doc, n, seals):
    """The release of segments n, n+1, ...; seals[j] is the digest of sealed segment j < n.  Nothing else changes."""
    def value(v):
        m = LATER.fullmatch(v) if isinstance(v, str) else None
        return v if m is None else seals[int(m.group(1))] if int(m.group(1)) < n else 'SEAL_OF_SEGMENT_%d' % (int(m.group(1)) - n)
    return dict(doc, segments=[{k: value(v) for k, v in p.items()} for p in doc['segments'][n:]])


def last(rows, kind):
    return next((e for e in reversed(rows) if e['kind'] == kind), None)


class Chain(R.Rearm):
    def __init__(self, c):
        super().__init__(c)
        self.side, self.fails, self.doc, self.rearms = Path(c['release'] + '.sha256'), {}, None, 0

    def facts(self):
        rows = S.events(self.c['chain'])
        return rows, last(rows, 'launch'), None, S.status(self.c['chain'])

    def watch(self):
        """Until the chain has ended: None when it is complete, else (number of the failed segment, last reading with another user while it ran, launch)."""
        before, launched, current = None, None, None
        while True:
            over = S.status(self.c['chain'])                      # read before the events: an exit record is written after them
            rows = S.events(self.c['chain'])
            launch, start, end = (last(rows, k) for k in ('launch', 'segment_start', 'segment_end'))
            if launch and launched is None:
                S.need(rows[0]['code_manifest_sha256'] == self.c['code_manifest_sha256'], 'the waiter has other code')
                launched, self.doc = launch, None
                self.n += 1
                self.event('launched', attempt=self.n, launched=launch['time'], release_sha256=launch['release_sha256'], segments=launch['segments'], config_sha256=rows[0]['config_sha256'], seen_by_the_waiter=launch['seen'])
            if launched and self.doc is None and R.same(self.release, launched['release_sha256']):
                self.doc = json.loads(self.release.read_bytes())
                self.rule = self.doc['card']
                S.need(self.rule['rule'] == 'ours_absent_free' and len(self.doc['segments']) == launched['segments'], 'the release has another card rule or another number of segments')
                self.event('release_read', attempt=self.n, outputs=[p['output'] for p in self.doc['segments']])
            if over == 'completed':
                return None
            if over is not None:
                S.need(over == 'failed' and end is not None and start['n'] == end['n'] == json.loads((Path(self.c['chain']) / 'EXIT.json').read_bytes())['segment'],
                       'the waiter ended with status %s, not with a failed segment' % over)
                return end['n'], before if current == end['n'] else None, launched
            running = start is not None and (end is None or end['n'] < start['n'])
            if running:
                if current != start['n']:
                    before, current = None, start['n']
                row = self.card('running')
                before = row if self.others(row) else before
            elif rows and self.gone(self.c['chain'], 'waiter.py'):
                time.sleep(2)
                S.need(S.status(self.c['chain']) is not None, 'the waiter is gone without an exit record')
            self.nap(self.c['watch_seconds'] if running else None)

    def judge_chain(self, n, before, launch):
        """Stops unless this is the one case in which the chain may go on -> the release of the rest."""
        c = self.c
        after = self.card('after the failure')
        rows = S.events(c['chain'])
        console = sorted(Path(c['chain']).glob('console_%02d_*.txt' % n))
        text = console[0].read_text(errors='replace') if console else ''
        error = next((x for x in reversed(text.splitlines()) if R.LAST.match(x)), '')
        at = rows.index(next(e for e in rows if e['kind'] == 'segment_start' and e['n'] == n))
        output = rows[at]['output']
        seen = next((e['seen'] for e in reversed(rows[:at]) if 'seen' in e), {})                    # the waiter's last look at the card before this segment
        guests = [p for p in seen.get('compute_pids', []) if p not in seen.get('ours', [])]
        self.fails[output] = self.fails.get(output, 0) + 1
        self.event('failed', attempt=self.n, segment=n, output=output, failure_of_this_segment=self.fails[output], exit=json.loads((Path(c['chain']) / 'EXIT.json').read_bytes()),
                   last_error=error[:1500], before=before, at_start=seen, after=after)
        S.need(not os.path.lexists(output + '/SEAL.json'), 'the failed segment left a seal; not started again')
        S.need(R.OOM.match(error), 'the console does not end with an out-of-memory error; not started again')
        S.need(before is not None or guests, 'no other user\'s process on the card before the failure; not started again')
        S.need(self.others(after), 'no other user\'s process on the card after the failure; not started again')
        S.need(self.fails[output] <= LIMIT, 'failure %d of this segment for lack of memory; %d re-arms are the limit' % (self.fails[output], LIMIT))
        S.need(self.doc is not None and R.same(self.release, launch['release_sha256']), 'the release file is not in place under its name; another step may hold it; not started again')
        parts = self.doc['segments']
        S.need(parts[n]['output'] == output, 'the failed segment is not the one of the release')
        seals = []
        for j, p in enumerate(parts[:n]):
            end = next((e for e in rows if e['kind'] == 'segment_end' and e['n'] == j), None)
            seal = Path(p['output']) / 'SEAL.json'
            S.need(end is not None and end['rc'] == 0 and end['sealed'] and seal.is_file() and seal.stat().st_mode & 0o777 == 0o444, 'segment %d is not sealed' % j)
            seals.append(S.sha(seal.read_bytes()))
        for e in rows:
            if e['kind'] == 'segment_start':
                for k, v in e['filled'].items():
                    S.need(v == seals[int(LATER.fullmatch(parts[e['n']][k]).group(1))], 'a seal on disk is not the one an earlier segment was given')
        S.need(not any(os.path.lexists(p['output']) for p in parts[n + 1:]), 'an output folder of a later segment exists')
        S.need(not os.path.lexists(str(self.aside)), 'a file with the aside name exists; nothing was moved')
        return output, json.dumps(rest(self.doc, n, seals), indent=1, sort_keys=True).encode()

    def start_rest(self, output, new, config_sha256):
        c, end = self.c, '.failed_%d' % self.n
        names = [str(self.release), str(self.side), output, c['chain']]
        S.need(not any(os.path.lexists(x + end) for x in names), 'a name with the new ending exists; nothing was moved')
        S.need(R.same(c['chain'] + '.json', config_sha256), 'the waiter config differs; nothing was moved')
        self.session_over(c['session'], c['chain'], 'waiter.py')
        for x in names:                                             # the release file first: from here on nothing can start
            os.rename(x, x + end)
        with self.aside.open('xb') as h:
            h.write(new)
        with self.side.open('xb') as h:
            h.write(('%s  %s\n' % (S.sha(new), self.release.name)).encode())
        self.event('moved_aside', kept={x: x + end for x in names}, rest_sha256=S.sha(new), segments=len(json.loads(new)['segments']))
        rows = self.run(c['session'], c['command'].replace('CONFIG_SHA256', config_sha256), c['chain'], 2)
        S.need((rows[0]['config_sha256'], rows[0]['code_manifest_sha256']) == (config_sha256, c['code_manifest_sha256']) and rows[-1]['release'] == S.MISSING, 'the new waiter differs from the first')
        setting = [x for x in Path('/proc/%d/environ' % rows[0]['pid']).read_bytes().decode().split('\0') if x.startswith('PYTORCH_CUDA_ALLOC_CONF=')]
        S.need(setting == [c['allocator']], 'the new waiter has another allocator setting: %s' % setting)
        self.rearms += 1
        self.event('started_again', after_attempt=self.n, allocator=setting[0], pid=rows[0]['pid'])

    def session_over(self, session, folder, program):
        def look():
            left = subprocess.run(['tmux', 'has-session', '-t', '=' + session], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
            return (True if not left and self.gone(folder, program) else None), dict(waits_for_the_end_of=session)
        self.until(look)

    def run(self, session, command, folder, lines):
        subprocess.run(['tmux', 'new-session', '-d', '-s', session, command], check=True)

        def up():
            rows = S.events(folder)
            return (rows if len(rows) >= lines else None), dict(started=session)
        return self.until(up)

    def following(self):
        """The later step of the next seed: started again if, and only if, it stopped because it saw this chain fail."""
        c = self.c['next']
        if c is None:
            return
        self.nap(c['look_after_seconds'])                           # several of its polls: by now it has seen the failure or the new folder
        folder = Path(c['folder'])
        end = json.loads((folder / 'EXIT.json').read_bytes()) if (folder / 'EXIT.json').is_file() else None
        if not folder.is_dir() or end is None or (end['status'], end.get('reason')) != ('stopped', SAW):
            self.event('next_left_alone', there=folder.is_dir(), exit=end)
            return
        kept = '%s.stopped_%d' % (folder, self.n)
        S.need(not os.path.lexists(kept), 'a folder with the new name of the next step exists')
        self.session_over(c['session'], folder, 'later_step.py')
        os.rename(str(folder), kept)
        rows = self.run(c['session'], c['command'], folder, 2)
        self.event('next_started_again', kept=kept, config_sha256=rows[0]['config_sha256'], pid=rows[0]['pid'])

    def rearm_chain(self):
        c = self.c
        S.need(c['hold_seconds'] > 0, 'no hold time')
        self.event('program', rearm_chain_sha256=S.sha(Path(__file__).read_bytes()), rearm_sha256=S.sha(Path(R.__file__).read_bytes()))
        while True:
            found = self.watch()
            if found is None:
                break
            n, before, launch = found
            config = S.events(c['chain'])[0]['config_sha256']
            output, new = self.judge_chain(n, before, launch)
            self.start_rest(output, new, config)
            try:
                self.following()
            except (S.Stop, OSError, subprocess.SubprocessError) as error:      # this chain goes on; the next seed's step is then left to a person
                self.event('next_not_started', error=type(error).__name__ + ': ' + str(error)[:300])
            self.hold(S.sha(new))
        return dict(result='chain complete', rearms=self.rearms)


S.FIELDS['rearm_chain'] = S.COMMON | {'session', 'command', 'code_manifest_sha256', 'allocator', 'gpu_uuid', 'nvidia_smi', 'hold_seconds', 'watch_seconds', 'next'}
S.Step = Chain
if __name__ == '__main__':
    sys.exit(S.main())
