"""r2 (supersedes make_payload_cl612.py, which stays with its record packages_01): one change, the revision folder is entry_rev11_cl612_r3/src
(revision r3, after the review records/review_01).  Read 'r2' for 'r3' where the text below names the revision folder.

CL612 section 3.3: the payload builder for v3 and the new M_Y, through the registered builder unchanged.

Loads launch/make_payload_cl417.py (d7775971..., checked here) as a module and calls its own main() with the given arguments; the only
thing changed is where the entry files come from:
  --entry revision   the formal runs (v3, M_Y): base.SRC['rev11'] is pointed at entry_rev11_cl612_r2/src for this process.  That folder must
                     hold the 13 entry files, 12 byte-identical to cl117_port_entry/rev11/src and train_entry.py equal to --train-entry-sha256.
                     entry_config.py is one of the 12, so base.entry_template('rev11') gives the same template.
  --entry rev11      M_Y's start checks b2/b3 (--smoke): the registered rev11 files, unrevised (SUPPLEMENT_01_TO_CL612 item 6).
A formal build with rev11, or a smoke build with the revision, is refused.  The payload label 'entry_revision' stays 'rev11', because the
registered job accepts only rev11 or rev12 (job_formal_local.py:824-831); the revision is identified by common.entry_code_sha256.
Everything else (job, template, placement, rules) is the registered builder's.  Writes only under --out-root (new folders).

usage: python -I -B make_payload_cl612.py --entry {revision|rev11} [--train-entry-sha256 SHA] <make_payload_cl417.py arguments>"""
import hashlib, importlib.util, os, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
MP = C + 'launch/make_payload_cl417.py'
MP_SHA = 'd7775971ce0aca338cf1967871f3cf506459abd143103f28e9bcc197f4fd485e'
REVISION = C + 'entry_rev11_cl612_r3/src'  # r2
sha = lambda b: hashlib.sha256(b).hexdigest()


def take(argv, flag, has_value=True):
    if flag not in argv:
        return None
    i = argv.index(flag)
    value = argv[i + 1] if has_value else True
    del argv[i:i + (2 if has_value else 1)]
    return value


argv = list(sys.argv[1:])
entry = take(argv, '--entry')
train_sha = take(argv, '--train-entry-sha256')
smoke = '--smoke' in argv
if entry not in ('revision', 'rev11'):
    sys.exit('STOP: --entry revision|rev11 is required')
if smoke and entry != 'rev11':
    sys.exit('STOP: the start checks run the unrevised entry (SUPPLEMENT_01_TO_CL612 item 6)')
if not smoke and entry != 'revision':
    sys.exit('STOP: the formal runs go through the revision (CL612 section 1.1)')
with open(MP, 'rb') as f:
    if sha(f.read()) != MP_SHA:
        sys.exit('STOP: %s is not %s' % (MP, MP_SHA))
spec = importlib.util.spec_from_file_location('make_payload_cl417', MP)
mp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mp)
rev11 = mp.base.SRC['rev11']
if entry == 'revision':
    for name in mp.base.ENTRY_FILES:
        a = open(os.path.join(rev11, name), 'rb').read()
        b = open(os.path.join(REVISION, name), 'rb').read()
        if name == 'train_entry.py':
            if sha(b) != train_sha:
                sys.exit('STOP: revision train_entry.py is %s, not %s' % (sha(b), train_sha))
            print('ENTRY revision train_entry.py %s (rev11 %s)' % (sha(b), sha(a)))
        elif a != b:
            sys.exit('STOP: revision %s differs from rev11' % name)
    mp.base.SRC['rev11'] = REVISION
else:
    print('ENTRY rev11 (unrevised) from %s' % rev11)
sys.exit(mp.main(argv))
