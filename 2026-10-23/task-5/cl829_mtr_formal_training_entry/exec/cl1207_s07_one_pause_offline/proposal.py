"""Generate review-only unified differences against the two sealed sources."""
import difflib
from pathlib import Path
from handoff import BASIS, CHILD, PARENT, CONFIG, digest, require
here=Path(__file__).resolve().parent
base=here.parent/'mtr0708_autoresume_20261212'
sources={'tools/derive_resume.py':'decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e',
         'entry_resume/mtr_runtime.py':'79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a'}
diff=[]
for path,expected in sources.items():
    raw=(base/path).read_bytes()
    require(digest(raw)==expected,path)
    old=raw.decode()
    if path.startswith('tools'):
        new=old.replace("'有证据的基础设施中断'",repr(BASIS))
        new=new.replace("BASIS not in original['approved_restart_bases']",
            f"failed != {PARENT!r} or new != {CHILD!r} or prior['attempt_ids'] != [failed] or order['parent_config']['sha256'] != {CONFIG!r} or order['cause'] != BASIS or sha(path) != APPROVED_ORDER_SHA")
        new=new.replace('def sha(path):','APPROVED_ORDER_SHA = None  # unsigned, refuse all orders\n\ndef sha(path):')
    else:
        guard=f"""
        # A separate signed order is pinned only in a future reviewed build.
        approved_order_sha = None
        evidence = reason['evidence']
        order = json.loads(bound(evidence['order']).read_bytes())
        if (approved_order_sha is None or evidence['order']['sha256'] != approved_order_sha
                or order['cause'] != {BASIS!r} or order['attempt'] != 2 or order['failed_attempt'] != 1
                or order['parent_config']['sha256'] != {CONFIG!r}
                or evidence['failed_attempt'] != {PARENT!r} or values['run_identity'] != {CHILD!r}
                or registration['attempt_ids'] != [{PARENT!r}, {CHILD!r}]
                or evidence['origin'] != order['origin'] or evidence['stop'] != order['evidence']
                or evidence['archive'] != order['archive'] or values['seed'] != 20261007):
            raise ValueError('CL1207 order not bound')
"""
        new=old.replace("        if (reason['identity']",guard+"        if (reason['identity']")
        new=new.replace("reason['basis'] not in registration['approved_restart_bases']",f"reason['basis'] != {BASIS!r}")
    require(new!=old and 'approved_order_sha' in new.lower(),path)
    compile(new,path,'exec')
    diff.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'original/'+path,'review/'+path))
with (here/'exception.diff').open('x',encoding='utf8',newline='') as f:
    f.writelines(diff)
print('Two bound originals, proposed sources parse. Order pin deliberately absent.')
