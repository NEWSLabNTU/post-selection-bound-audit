"""PC only. Research 11, HP07-a05. Derive projection_vault.py from research 10's draft vault.py.

The draft (Codec, Stage, Restore) is kept byte for byte; one class is appended:
Quiet, the fail-open holder asked for by the owner on 2026-12-19 ("a failed save must
not stop this run"). No other change.

usage: python -I -B derive_vault_01.py <T5>
"""
import hashlib
import sys
from pathlib import Path

T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
src = (T / 'cl1329_keyan10/recovery29/vault.py').read_bytes()
assert H(src).startswith('b192238d'), H(src)
assert b'\r' not in src and src.endswith(b'\n')

QUIET = '''

class Quiet:
    """HP07-a05 fail-open holder (research 11). The run owns one instance in the parent.
    The first failure of any step ends the save for this run: one small marker is left in
    the run domain (step name and builtin exception class only), nothing is raised, and no
    later step writes. Only Exception is absorbed. A forked child calls leave() at once."""
    def __init__(self,fd,identity):
        self.fd=fd;self.vfd=None;self.stage=None;self.state='open';self.receipt=None
        try:
            from cl1306_keyan10.auto.core.identity import DigestList
            os.mkdir('projection',0o700,dir_fd=fd)
            os.fsync(fd)
            self.vfd=os.open('projection',os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=fd)
            self.stage=Stage(self.vfd,Codec(DigestList),identity)
        except Exception as exc:self._held('open',exc)
    def _held(self,step,exc):
        self.state='held';self.stage=None
        try:
            category=type(exc).__name__ if type(exc).__module__=='builtins' else 'other'
            b=wire([VERSION,step,category])
            f=os.open('projection.held',os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o400,dir_fd=self.fd)
            try:
                os.write(f,b);os.fsync(f)
            finally:os.close(f)
        except Exception:pass
        self.drop()
    def drop(self):
        v,self.vfd=self.vfd,None
        if v is not None:
            try:os.close(v)
            except OSError:pass
    def leave(self):
        self.state='left';self.stage=None
        self.drop()
    def shared(self,triple,windows):
        if self.state!='open':return
        try:self.stage.shared(triple,windows)
        except Exception as exc:self._held('shared',exc)
    def seed(self,seed,pack,checks):
        if self.state!='open':return
        try:self.stage.seed(seed,pack,checks)
        except Exception as exc:self._held('seed%d'%(SEEDS.index(seed)+1) if seed in SEEDS else 'seed',exc)
    def confirm(self,history,closed):
        if self.state!='open':return None
        try:
            self.receipt=self.stage.confirm(history,closed)
            self.state='sealed'
        except Exception as exc:self._held('confirm',exc)
        self.drop()
        return self.receipt
'''
out = src.decode('utf-8') + '\n' + QUIET.lstrip('\n')
assert out.startswith(src.decode('utf-8'))
compile(out, 'projection_vault.py', 'exec')
with (D / 'projection_vault.py').open('x', newline='', encoding='utf-8') as f:
    f.write(out)
print('vault.py', H(src), len(src))
print('projection_vault.py', H(out.encode('utf-8')), len(out.encode('utf-8')))
