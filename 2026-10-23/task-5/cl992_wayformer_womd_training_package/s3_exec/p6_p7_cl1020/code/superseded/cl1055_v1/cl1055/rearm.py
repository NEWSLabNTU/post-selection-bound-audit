"""241, in tmux: start a waiter's first segment again, as it was, after it failed for lack of memory beside another user's jobs (dispatch CL1055, R-1 to R-6).
usage: rearm.py CONFIG_JSON CONFIG_SHA256        one attempt per work folder
It watches one released waiter.  When the first segment is sealed it ends.  When that segment fails, it goes on only if the console ends with an out-of-memory
error, another user's process was on the card before and after, and nothing is sealed; any other failure, or the third one, stops it and nothing is renamed.
Then: the release file is renamed aside; the failed output folder, the waiter's folder and the stopped hand-over's folder get the ending .failed_N; waiter and
hand-over are started by their released commands with the same config files.  The waiter starts nothing without its release file.  That file gets its name
back when the card has held the release's own rule without a break for hold_seconds; if the card falls below before the waiter starts, it is taken away again.
It sends no signal to any process, deletes nothing, writes no release and starts no program on the card itself."""
import json
import os
import pwd
import re
import subprocess
import sys
import time
from pathlib import Path

import card_step as S

OOM = re.compile(r'(torch\.(cuda\.)?OutOfMemoryError: CUDA out of memory|(RuntimeError|torch\.AcceleratorError): CUDA error: out of memory)')
LAST = re.compile(r'[A-Za-z_][\w.]*(Error|Exception|Interrupt|Exit)\b')
NO_HAND = 'segment 1 did not complete; nothing is placed'


def same(path, digest):
    return Path(path).is_file() and S.sha(Path(path).read_bytes()) == digest


class Rearm(S.Step):
    def __init__(self, c):
        super().__init__(c)
        self.cards = (self.work / 'card.jsonl').open('x')
        self.release, self.aside = Path(c['release']), Path(c['aside'])
        self.n = 0

    # ---- the card
    def smi(self, query):
        done = subprocess.run([self.c['nvidia_smi'], '-i', self.c['gpu_uuid'], query, '--format=csv,noheader,nounits'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
        S.need(done.returncode == 0, 'nvidia-smi rc %d' % done.returncode)
        return [x.strip() for x in done.stdout.decode().splitlines() if x.strip()]

    def card(self, when):
        """One reading: free memory and every compute process with its user; a reading that fails is written down as such."""
        row = dict(time=S.now(), when=when, attempt=self.n)
        try:
            rows = []
            for pid, used in (x.split(',', 1) for x in self.smi('--query-compute-apps=pid,used_memory')):
                try:
                    uid = os.stat('/proc/%d' % int(pid)).st_uid
                except FileNotFoundError:
                    uid = None                      # listed but gone: counted as ours for the rule, never as another user's
                try:
                    user = pwd.getpwuid(uid).pw_name if uid is not None else 'gone'
                except KeyError:
                    user = str(uid)
                rows.append(dict(pid=int(pid), user=user, mib=used.strip(), whose='gone' if uid is None else 'ours' if uid == os.getuid() else 'other'))
            row.update(processes=rows, free_mib=int(self.smi('--query-gpu=memory.free')[0]))
        except (OSError, ValueError, IndexError, subprocess.SubprocessError, S.Stop) as error:
            row = dict(time=row['time'], when=when, attempt=self.n, error=type(error).__name__ + ': ' + str(error)[:200])
        self.cards.write(json.dumps(row, sort_keys=True) + '\n')
        self.cards.flush()
        return row

    @staticmethod
    def others(row):
        return [p for p in row.get('processes', []) if p['whose'] == 'other']

    def good(self, row):
        return 'error' not in row and all(p['whose'] == 'other' for p in row['processes']) and row['free_mib'] >= self.rule['min_free_mib']

    # ---- the waiter
    def facts(self):
        rows = S.events(self.c['chain'])
        find = lambda kind: next((e for e in rows if e['kind'] == kind), None)
        return rows, find('launch'), next((e for e in rows if e['kind'] == 'segment_end' and e['n'] == 0), None), S.status(self.c['chain'])

    def gone(self, folder, program):
        rows = S.events(folder)
        try:
            return program.encode() not in Path('/proc/%d/cmdline' % rows[0]['pid']).read_bytes()
        except (FileNotFoundError, ProcessLookupError):
            return True

    def watch(self):
        """Until the first segment has ended: (sealed or not, the last reading with another user's process while it ran)."""
        before, launched = None, None
        while True:
            rows, launch, end, over = self.facts()
            if launch and launched is None:
                launched = launch
                self.n += 1
                S.need(same(self.release, launch['release_sha256']), 'the release in place is not the launched one')
                self.rule = json.loads(self.release.read_bytes())['card']
                S.need(self.rule['rule'] == 'ours_absent_free' and rows[0]['code_manifest_sha256'] == self.c['code_manifest_sha256'], 'the waiter has another card rule or other code')
                self.event('launched', attempt=self.n, seen_by_the_waiter=launch['seen'], launched=launch['time'], release_sha256=launch['release_sha256'], config_sha256=rows[0]['config_sha256'])
            if end and end['sealed'] and end['rc'] == 0:
                return True, None, launched
            if over is not None:
                S.need(end is not None and over == 'failed', 'the waiter ended with status %s without an end of its first segment' % over)
                return False, before, launched
            if launch and end is None:
                row = self.card('running')
                before = row if self.others(row) else before
            if rows and over is None and self.gone(self.c['chain'], 'waiter.py'):
                time.sleep(2)
                S.need(S.status(self.c['chain']) is not None, 'the waiter is gone without an exit record')
            self.nap()

    def judge(self, before, launch):
        """Stops unless this is the one case in which the segment may be started again."""
        c = self.c
        after = self.card('after the failure')
        console = sorted(Path(c['chain']).glob('console_00_*.txt'))
        text = console[0].read_text(errors='replace') if console else ''
        last = next((x for x in reversed(text.splitlines()) if LAST.match(x)), '')
        guests = [p for p in launch['seen']['compute_pids'] if p not in launch['seen']['ours']]
        self.event('failed', attempt=self.n, exit=json.loads((Path(c['chain']) / 'EXIT.json').read_bytes()), last_error=last[:1500], before=before, at_launch=launch['seen'], after=after)
        S.need(not os.path.lexists(str(Path(c['output']) / 'SEAL.json')), 'the failed segment left a seal; not started again')
        S.need(OOM.match(last), 'the console does not end with an out-of-memory error; not started again')
        S.need(before is not None or guests, 'no other user\'s process on the card before the failure; not started again')
        S.need(self.others(after), 'no other user\'s process on the card after the failure; not started again')
        S.need(self.n <= c['max_rearms'], 'failure %d for lack of memory; %d re-arms are the limit' % (self.n, c['max_rearms']))
        S.need(same(self.release, launch['release_sha256']), 'the release file is not in place under its name; another step may hold it; not started again')
        S.need(not os.path.lexists(str(self.aside)), 'a file with the aside name exists; nothing was moved')

    def aside_and_start(self, launch, config_sha256):
        c = self.c
        hand, names = c['handover'], [c['output'], c['chain']]
        if hand:
            names.append(hand['folder'])

            def stopped():
                rows = S.events(hand['folder'])
                kind = rows[-1]['kind'] if rows else None
                S.need(kind in ('armed', 'state', 'stopped') and (kind != 'stopped' or rows[-1]['reason'] == NO_HAND), 'the hand-over stands at %s; not started again' % kind)
                free = kind == 'stopped' and self.gone(hand['folder'], 'handover.py')
                return (True if free else None), dict(handover=kind)
            self.until(stopped)
        new = ['%s.failed_%d' % (x, self.n) for x in names]
        S.need(not any(os.path.lexists(x) for x in new), 'a folder with the new name exists; nothing was moved')
        S.need(same(c['chain'] + '.json', config_sha256), 'the waiter config differs; nothing was moved')

        def ended():
            left = [x for x in [c['session']] + ([hand['session']] if hand else []) if subprocess.run(['tmux', 'has-session', '-t', '=' + x], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0]
            return (True if not left and self.gone(c['chain'], 'waiter.py') else None), dict(sessions_left=left)
        self.until(ended)
        os.rename(str(self.release), str(self.aside))
        for old, to in zip(names, new):
            os.rename(old, to)
        self.event('moved_aside', release_sha256=launch['release_sha256'], kept={old: to for old, to in zip(names, new)})
        for session, command in [(c['session'], c['command'].replace('CONFIG_SHA256', config_sha256))] + ([(hand['session'], hand['command'])] if hand else []):
            subprocess.run(['tmux', 'new-session', '-d', '-s', session, command], check=True)

        def up():
            rows, theirs = S.events(c['chain']), S.events(hand['folder']) if hand else []
            return (rows if len(rows) > 1 and (theirs or not hand) else None), dict(waiter=len(rows) > 1, handover=bool(theirs))
        rows = self.until(up)
        S.need((rows[0]['config_sha256'], rows[0]['code_manifest_sha256']) == (config_sha256, c['code_manifest_sha256']) and rows[-1]['release'] == S.MISSING, 'the new waiter differs from the first')
        setting = [x for x in Path('/proc/%d/environ' % rows[0]['pid']).read_bytes().decode().split('\0') if x.startswith('PYTORCH_CUDA_ALLOC_CONF=')]
        S.need(setting == [c['allocator']], 'the new waiter has another allocator setting: %s' % setting)
        self.event('started_again', after_attempt=self.n, allocator=setting[0], pid=rows[0]['pid'])

    def hold(self, digest):
        """The release file gets its name back after hold_seconds of good readings; taken away again if a reading fails before the launch."""
        since, seen, placed = None, 0., False
        while True:
            row = self.card('holding')
            rows, launch, _, over = self.facts()
            t = time.monotonic()
            if launch:
                if not placed:                      # the waiter had read the file just before it was taken away
                    os.rename(str(self.aside), str(self.release))
                    self.event('moved_back', release_sha256=digest, why='the waiter has started')
                return
            S.need(over is None and not self.gone(self.c['chain'], 'waiter.py'), 'the new waiter is gone before a launch')
            if not self.good(row) or t - seen > 4 * self.c['poll_seconds'] + 10:
                since = None
                if placed:
                    os.rename(str(self.release), str(self.aside))
                    placed = False
                    self.event('taken_away', reading=row)
            if self.good(row):
                since = t if since is None else since
            seen = t
            if not placed and since is not None and t - since >= self.c['hold_seconds']:
                S.need(same(self.aside, digest) and not os.path.lexists(str(self.release)), 'the release that was moved aside differs')
                os.rename(str(self.aside), str(self.release))
                placed = True
                self.event('moved_back', release_sha256=digest, good_for_seconds=round(t - since, 1), reading=row)
            self.nap()

    def rearm(self):
        c = self.c
        S.need(c['hold_seconds'] > 0 and c['max_rearms'] == 2, 'other limits than prepared')
        self.event('program', rearm_sha256=S.sha(Path(__file__).read_bytes()))
        while True:
            fine, before, launch = self.watch()
            if fine:
                break
            digest = S.events(c['chain'])[0]['config_sha256']
            self.judge(before, launch)
            self.aside_and_start(launch, digest)
            self.hold(launch['release_sha256'])
        self.event('sealed', attempt=self.n)
        if c['handover']:
            def over():
                kind = (S.events(c['handover']['folder']) or [dict(kind=None)])[-1]['kind']
                S.need(kind not in ('stopped', 'test_end'), 'the first segment is sealed, but its hand-over stands at ' + str(kind))
                return (kind if kind == 'done' else None), dict(handover=kind)
            self.until(over)
        return dict(result='first segment sealed', attempts=self.n)


S.FIELDS['rearm'] = S.COMMON | {'session', 'command', 'code_manifest_sha256', 'allocator', 'output', 'handover', 'gpu_uuid', 'nvidia_smi', 'hold_seconds', 'max_rearms'}
S.Step = Rearm
if __name__ == '__main__':
    sys.exit(S.main())
