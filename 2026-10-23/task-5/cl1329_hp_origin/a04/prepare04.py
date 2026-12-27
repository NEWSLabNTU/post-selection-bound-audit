from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parent/'a03'
s=(A/'authority03.py').read_text()
s=s[:s.index('owner=')].replace("A=D.parent/'a02'","A=D.parent/'a03'")+"""owner=check(J/'a04/OWNER.txt','991d8671a299e1e1d0a03f401bf7e345974ff99fd41930f84a95004d946d8ada')
priority=check(J/'a04/PRIORITY.txt','e3bb6ddf80112d2e70c24d79c10854616808652fa5e2a5ea7943845faff2aaef')
ruling=check(J/'HP07_A03_DIAGNOSIS29_r4.md','05b5461ea03e77c19e94e57bfa2b7239bd95e9930611972792b6fd3f5b2408b6')
z=T/'cl131_post_seed2_tools/phase_b/ssh_log'
count=z/'9861_10.4.42.241/stdout.txt'
failure=check(count,'d0398d02d12951516e60a25f0c583ea8608729d283b5cbfb89c6ed885a987abe')
x=json.loads(count.read_bytes())
assert x['complete_pairs'] and x['invalid']==0 and x['counts']==dict(START=1,CONSUME=24104,OK=24104,STOP=0,CLOSED=0)
back=z/'9862_10.4.42.241/stdout.txt'
hb=check(back,'27bfd9ec36871867331cd8f060bc64a4d9b0bcd718802da18d053769ea4585cc')
_,order,slot,p,a=back.read_text().splitlines()[1].split()
assert order==slot and 'home_lock_count 0' in back.read_text()
previous=check(A/'lock_chain03.json','a085199da438f78553417e5d9bc4af5a0aadb891a2cf0d08e63fcbee35cae8fa')
locks=json.loads((A/'lock_chain03.json').read_bytes())
assert locks['prior']['HP07-a02']['counts']==x['counts']
locks['prior']['HP07-a03']=dict(P=p,PA=a,slot=slot,receipt=hb,failure=failure,approval=locks['approval'],terms=locks['terms'],**{k:x[k] for k in ('journal_sha','head_sha','tail_sha','counts','plan')})
locks['prior_receipts'].update({'9861':failure,'9862':hb})
locks.update(run='HP07-a04',order=None,previous=previous,approval=owner,terms=ruling,priority=priority,status='CONDITIONAL_APPROVAL_NO_ORDER',limits=dict(H_already_each=2,H_this_run_each=1,H_total_each=3,weights_already_each=0,weights_total_each=1))
check(D/'bindings.json','0327a96a6a67e79e336a54c8833dd39ba43b9d6bb98babf97514459aa5a282c6')
"""+s[s.index("pins=json.loads"):].replace("a03","a04").replace("a02","a03").replace("lock_chain03","lock_chain04").replace("a01 and a03","a01, a02 and a03").replace("Maximum two H reads","Maximum three H reads").replace("all three runs","all four runs").replace("a03 reached bound and first.fd but failed before cpu.closed, cause unresolved.","a03 child1 and child2 failed the historical anchor check. Scoped child regression only, pinned OpenBLAS 4 then 1.").replace("a03 all 24104","a02 and a03 each all 24104").replace("No known source conflict.","Historical anchor mismatch unresolved on actual inputs.").replace("Retain a01, a02 and a03 locks and continuous exclusion through","Retain a01, a02 and a03 locks. No preemption. On accepted allocation maintain exclusion through")
with (D/'authority04.py').open('x',newline='') as f:f.write(s)
s=(A/'pack03.py').read_text().replace('a03','a04').replace('a02','a03').replace('install03','install04').replace('c56f9aa4545049d1936de49634dc053da1f90db2733b7486a7c5172b7b77bedf','67caa4a0f5cf95b4bd426c15bab0459e03794a97afd8c7630348b30786b7bf0a').replace('78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0','0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280')
with (D/'pack04.py').open('x',newline='') as f:f.write(s)
