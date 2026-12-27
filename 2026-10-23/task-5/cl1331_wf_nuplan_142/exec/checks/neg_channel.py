"""142, venv310, -I -B, CUDA_VISIBLE_DEVICES=''. W1 must-fail cases on the real channel and the real drive pipe.
usage: neg_channel.py WALK_ROOT CASE      CASE = intact | flip | missing
Three development windows of the walk cache go through channel30 + drive.py + receive.accept,
both ends in this process, over their own Lab Drive directory.
  intact   must end closed on both sides with an ack
  flip     one bit of the third ciphertext file (second data block) is changed before it is published
  missing  the third ciphertext file (second data block) is never published
r1 used the fourth file, which is the END frame: all data had already arrived by then"""
import hashlib, json, os, resource, secrets, sys, threading, time
from pathlib import Path

os.umask(0o077)
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
root, case = Path(sys.argv[1]), sys.argv[2]
sys.path.insert(0, str(root / 'service'))
import dependencies142
dependencies142.bind()
sys.path.insert(0, str(root / 'code'))
import channel30, drive, relay30
import receive as rx
import split as s
from wfledger.history import load_cache_index

H = lambda b: hashlib.sha256(b).hexdigest()
box = root / ('neg_%s_%s' % (case, time.strftime('%m%d_%H%M%S')))
src, dst = box / 'src', box / 'dst'
(src / 'cache').mkdir(parents=True)
dst.mkdir()
full = load_cache_index(root / 'cache')
mini = dict(full, windows=full['windows'][:3])
raw = json.dumps(mini).encode()
(src / 'cache/INDEX.json').write_bytes(raw)
for r in mini['windows']:
    n = 'cache/' + r['window_id'] + '.npz'
    (src / n).write_bytes((root / n).read_bytes())
members = s.cache_members(mini, H(raw))
total = sum((src / n).stat().st_size for n in members)
item, inv = H(b'neg item'), H(b'neg inventory')
prior = {k: H(b'neg ' + k.encode()) for k in ('build', 'compare', 'project')}
pin = dict(cache_sha256=H(raw), windows=3, actions=1, **{k: H(k.encode()) for k in
           ('projection_sha256', 'common_sha256', 'comparison_sha256', 'preflight_sha256')})
link = s.handoff_link(item, inv, 'project', prior['project'], pin, members, [])
until = time.time_ns() + int(45e9)
spec = relay30.spec('project', pair=secrets.token_hex(32), item13_sha256=item, inventory_sha256=inv, link=link,
                    limit_bytes=total, files=4, expires_ns=until)
a, b = channel30.Offer(241, spec), channel30.Offer(142, spec)
tag = relay30.pair_sha(spec, a.public, b.public)
rows = (('build', 241, inv, prior['build']), ('compare', 241, inv, prior['compare']))
base = drive.base_for('neg-' + case, tag)
cancel = box / 'cancel'


class Bent(drive.DriveTx):
    def publish(self, frame):
        if self.seq == 2 and case == 'missing':
            self.seq += 1
            return
        if self.seq == 2 and case == 'flip':
            bad = bytearray(frame)
            bad[len(bad) // 2] ^= 1
            frame = bytes(bad)
        super().publish(frame)


res = {}


def end(name, job, tx):
    try:
        res[name] = job()
    except BaseException as e:
        res[name] = 'REFUSED ' + type(e).__name__
    finally:
        tx.close()


def send():
    ch = a.open_once(b.public, tag, drive.DriveRx(base, '142', until, cancel), ta, prior=prior, prior_links=[],
                     authenticated_rows=rows, project_pin=pin)
    with ch.send(dict(pin=pin, manifest=members, manifest_sha256=s.canonical_hash(members), link=link, bytes=total)) as st:
        rx.frame(src, st, 'project', members)
    ch.finish(ch.checked_ack())
    return ch.state


def take():
    ch = b.open_once(a.public, tag, drive.DriveRx(base, '241', until, cancel), tb, prior=prior, prior_links=[],
                     authenticated_rows=rows, project_pin=pin)
    ch.checked_offer()
    with ch.receive() as st:
        ack = rx.accept(dst, st, 'project', members, s.canonical_hash(members), total, link, link,
                        lambda: s.cache_members(load_cache_index(dst / 'cache', H(raw)), H(raw)))
    ch.send_ack(ack)
    ch.finish(ack)
    return ch.state


ta, tb = Bent(base, '241', until, cancel), drive.DriveTx(base, '142', until, cancel)
t0 = time.time()
threads = [threading.Thread(target=end, args=x) for x in (('sender', send, ta), ('receiver', take, tb))]
[t.start() for t in threads]
[t.join() for t in threads]
same = all((dst / n).is_file() and H((dst / n).read_bytes()) == h for n, h in members.items())
print('JSON ' + json.dumps(dict(case=case, ends=res, ack=(dst / 'project.ack').is_file(), stop=(dst / 'project.stop').is_file(),
                                files_equal=same, bytes=total, frames=ta.stats['frames'], seconds=round(time.time() - t0, 1), drive=base.name)))
