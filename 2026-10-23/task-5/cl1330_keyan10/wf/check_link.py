"""Test only linking to a previous non-invocation, using an unrelated temporary mock ledger."""
import sys,tempfile
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
from continuation import *
def main():
    with tempfile.TemporaryDirectory() as tmp:
        root=P(tmp).resolve()
        old=root/name(20261006)
        old.mkdir()
        j.ROOT=root
        j.signal=lambda:None
        j.LOG=root/'synthetic.md'
        prefix='## 17 test\n'.encode()
        put(j.LOG,prefix)
        j.incumbent=lambda:dict(afterLen=len(prefix),afterSha256=H(prefix),afterLast=17)
        pre=put(old/'pre',b'mock prior')
        orig=put(old/'ticket',enc(dict(attempt=old.name,prelog_sha=pre)))
        for e in ('pre','outcome'):j.append(20261006,e,pre,H(b'x'),'fixture')
        saved=j.LOG.read_bytes()
        terminal=put(old/'hold_terminal',enc(dict(ticket_sha=orig,state='NOT_INVOKED',pid=None)))
        try:predecessor(j.incumbent,old,orig,terminal)
        except FileNotFoundError:pass
        else:raise ValueError('missing old HOLD')
        put(old/'HOLD',enc(dict(status='HOLD',attempt=old.name,fit='NOT_INVOKED',original_ticket=orig,
            terminal=terminal,reuse=False,fit_starts=0,accesses=0,unknown_accesses=0)))
        try:predecessor(j.incumbent,old,H(b'wrong'),terminal)
        except ValueError:pass
        else:raise ValueError('mismatch')
        link(root,orig,terminal,H(b'fixture approval'))
        j.ROOT.mkdir()
        need(j.ROOT!=root)
        j.inspect_only(20261006,'pre')
        fresh=prepare(j.ROOT,20261006,H(b'test review'),b'fixture',j.append,1711111000*NSX)
        d=Desk(j.ROOT,20261006)
        need(d.ident['ticket_sha']==H(fresh)!=orig and H((old/'ticket').read_bytes())==orig)
        need(j.LOG.read_bytes().startswith(saved) and b'adm02' in j.LOG.read_bytes()[len(saved):])
        try:prior(j.ROOT,20261007,H(b'test review'))
        except FileNotFoundError:pass
        else:raise ValueError('premature 07')
        print('Fixture PASS. No old HOLD, wrong ticket and premature 07 blocked. Linked reservation in new administrative namespace. Original prefix unchanged.')
if __name__=='__main__':main()
