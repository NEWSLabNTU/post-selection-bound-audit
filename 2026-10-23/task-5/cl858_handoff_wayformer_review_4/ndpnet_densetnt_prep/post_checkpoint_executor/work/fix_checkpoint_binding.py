from pathlib import Path
import difflib
w=Path(__file__).parent
old=(w/'predict_ledger_r2.py').read_text()
new=old.replace('import argparse,gzip,hashlib,json,math,os,sqlite3,sys','import argparse,gzip,hashlib,io,json,math,os,sqlite3,sys')
new=new.replace("checkpoint_hash=sha(args.checkpoint);state=torch.load(args.checkpoint,map_location='cpu',weights_only=False)","checkpoint_bytes=args.checkpoint.read_bytes()\n    checkpoint_hash=hashlib.sha256(checkpoint_bytes).hexdigest()\n    state=torch.load(io.BytesIO(checkpoint_bytes),map_location='cpu',weights_only=False)\n    del checkpoint_bytes")
(w/'predict_ledger_r3.py').write_text(new)
(w/'records/adapter_r3.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='predict_ledger_r2.py',tofile='predict_ledger_r3.py')))
(w/'records/adapter_r3_reason.txt').write_text('Before handback, bind the checkpoint digest and torch loader to one immutable in-memory byte buffer. This avoids a possible atomic replacement of rolling DenseTNT last.pt between separate hash and load calls. No action, model call, score, coordinate or acceptance comparison changes. Re-run the same four-action CPU examples against the same rehearsal checkpoints; compare all output mode arrays, scores and ordered identities to r2.\n')
cmd=(w/'run_ledger.sh').read_text().replace('predict_ledger_r2.py','predict_ledger_r3.py')
(w/'run_ledger_r3.sh').write_text(cmd)
