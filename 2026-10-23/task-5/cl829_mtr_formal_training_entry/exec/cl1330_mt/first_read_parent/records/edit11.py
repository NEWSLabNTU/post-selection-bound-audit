"""After the second review, and the rehearsal of what the first two changed. Usage: edit11.py <folder with code/ and rehearsal/>"""
import os, sys
from pathlib import Path
Q = Path(sys.argv[1])
def edit(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b, *n in pairs:
        assert t.count(a) == (n[0] if n else 1), (name, t.count(a), a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)
edit('code/common41.py',
 ("HERE = Path(__file__).resolve().parent\n",
  "HERE = Path(__file__).resolve().parent\nif POSIX:                                                # where it is ignored, every child seems to end with 0\n    signal.signal(signal.SIGCHLD, signal.SIG_DFL)\n"),
 ("import os\nimport socket\n", "import os\nimport signal\nimport socket\n"),
 ("    except OSError:\n        f.close()\n        raise Refused(word) from None\n    return f\n",
  "    except OSError:\n        f.close()\n        raise Refused(word) from None\n    f.truncate(0)\n    f.write(b'%d\\n' % os.getpid())                        # so that a person finds the process\n    f.flush()\n    return f\n"))
edit('code/labels41.py',
 ("                ok = stat.S_ISREG(os.lstat(x['path']).st_mode) and os.access(x['path'], os.R_OK)\n",
  "                p = Path(x['path'])                      # ledger41.Files refuses a link, but only when it opens\n"
  "                ok = p.resolve(strict=True) == p and stat.S_ISREG(os.lstat(p).st_mode) and os.access(p, os.R_OK)\n"),
 ("from io import BytesIO\n", "from io import BytesIO\nfrom pathlib import Path\n"),
 ("unless all it will open is there and readable; it opens nothing of it. It is\n", "unless all it will open is there, readable and reached through no link; it opens\n                    nothing. It is\n"))
edit('rehearsal/hooks41.py',
 ("  labels               the label source breaks off after ten windows\n",
  "  labels               the label source breaks off after ten windows\n"
  "  marks                the annotations raise, once\n"
  "  absent               the label source is not there when it is asked before the access record, once in the whole run\n"
  "  die                  the process is gone when the acceptance would start\n"
  "  root_records         below the root no record but F and C can be made, and the log there takes only their lines\n"),
 ("import json\nimport subprocess\n", "import json\nimport os\nimport subprocess\n"),
 ("            elif name == 'refuse':\n",
  "            elif name == 'marks':\n                labels41.MadeUp.annotations = times(1, raises(OSError), labels41.MadeUp.annotations)\n"
  "            elif name == 'absent':\n                flag, ready = Path(args['note']).with_name('was_absent'), labels41.MadeUp.ready\n\n"
  "                def missing(self, flag=flag, ready=ready):\n                    if not flag.exists():\n                        flag.touch()\n"
  "                        store41.need(False, 'label_source_absent')\n                    return ready(self)\n                labels41.MadeUp.ready = missing\n"
  "            elif name == 'die':\n                subprocess.run = lambda *a, **k: os._exit(9)\n"
  "            elif name == 'root_records':\n                import common41\n                root, line, inner_begin = Path(doc['root']), common41.line, store41.Sink.begin_exclusive\n\n"
  "                def full(self, seed, arm, root=root, inner_begin=inner_begin):\n                    if self.folder.is_relative_to(root) and arm not in ('F', 'C'):\n                        raise OSError(28, 'made-up')\n"
  "                    return inner_begin(self, seed, arm)\n\n"
  "                def lines(path, root=root, line=line):\n                    right = line(path)\n                    return right if not Path(path).is_relative_to(root) else (\n"
  "                        lambda event: right(event) if event.get('arm') in ('F', 'C') else raises(OSError)())\n"
  "                store41.Sink.begin_exclusive, common41.line = full, lines\n"
  "            elif name == 'refuse':\n"))
edit('rehearsal/run41.py',
 ("here.mkdir()\n", "here.mkdir(mode=0o700)\n", 5), ("    home.mkdir()\n", "    home.mkdir(mode=0o700)\n"),
 ("    'archive': (", "    # what the reviews found: 06 dies with all records sealed, 07 gets no annotations at first, 08 has a full disk below the root and a spare one\n"
  "    'review': ('ppp', {'seed_20261006': ['die'], 'seed_20261007': ['marks'], 'seed_20261008': ['root_records']}, {'20261007': ['stage']}, 9,\n"
  "               [0, 0, 0], [0, 1, 0], [1, 1, 3], (0, 2)),\n"
  "    # the label file of 06 is not there at the first start; then the release ends while 06 waits for a person\n"
  "    'expires': ('ppp', {'seed_20261006': ['absent', 'refuse:1']}, {'20261006': ['late+check']}, 10, [0, 0, 0], [1, 0, 0], [1, 1, 1], (0, 2)),\n"
  "    'archive': ("),
 ("SCENARIOS = {\n", "TWICE = {'review': ('seed_20261006', 'handed, closed from the sealed records'), 'expires': ('seed_20261006', None)}   # the same line is given again\nSCENARIOS = {\n"),
 ("def play(root, p, orders):\n", "def play(root, p, orders, ends=0):\n"),
 ("            if action.startswith('wrong+'):\n",
  "            if action.startswith('late+'):\n                action = action[5:]\n                time.sleep(max(0, ends / 1e9 - time.time() + 1))\n                print('       the release has ended, order given', flush=True)\n"
  "            if action.startswith('wrong+'):\n"),
 ("    hooks = HERE / 'hooks41.py'\n    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run=name, rehearsal=dict(\n",
  "    hooks, more, ends = HERE / 'hooks41.py', {}, time.time_ns() + (100 if name == 'expires' else 172800) * 10 ** 9\n"
  "    if name == 'review':\n        (here / 'spare').mkdir(mode=0o700)\n        more = dict(spare_root=str(here / 'spare'))\n"
  "    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run=name, expires_ns=ends, **more, rehearsal=dict(\n"),
 ("    code, said, err, _ = play(root, entry(release, sha, 'all'), orders)\n",
  "    code, said, err, _ = play(root, entry(release, sha, 'all'), orders, ends)\n"
  "    if name in TWICE:\n        a = root / 'admin'\n        check('first exit; access and hand-over then', (code, (a / 'ACCESS_20261006.jsonl').exists(), (a / 'HANDED_20261006.json').exists()), (rc, name == 'review', False))\n"
  "        code, said, err, _ = play(root, entry(release, sha, 'all'), orders, ends)\n        rc = 0\n        x = J(a / 'HANDED_20261006.json')['closed']\n"
  "        check('how 06 was closed', x.startswith('from the sealed'), name == 'review')\n"
  "        check('the release had ended before 07 began', J(a / 'START_20261007_01.json')['at'] > time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(ends / 1e9)), name == 'expires')\n"))
print('ok')
