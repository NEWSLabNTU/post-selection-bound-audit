from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "5330": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "5428": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "5447": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/reader_n.py",
  "79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc"
 ],
 "5455": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "5457": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8800": [
  "cl_mainline_coord_resume_20261226/takeover/DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "8801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ],
 "8827": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "8828": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "8830": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/demand.py",
  "36ba268e2640ee0b9441e2674dd864c0489c0e3ce14852a6abc0ae03b036d421"
 ],
 "8831": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/run_budget.py",
  "77098e407ea46ec1783fa5a4a1031fce0495dc97bb017f9cf33d8a4e32d8454b"
 ],
 "8836": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_FOREGROUND_29K_r2.md",
  "5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf"
 ],
 "8837": [
  "cl_mainline_coord_resume_20261226/takeover/P12_WF_FRONT_29K.md",
  "935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19"
 ],
 "8843": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "8846": [
  "cl1329_keyan11/direct_30e/records/memory_e.txt",
  "816ce4e6d0522e178b8f693ea199d49c73fa44095fba2c27156cfe14252049bc"
 ],
 "8847": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/worker_ab_29k.py",
  "513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a"
 ],
 "8849": [
  "cl1329_keyan11/direct_30e/records/life_e.txt",
  "252604db5871d3a73aa450b8fdf9b44b598a9213c78eebcde97e54e0ecdce4f9"
 ],
 "8870": [
  "cl1329_keyan11/direct_30e/records/detail_e.txt",
  "c0285ad5aadf4a73b751fc1121b39d3d9de7a95a44fe52160a60cec6f4dc0259"
 ],
 "8872": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "8877": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "8883": [
  "cl1329_keyan11/direct_30e/records/terms_e2.txt",
  "d4758656f18dfead182bb09144c2e8fde81e349be61fab5fadeaaf02ad2596f1"
 ],
 "8885": [
  "cl1329_keyan11/direct_30e/records/limits_e.txt",
  "a6950ad956343c7d53fb5530d773e11cfac97bc47ab6bf5af298a6dc6cdeed45"
 ],
 "8908": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py",
  "1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"
 ],
 "8911": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py",
  "00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"
 ],
 "8922": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

# Static arithmetic and comparison with saved ordinary sources, no model or dataset loads.
import re,ast
verified(8800,8801)
part={row.split()[1]:int(row.split()[2]) for row in raw(8870) if row.startswith('component ')}
TYPES=raw(8883)
docs={i:raw(i) for i in (8830,8831,8412,8872,8877,5330,5455,5447,5457,5428,8908,8911,8922,8828,8836,8837,8827,8843,8847)}
def has(i,s):
    ck('bound '+str(i)+' ' +s,any(s in l for l in docs[i]),True)
for i,s in ((8872,'margin=5138993031'),(8877,'TREE=32*GiB'),(8412,'TREE = 32*G'),
            (5330,'LIMIT = 4 << 20'),(5330,"else b''.join(parts)"),
            (5455,'1+2*n+n*L'),(5447,'block=f.read(2933*n)'),(5457,'del proj'),
            (5428,'pri=K.prior_stack('),(8908,'chunk=64'),(8911,'Y[None], y[:, None]'),
            (8922,'Q=1200'),(8828,'freqs.append(c)'),(8836,'--timeout 172800'),(8837,'--timeout 172800'),
            (8843,'Do not persist or export them'),(8847,'retained-awaiting-worker-exit')):has(i,s)
for i in [5424,5457,5443,5447,5455,8832,8833,8828,8829,5428,8922,8927]:
    ck('worker manifest '+str(i),[l.split()[5] for l in TYPES if l.startswith('lock member '+str(i)+' ')],['1'])
for i in [8885,8846,8849]:ck('archived output '+str(i),raw(i)[-1],'exit observed 0 expected 0')
for i in [8827,8872,8877,8412,8836,8837]:
    print('limits ordinary',i,[(k, next((s for s in ('--timeout 172800','timeout=', 'TREE','margin=','parts=','SECONDS=') if s in t),'')) for k,t in enumerate(docs[i],1) if k<260 and any(s in t for s in ('--timeout 172800','timeout=', 'TREE','margin=','parts=','SECONDS='))])
nums={n.targets[0].id:n.value.value for n in ast.parse('\n'.join(docs[8830])).body if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant)}
n,a,r,L=[nums[k] for k in ('WINDOWS','LIVE','ROWS','OUTSIDE')]
g=1<<30
mb=1<<20
p=30*2*8
Rcount=31*L
def show(k,v):
    print('BYTES',k,v,'GiB',round(v/g,9))
def phase(k,v):
    show(k,v)
    show(k+' + held margin',v+margin)
    print('conditional ceil GiB',k,(v+margin+g-1)//g,'room at 20 GiB',20*g-v-margin,'room at 22 GiB',22*g-v-margin)
costs=(part['raw_arrays']+part['wire']+part['manifest'],part['decode']+part['objects'],part['held']+part['draw']+part['schedule'],part['overhead'])
ck('locked four parts',costs,(15449710969,4681310720,6942240000,2*g))
margin=part['margin']
ck('all parts and margin',sum(costs)+margin,32*g)
net=[line.split() for line in raw(8849) if line.startswith('supply bytes GiB ')]
ck('existing sample count',len(net),1)
sample=int(net[0][3])
available=sample-(6+6+8)*g
ck('net vs saved',available,int(net[0][8]))
for name,value in [('sample',sample),('net',available),('original shortage',32*g-available),('remaining after twenty',available-20*g),('shortage at twenty-two',22*g-available),('margin',margin)]:show(name,value)
for name,value in [('3 deltas',3*Rcount*p),('menu1',Rcount*p),('4 full arrays',4*n*p),('3 views',3*n*29*8),('actions',3*r*256),('kept',4*3*a*65536),('schedule',2000*n*8)]:show(name,value)
read=part['raw_arrays']+part['manifest']+costs[1]+part['overhead']
after=part['after_projection']+part['objects']+costs[2]+part['overhead']
all_decoded=after+part['decode']+part['manifest']
all_menu=all_decoded+part['one_menu']
ck('full nonwire scenario',all_menu+part['wire'],sum(costs))
phase('read base before transient',read)
phase('fit/profile allowance after retirement',after)
phase('incl all decode carry',all_decoded)
phase('incl decode and original menu carry',all_menu)
print('at 20 GiB both constraints: read extras <=',20*g-margin-read,'and post extras <=',20*g-margin-after)
print('at sample both constraints: read extras <=',available-margin-read,'and post extras <=',available-margin-after)
print('minimum plan at same margin = margin + max(read + T_read, read + T_basis, after + T_post). T denotes cost not already charged in each phase.')
print('One window: active m=63+31Lw. Prior row, parts, current join: <=3*2933*m logical payload bytes. Transport fragments <=4MiB, not a bound on joined block. In-window conversion, indices, python temporaries, allocation and transport copy costs additional if uncharged.')
print('Inactive m<=63. Total-only loose ceiling Lw', L-(a-1),'active maximum rows based on total alone',63+31*(L-a+1))
print('Necessary scale if spending read-extra budget just on three maximum buffers (a sufficient envelope only for wire, excludes conversion):')
for envelope in [20*g,22*g,available]:
    cap=envelope-margin-read
    print('envelope',envelope,'max Lw for three buffers alone',(cap//(2933*3)-63)//31)
# Driver holds fixed projections while computing common target. These quantities are within the phase allowances if already charged.
for name,value in [('basis noise A B',3*n*p),('basis X',n*29*8),('one full target',n*p),('one live target',a*p),
                   ('25+15 calibration',40*n*p),('two calibrations',80*n*p),('priors and V',6*a*p),
                   ('two caches',2*3*40*a*8),('student projected',a*1200*8),('student gram',a*a*8),
                   ('student triangle plus two int64 vectors',3*a*(a-1)//2*8),('student one feature Gram',1200*1200*8),
                   ('per-profile count references',2000*a*8),('one path per packet seven full four live arrays, test u, common targets across 4 worlds',4*3*5*(7*n+4*a)*p+4*3*a*p+4*n*p)]:
    show(name,value)
print('one teacher broadcast subtraction per window bytes =',40*p,'*(1+31Lw); square/norm, scores, Y, interpreter and library additional. 64 slices priors, not actions.')
print('extra R and profile object sizes, retained backing arrays, allocator and native library costs are estimates. No RSS measurement. Do not change the live lock.')
print('RESULT: PASS')
