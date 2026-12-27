"""First read of MTR WOMD: the release of one run, checked before anything else happens. It issues nothing. In real mode the only label
source it accepts is the one of the Wayformer first read, at its places and with its digests (ATTACHED, the_first_read); a real release that is
right in everything passes, and the read can then be started.
check() guarantees, for the document whose digest was given from outside:
  - canonical JSON with exactly the keys below, nothing null, empty or left to be filled, every digest a digest
  - host, user, interpreter with its versions, attempt, seeds, counts, code folder: those of the running process and of this read
  - now lies in the period of validity, until the first label of the run is opened. A run that has begun is carried to its end: the
    release was valid when it began, and a new one could only read the first seed again
  - every file it names with a digest is there and has that digest; all are looked for before the first is read; so are the folders
  - the files below code_root are exactly the manifest, each with its digest; a __pycache__ or an empty folder too many refuses
  - the registration page names the digests of projection39.py and endpoint40.py that the manifest has; the signature names the page
  - the paragraph on the order comparison, the five conditions and the disclosures are word for word those kept here; every
    ledger but 07 C, which the disclosures name, has the digest of its READBACK.json
  - labels.kind 'none' makes it the release of the label-free pass alone: another kind, none of the signed pages (they need not exist yet), no
    label source, and the places that may not be opened; parent41 takes only 'check' and 'prelabel' with it. It has its own root
  - a made-up release keeps its data, ledgers, tables and folders below rehearsal.root, links resolved, and the names of its label
    files too, by the names alone; its tables and labels say made-up
It does not guarantee: anything about the label files, which are not opened, hashed or looked for, only their entry is read; what the
signed pages say, who wrote the signature, or whether the science lock is lifted by the document named; the contents of the ledgers and
tables behind the digests (ledger41 checks them) and whether every shard is there; that a ledger's 'receipt' or 'closed' is the digest of
its acceptance and not another one: no step compares them with anything, so whoever writes the release compares them by hand; owner and
rights of files other than the release;
with rehearsal.files "generated", that the made-up input files exist: their module makes them and answers for their digests.
Refusals are store41.Refused(word). Usage: python release41.py template    prints the document of a real release with its open fields
marked. It is refused as long as one mark is left."""
import math
import os
import platform
import re
import sys
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace

from store41 import POSIX, digest, need, private, read_json, sha, wire

SEEDS = (20261006, 20261007, 20261008)
HOST, UID, COUNTS = 'newslab-server-241', 1000090, [5858, 3150786, 148468]
OPEN = 'TO_BE_FILLED'
MARK = re.compile('TO_BE_FILLED|TBD|<[^<>]*>|待填|待签')
FIXED = dict(cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows')      # by the owner, dispatch CL1341 section 1
BOUND = ('projection39.py', 'endpoint40.py')                             # the two programs the registration page binds
ARMS = dict(F='receipt', C='receipt', O='closed', O_CERT='closed')
LEDGER = {'HEADER.json', 'RUN_IDENTITY.json', 'LEDGER.jsonl'}
NO_READBACK = ('20261007', 'C')                                          # the only ledger without one, as DISCLOSURES says
PLAIN = re.compile('[A-Za-z0-9][A-Za-z0-9._-]*')
# RULING_CL1177, line 31: the order comparison, as the owner decided it on 2026-12-13 at 23:34.
ORDER_CONTROL = ('顺序对照按双算处理，由负责人于 2026-12-13 23:34 定。登记附录只规定了顺序对照怎么算，没有写它属不属于双算的范围；这一归类是'
                 '在 MTR WOMD 的任何评估标签读取之前补定的，照此披露。正式账本的顺序动作给出登记读数。单动作证书账本的同一批动作，只用正式一支已经定'
                 '下的选择和样本重算，作成对的敏感性，不重新拟合，不改正式结论。两支在同一次读取里完成，先正式、后证书，回执分开。')
# Delivery c29eb015, section three: the five conditions for the parent process.
CONDITIONS = ['1. 父进程在 `unfinished(out)` 返回空之前，不能结束这一颗的进程。它列出还没存好的记录和报错的分析。',
              '2. 它不为空时，父进程在一个新的私有文件夹上调用 `finish()`。写盘失败只需补写；标签流里报错的那一项，要把 F、C 的解码输入再'
              '打开一遍，这一步不碰标签。再打开的必须是原来那一份，不是就拒绝，原状不变。这时内存约多用 220 MB，是估算，没有实测。补不成的仍留在名单'
              '里，等人处理 [C05]。',
              '3. 结束这一颗的进程之前，先跑 `check_records42.py`。退出码 0 是全收；3 是 F 可收、C 没到；1 是有东西不对'
              '，并逐条写明。',
              '4. 合并之后要调用 `beside()`，并把有 C 的种子告诉写盘程序（`offered`）。漏了哪一样，主表都不受影响，验收不过 [C'
              '12]。合并后跑 `check_extra42.py`：0 和 2 是全收，2 表示有些值按规则留空（小格、过门不足两颗，或那条带没有定义）'
              '；3 是 F 全对、某一颗没有 C；1 是有东西不对，并逐条写明。',
              '5. 第二次打开 F、C 要用同一个读取函数，因为补算前要逐位核对。抽样矩阵按行连续存放，验收和合并用同一个解释器；不然求和次序不同，末位可'
              '能不同，逐字节的验收就不过。']
DISCLOSURES = {'20261007': {'exception': '07B', 'C_exit': 1, 'C_original_readback': False}, '20261008': {'exception': '08B', 'original_exit': 1, 'original_failure_mark': True}}
KEYS = {'kind', 'version', 'mode', 'status', 'run', 'attempt', 'host', 'uid', 'interpreter', 'valid_from_ns', 'expires_ns', 'root', 'spare_root',
        'seeds', 'counts', 'code_root', 'code', 'registration', 'science_lock', 'owner_ruling', 'access_log', 'order_control', 'conditions',
        'disclosures', 'science', 'inputs', 'ledgers', 'tables', 'labels', 'poll_seconds'}
PAIR = {'path', 'sha256'}
SIGNED = {'registration', 'science_lock', 'owner_ruling', 'access_log'}  # what the release of a label-free pass does not have
LABEL_PLACES = ('/mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord', '/mnt/evo/thsxw/womd_eval/formal_v1/converted')

same = lambda a, b: wire(a) == wire(b)                                   # 1, 1.0 and true are three things
number = lambda x: type(x) in (int, float) and math.isfinite(x)
text = lambda x: type(x) is str and x.strip() != ''


def keys(x, names, category):
    need(type(x) is dict and set(x) == set(names), category)


def filled(x, at=()):
    """No mark, nothing null or empty, and a digest wherever a key says so. Inside rehearsal.args a thing may be empty."""
    free = at[:2] == ('rehearsal', 'args')
    if type(x) is dict:
        need(x or free, 'empty')
        for k, v in x.items():
            need(not MARK.search(k), 'open_field')
            filled(v, at + (k,))
    elif type(x) is list:
        need(x or free, 'empty')
        for v in x:
            filled(v, at + ('[]',))
    else:
        need(x is not None, 'null')
        if type(x) is str:
            need(not MARK.search(x), 'open_field')
            need(x.strip() or free, 'empty')
        if at[-1:] and not free and (at[-1] == 'sha256' or at[-1].endswith('_sha256') or at[-2:-1] == ('pins',) or at[:1] == ('code',)):
            need(digest(x), 'no_digest')


def absolute(p):
    need(text(p) and Path(p).is_absolute() and '..' not in Path(p).parts, 'path_form')
    return Path(p)


class Files:
    """What the document names: collected first, then all looked for, and only then read."""

    def __init__(self):
        self.files, self.folders = [], []

    def pair(self, x):
        keys(x, PAIR, 'pair_keys')
        self.files.append((absolute(x['path']), x['sha256']))

    def present(self):
        for p, _ in self.files:
            need(there(p) and p.is_file(), 'file_absent')
        for p in self.folders:
            need(there(p) and p.is_dir(), 'folder_absent')

    def equal(self):
        for p, pin in self.files:
            need(pin is None or hashed(p) == pin, 'file_digest')


def there(p):
    """It exists and is reached by its own name, through no link."""
    try:
        return p.resolve(strict=True) == p
    except OSError:
        return False


def hashed(path):
    d = sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            d.update(b)
    return d.hexdigest()


def tree(root):
    """Relative names of all files below root. A link, a __pycache__ or a folder without a file refuses."""
    files, folders = set(), set()

    def fault(e):
        raise e
    for at, inner, names in os.walk(root, onerror=fault):
        for k in inner + names:
            p = Path(at) / k
            need(there(p) and k != '__pycache__', 'code_files')
            (files if k in names else folders).add(p.relative_to(root).as_posix())
    need(folders == {d.as_posix() for f in files for d in Path(f).parents} - {'.'}, 'code_files')
    return files


def manifest(root):
    """For whoever writes a release: relative name -> digest of the code folder as it is."""
    root = Path(root).resolve(strict=True)
    return {k: hashed(root / k) for k in sorted(tree(root))}


def data(d, real, files):
    """Inputs, ledgers, tables: exact keys. Returns every path in them."""
    x = d['inputs']
    keys(x, ('input', 'selection', 'stage', 'npz_root'), 'inputs')
    for k in ('input', 'selection', 'stage'):
        files.pair(x[k])
    files.folders.append(absolute(x['npz_root']))
    keys(d['ledgers'], map(str, SEEDS), 'ledgers')
    keys(d['tables'], map(str, SEEDS), 'tables')
    for s in map(str, SEEDS):
        a = d['ledgers'][s]
        keys(a, ('checkpoint_sha256', *ARMS), 'ledgers')
        for arm, receipt in ARMS.items():
            keys(a[arm], ('root', 'pins', receipt), 'ledgers')
            root, pins = absolute(a[arm]['root']), a[arm]['pins']
            files.folders.append(root)
            need(digest(a[arm][receipt]), 'no_digest')
            need(type(pins) is dict and LEDGER <= set(pins) and all(PLAIN.fullmatch(k) for k in pins), 'pins')
            need(('READBACK.json' in pins) == ((s, arm) != NO_READBACK), 'readback')
            files.files += [(root / k, pin) for k, pin in pins.items()]
        t = d['tables'][s]
        if real:
            keys(t, ('origins', 'closed', 'files', 'fit'), 'tables')
            files.pair(t['origins'])
            for k in ('closed', 'files', 'fit'):                         # each digest stands in the file before it
                keys(t[k], ('path',), 'tables')
                files.files.append((absolute(t[k]['path']), None))
        else:
            keys(t, ('fit', 'kind'), 'tables')
            need(t['kind'] == 'made-up', 'tables')
            files.pair(t['fit'])
    return [p for p, _ in files.files] + files.folders


def label_entry(x):
    """The form of a made-up entry; its paths, never looked at."""
    keys(x, ('kind', 'seeds'), 'labels')
    keys(x['seeds'], map(str, SEEDS), 'labels')
    out = []
    for a in x['seeds'].values():
        keys(a, ('truth', 'annotations'), 'labels')
        for v in a.values():
            keys(v, PAIR, 'pair_keys')
            out.append(absolute(v['path']))
    return out


def converted_entry(x):
    """The form of labels41.Converted's entry, one for the three seeds; its paths, never looked at."""
    keys(x, ('kind', 'converted_root', *FIRST_READ), 'labels')
    for k in FIRST_READ:
        keys(x[k], PAIR, 'pair_keys')
    return [absolute(x['converted_root']), *(absolute(x[k]['path']) for k in FIRST_READ)]


FIRST_READ = dict(                                                       # what the Wayformer first read opened
    bindings='6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588', annotations='d093def887f4a9813ce99c6b21e2ce30a4eedaab6ee50360077c9e8baec6065c',
    proto='fd2617b038c98cc35efff070d9aaae746831758e7f92d2d58947ddc05a7ac843')
PLACES = dict(converted_root=LABEL_PLACES[1], annotations=LABEL_PLACES[0], bindings='/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json',
              proto='/home/thsxw/cl131/cl196_womd_stage0/compiled_proto/causal_labels_pb2.py')
ENTRY = {'made-up': label_entry, 'womd-converted': converted_entry}      # what a rehearsal may name


def the_first_read(x):
    """A real release: the files of the Wayformer first read at their places, and nothing else."""
    converted_entry(x)
    need(all(x[k]['sha256'] == v for k, v in FIRST_READ.items()) and x['converted_root'] == PLACES['converted_root'] and all(x[k]['path'] == PLACES[k] for k in FIRST_READ), 'labels')


ATTACHED = {'womd-converted': the_first_read}                            # kind of a real label source -> check of its entry


def check(path, expected, *, now_ns, code_root, host, uid, interpreter):
    """host, uid (0 on Windows) and interpreter (its path) are those of the running process; the versions are read here."""
    need(digest(expected), 'no_digest')
    d = read_json(Path(path), expected)
    need(type(d) is dict and d.get('mode') in ('real', 'made-up'), 'mode')
    real = d['mode'] == 'real'
    free = type(d.get('labels')) is dict and d['labels'].get('kind') == 'none'
    keys(d, (KEYS if real else KEYS | {'rehearsal'}) - (SIGNED if free else set()), 'keys')
    filled(d)
    need(same([d['kind'], d['version']], ['MTR_WOMD_LABEL_FREE_PASS' if free else 'MTR_WOMD_FIRST_READ', 1]), 'kind')
    need(d['status'] == 'ACTIVE_ONCE' and same(d['attempt'], 1), 'status')
    need(text(d['run']) and PLAIN.fullmatch(d['run']), 'run')
    need(same(d['seeds'], list(SEEDS)), 'seeds')
    need(type(d['valid_from_ns']) is type(d['expires_ns']) is int and 0 < d['valid_from_ns'] < d['expires_ns'], 'period')
    need(d['host'] == host and same(d['uid'], uid), 'host')
    need(type(d['counts']) is list and len(d['counts']) == 3 and all(type(x) is int and x >= 0 for x in d['counts']), 'counts')
    if real:
        need(POSIX and d['host'] == HOST and d['uid'] == UID, 'host')
        need(d['counts'] == COUNTS, 'counts')
    keys(d['interpreter'], ('path', 'sha256', 'python', 'numpy'), 'interpreter')
    need([d['interpreter'][k] for k in ('path', 'python', 'numpy')] == [str(interpreter), *versions()], 'interpreter')
    need(same(d['order_control'], ORDER_CONTROL), 'order_control')
    need(same(d['conditions'], CONDITIONS), 'conditions')
    need(same(d['disclosures'], DISCLOSURES), 'disclosures')
    x = d['science']
    keys(x, ('tolerance', 'cv_rule', 'annotation_absent'), 'science')
    need(type(x['tolerance']) is list and len(x['tolerance']) == 2 and all(number(v) and v >= 0 for v in x['tolerance']), 'science')
    need(all(x[k] == v for k, v in FIXED.items()), 'science')
    need(number(d['poll_seconds']) and d['poll_seconds'] > 0, 'poll_seconds')
    files, inputs = Files(), Files()
    if not free:
        x = d['access_log']
        keys(x, ('path', 'instruction'), 'access_log')
        need(text(x['path']) and text(x['instruction']), 'access_log')     # it lies on the PC; no program opens it
        x = d['registration']
        keys(x, ('page', 'signature', 'signed_by'), 'registration')
        need(text(x['signed_by']), 'registration')
        for v in (x['page'], x['signature'], d['science_lock'], d['owner_ruling']):
            files.pair(v)
    root, spare = absolute(d['root']), None if d['spare_root'] == 'none' else absolute(d['spare_root'])
    files.folders += [root.parent] + ([spare] if spare else [])
    used = data(d, real, inputs) + [root] + ([spare] if spare else [])
    generated = False
    need(type(d['labels']) is dict and text(d['labels'].get('kind')), 'labels')
    closed = []
    if free:
        keys(d['labels'], ('kind', 'closed'), 'labels')
        need(type(d['labels']['closed']) is list and (not real or set(LABEL_PLACES) <= set(d['labels']['closed'])), 'labels')
        closed = [absolute(x) for x in d['labels']['closed']]
        need(not any(p == x or p.is_relative_to(x) for p in used for x in closed), 'input_below_a_closed_place')
    if not real:
        need(free or d['labels']['kind'] in ENTRY, 'labels')
        r = d['rehearsal']
        keys(r, ('root', 'files', 'module', 'args'), 'rehearsal')
        need(r['files'] in ('disk', 'generated') and type(r['args']) is dict, 'rehearsal')
        generated = r['files'] == 'generated'
        if r['module'] != 'none':
            files.pair(r['module'])
        need(not generated or r['module'] != 'none', 'rehearsal')
        files.folders.append(absolute(r['root']))
        need(all(p != Path(r['root']) and p.is_relative_to(r['root']) for p in used + (closed if free else ENTRY[d['labels']['kind']](d['labels']))), 'outside_rehearsal')
    base, exe = absolute(d['code_root']), absolute(d['interpreter']['path'])
    need(base == Path(code_root), 'code_root')
    files.folders.append(base)

    files.present()
    if not generated:
        inputs.present()
    for p in [root.parent] + ([spare] if spare else []):
        private(p)                                                       # as the start will ask
    need(exe.is_file(), 'file_absent')                                   # in most installations a link to the program itself
    need(tree(base) == set(d['code']), 'code_files')
    if os.path.lexists(root):
        need(there(root) and there(root / 'admin' / 'RELEASE.json') and (root / 'admin' / 'RELEASE.json').is_file(), 'root_in_use')
        need(hashed(root / 'admin' / 'RELEASE.json') == expected, 'root_in_use')
    begun = os.path.lexists(root / 'admin' / ('ACCESS_%d.jsonl' % SEEDS[0]))  # under a root that is this release's own
    need(begun or type(now_ns) is int and d['valid_from_ns'] <= now_ns < d['expires_ns'], 'not_valid_now')

    need(all(hashed(base / k) == pin for k, pin in d['code'].items()), 'code_digest')
    need(hashed(exe) == d['interpreter']['sha256'], 'interpreter')
    files.equal()
    if not generated:
        inputs.equal()
    if not free:
        x = d['registration']
        page, signature = (Path(x[k]['path']).read_bytes() for k in ('page', 'signature'))
        need((sha(page), sha(signature)) == (x['page']['sha256'], x['signature']['sha256']), 'file_digest')
        need(all(k in d['code'] and d['code'][k].encode() in page for k in BOUND), 'registration_page')
        need(x['page']['sha256'].encode() in signature, 'registration_signature')
    if real and not free:                                                # before any seed is read, for all three
        need(d['labels']['kind'] in ATTACHED, 'label_source_not_attached')
        ATTACHED[d['labels']['kind']](d['labels'])
    return SimpleNamespace(doc=d, sha=expected, mode=d['mode'], free=free)


def versions():
    import numpy
    return platform.python_version(), numpy.__version__


def TEMPLATE(free=False):
    pair = lambda: dict(path=OPEN, sha256=OPEN)
    ledger = lambda receipt: {'root': OPEN, 'pins': {k: OPEN for k in sorted(LEDGER | {'READBACK.json'})}, receipt: OPEN}
    d = dict(
        kind='MTR_WOMD_FIRST_READ', version=1, mode='real', status='ACTIVE_ONCE', run=OPEN, attempt=1, host=HOST, uid=UID,
        interpreter=dict(path=OPEN, sha256=OPEN, python=OPEN, numpy=OPEN), valid_from_ns=OPEN, expires_ns=OPEN, root=OPEN, spare_root=OPEN,
        seeds=list(SEEDS), counts=COUNTS, code_root=OPEN, code={OPEN: OPEN}, registration=dict(page=pair(), signature=pair(), signed_by=OPEN),
        science_lock=pair(), owner_ruling=pair(), access_log=dict(path=OPEN, instruction=OPEN), order_control=ORDER_CONTROL,
        conditions=CONDITIONS, disclosures=DISCLOSURES, science=dict(FIXED, tolerance=[OPEN, OPEN]),
        inputs=dict(input=pair(), selection=pair(), stage=pair(), npz_root=OPEN),
        ledgers={str(s): dict({arm: ledger(k) for arm, k in ARMS.items()}, checkpoint_sha256=OPEN) for s in SEEDS},
        tables={str(s): dict(origins=pair(), closed=dict(path=OPEN), files=dict(path=OPEN), fit=dict(path=OPEN)) for s in SEEDS},
        labels=dict(kind=OPEN), poll_seconds=OPEN)
    s, arm = NO_READBACK
    del d['ledgers'][s][arm]['pins']['READBACK.json']
    if free:
        d = {k: v for k, v in d.items() if k not in SIGNED}
        d.update(kind='MTR_WOMD_LABEL_FREE_PASS', labels=dict(kind='none', closed=list(LABEL_PLACES)))
    return d


if __name__ == '__main__':
    if sys.argv[1:] not in (['template'], ['template', 'label-free']):
        sys.exit('usage: release41.py template [label-free]')
    sys.stdout.buffer.write(wire(TEMPLATE(sys.argv[2:] == ['label-free'])))
