"""Local-only administrative link. No dispatch, no clearing of an old attempt."""
import sys
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
from desk import *
REQUEST='34c499fbf3bfa5336becf6a6bb314983358f5d191534ac3e64d5924424998a20'
OLD_APPROVAL='428a7bed16bd8f77ada9466998f320190be66d35ac76af61f66b8d4793a2db9a'
OLD_TICKET='beaf724e665ac630343de273001d6b17b7d8f5e4ebc940c4fe61d1057ca421a8'
OLD_TERMINAL='78b0cbaf1cbee8312180268655391bd61b56342caa37e807f9f1a1f682226dfc'
def predecessor(incumbent,old,orig_ticket,terminal):
    z=incumbent()
    need(not (old/'closed').exists() and not (old/'lock').exists())
    t=obj(get(old/'ticket',orig_ticket))
    pre=t['prelog_sha']
    get(old/'pre',pre)
    a=read(old/'HOLD')
    need(a['status']=='HOLD' and a['attempt']==name(20261006)==t['attempt'] and a['fit']=='NOT_INVOKED')
    need(a['original_ticket']==orig_ticket and a['terminal']==terminal and a['reuse'] is False)
    need(a['fit_starts']==a['accesses']==a['unknown_accesses']==0)
    term=obj(get(old/'hold_terminal',terminal))
    need(term['state']=='NOT_INVOKED' and term['ticket_sha']==orig_ticket and term['pid'] is None)
    for ev in ('pre','outcome'):
        r=read(old/(ev+'.verified'))
        need(r==read(old/(ev+'.intent')) and r['event']==ev and r['before']==z['afterSha256'].lower())
        need(r['seed']==20261006 and r['pre']==pre and r['afterLen']>z['afterLen'])
        z=r
    return z
def link(root,original_ticket,terminal,authority):
    # One isolated PC process. All original functions continue to require the same lock and signal.
    need(j.ROOT==root and root.name!='adm02')
    old=root/name(20261006)
    inc,fmt=j.incumbent,j.text
    def previous():return predecessor(inc,old,original_ticket,terminal)
    def note(seed,event,n,pre,h5,outcome):
        kind='06 行政接续 adm02' if seed==20261006 else '首次独立预记，前序含 06 行政接续 adm02'
        extra=(f'{kind}。补充批准 {authority}。引用 06 原票 {original_ticket} 和未调用原证 {terminal}。'
               '原行政中断 1，旧票失败锁继续保留，未重启拟合。\n')
        return fmt(seed,event,n,pre,h5,outcome)+extra.encode()
    previous()
    j.ROOT=root/'adm02'
    j.incumbent=previous
    j.text=note
def actual(authority):
    get(D/'RESUME_WF241.md',REQUEST)
    get(D/'OWNER_ADM02.md',authority)
    get(T/'cl_mainline_wf241_final_20261220/INDEPENDENT_WF241_r3.md',OLD_APPROVAL)
    get(D/'settle06.py','869bfa150dff897156cef37a81fe53ba93e9b2174edd25f1b14edec5486b093c')
    old=j.ROOT/name(20261006)
    t=obj(get(old/'ticket',OLD_TICKET))
    need(t['order_sha']==ORDER and t['approval_sha']==OLD_APPROVAL)
    need(read(old/'HOLD')['evidence']=='067e34c7dc9bc29575f1affb01da0ccb289deb624f21c79cab7da801b766d71f')
    need(all(not (j.ROOT/name(s)).exists() for s in SEEDS[1:]))
    link(j.ROOT,OLD_TICKET,OLD_TERMINAL,authority)
