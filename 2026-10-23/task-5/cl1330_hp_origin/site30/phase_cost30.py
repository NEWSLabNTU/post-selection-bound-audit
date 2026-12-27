"""Q6 arithmetic only. No imports from the study, no model, samples, station, replay or file reads.
Premises: AC2 on Linux x86-64, 4817 windows, three systems. M per CL1314 historical match only.
Capped values are logical payloads of named items, not bounds on allocator space or RSS.
"""
n,a,s,F=4817,4081,3,30
N=3139908*s
D=20
K=3
ledger_max=41478758
b=128
def show(k,v):print(k,v)
def size(k,v):print(k,v,'B')
q=ledger_max//7233
active=15+14*((q-15)//14)
swaps=active-15
show('historical ledger conditional action bounds general/active/swaps',(q,active,swaps))
menu=N*(F*2*8+1+8)+(N-n*s)*8
size('parent active menu payload',menu)
show('menu arrays, seed row references, table window dictionaries',(n*s*5,n*s,n))
pop=(6*n+n+3*a)*8+n
size('Pop numeric payload upper (rec_day <= n)',pop)
size('A or C g',n)
size('last shard numeric only conditional',active*7233)
size('last plus additional raw shard pair if held as bytes',2*ledger_max)
size('one full (n,30,2) float64',n*480)
size('nine output_k payloads if float64',9*n*480)
size('last dry-run t,c arrays',8*(n+F))
size('fake float64 single (released before read)',n*480)
size('real y logical payload',n*480)
size('float64 seven-arm losses x3',n*s*7*8)
size('valid vector',n)
size('NPZ uncompressed numeric, retention only',n*s*7*8)
size('H5 list plus stacks multiplier of (C*trajectory item bytes + mask item bytes) if uniform',2*n*F)
payload=(1800+6)*4
response=active*s*payload
show('warm action keys pending <= 4 windows',4*active*s)
show('warm per-seed full+partial batches upper',(active+b-1)//b)
size('one warm request reply raw across three seeds',response)
size('one batch of float32 traj+probs',b*payload)
size('warm parent two same-size raw generations + one read concatenation transient',3*response)
size('child previous raw + concat arrays + joined pieces + joined raw + last per-seed tr/pr',4*response+active*payload)
size('write_frame raw plus frame body, excludes JSON and kernel pipe',2*response)
size('warm compare float64 trajectory temporary each',active*1800*8)
size('warm compare two float32 byte strings',2*active*1800*4)
show('build_combo whole seed plus preceding slice references, units of one combo',active+b)
show('greedy priors, donor draws, pchunk',(D+1,D,16))
greedy=16*swaps*F*2*8
size('greedy single diff slab',greedy)
size('two diff slabs on reassignment',2*greedy)
size('greedy single norm grid',greedy//2)
size('greedy unchunked 21 x m scalar output payload if float64',(D+1)*swaps*8)
jobs=2*(D+1)*K
show('descriptive jobs per seed per window, plus random scored locally',(jobs,K))
size('descriptive one reply, before deduplication upper',jobs*s*payload)
show('descriptive window-seed combinations queued before deduplication',4*s*jobs)
show('maximum three-number approx tuples across arms',a*s*(jobs+K))
size('numeric equivalent of approx triples only, no object overhead',a*s*(jobs+K)*3*8)
size('one arm 20 donors converted to 3-column numeric array',a*D*3*8)
# Incremental after read: y and validity, losses, E, J0, h1, hp1, nf, val/add, donor indices and pool.
scores=s*n*((60+4+2*5*K+D)*8+1)
size('description named arrays incremental over y and losses, donor indices assumed 64-bit',scores)
subtotal=menu+pop+n+8*(n+F)+n*480+n+n*s*7*8+scores
size('description subtotal named types only, NOT total or headroom',subtotal)
size('historical room #10121 less named subtotal only',12678458864-subtotal)
# Paired bootstrap only in disclosed A when the sparse-cell gate passes.
B=10000
size('A indices upper over cities',4*B*n)
size('A total plus counts',2*B*3*4*8)
size('A cells payload upper',n*3*4*8)
# A day can have r <= n-d+1 recordings among d total days. Every draw in its city could hit it.
joint=(n+1)**2//4
show('d*(n-d+1) envelope',joint)
size('A picks int32 dimension-only envelope',4*B*joint)
size('A one mat[picks] float64 dimension-only envelope',3*4*8*B*joint)
size('A paired return shape',B*3*4*8)
print('No certified bound for the complete host or accelerator increment. The A shape envelope is not a prediction.')
