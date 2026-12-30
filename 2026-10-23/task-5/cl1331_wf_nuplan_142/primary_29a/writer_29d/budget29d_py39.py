"""P09 29D. Integer payload accounting only. No data readers or execution rights.

Units R,A refer to ONE seed, W to the shared sequence. All stages are
successful-path working sets, not allocated RSS or bounds on the process.
The retained entries describe logical lifetimes. Allocator/GC tails, transient
arrays, metadata, unlisted outputs and the other processes remain separate.
"""
from __future__ import annotations
from dataclasses import dataclass

KINDS = ('primary','prior','forced','bilateral')
STAGES = ('capture_end','handoff','primary','choice','six_done','donor_gather',
          'outcomes','transfer_build','old_draws','calibration','extra_draws',
          'bilateral_reduce','prior','forced','bilateral')
SEEDS = 3
FIXED = 2 * 8 * len(KINDS)      # LengthMeter payload alone
B = 10_000


def natural(x, label, least=0):
    if type(x) is not int or x < least:
        raise ValueError(label)
    return x


def limits(w,a):
    """Only the constraints on A,W and legal menu lengths, not an observed R."""
    natural(w,'window count',1)
    natural(a,'action count',w)
    # With any R, one window contributes 32 non-R rows. Other windows can
    # contribute as few as one. For R=0 every window has 1..32 rows.
    low = 31*((max(0,a-32*w)+30)//31)
    high = max(0,31*((a-w-31)//31))
    if low > high:
        raise ValueError('infeasible totals')
    return low,high


@dataclass(frozen=True)
class Shape:
    windows: int
    actions: int
    replacements: int | None = None
    mask_total: int | None = None
    largest: int | None = None
    largest_r: int | None = None

    def __post_init__(self):
        w,a,r,m = self.windows,self.actions,self.replacements,self.mask_total
        lo,hi = limits(w,a)
        if r is not None and (natural(r,'R')%31 or not lo <= r <= hi):
            raise ValueError('replacement support')
        if m is not None and (natural(m,'masks')%30 or not 30*w <= m <= 30*w*8):
            raise ValueError('mask bytes')
        if self.largest is not None:
            if not (a+w-1)//w <= natural(self.largest,'largest') <= a:
                raise ValueError('largest')
        if self.largest_r is not None:
            u=natural(self.largest_r,'largest R')
            if u%31 or u>hi or r is not None and not u<=r<=w*u:
                raise ValueError('largest R')
            if self.largest is not None and ((u and self.largest!=u+32) or
                                            (not u and self.largest>32)):
                raise ValueError('menu maximum')


def dimensions(rows):
    """Synthetic or trusted counts only: (n_actions, excess, mask itemsize)."""
    w=a=r=m=amax=rmax=0
    for n,l,b in rows:
        natural(n,'actions',1)
        natural(l,'excess')
        if (n!=32+31*l if l else n>32):
            raise ValueError('menu')
        if natural(b,'width',1) not in (1,2,4,8):
            raise ValueError('width')
        w+=1
        a+=n
        r+=31*l
        m+=30*b
        amax=max(amax,n)
        rmax=max(rmax,31*l)
    return Shape(w,a,r,m,amax,rmax)


def capture(shape, *, tp_credited=None, p7_credited=None):
    """Credits count seed-actions already charged once to the SAME resident
    allocations. Views of a larger backing allocation require separate accounting.
    Unknown credits never become assumed savings.
    """
    w,n=shape.windows,SEEDS*shape.actions
    for c in (tp_credited,p7_credited):
        if c is not None and natural(c,'credit')>n:
            raise ValueError('credit')
    out={'trajectory':n*6*30*2*4,'probability':n*6*4,'winner':2*n,
         'metrics':n*3*8,'target':w*30*2*8,'mask':shape.mask_total}
    without_mask=sum(out[k] for k in out if k!='mask')
    total=None if shape.mask_total is None else without_mask+shape.mask_total
    net=None
    if None not in (tp_credited,p7_credited,total):
        net=total-tp_credited*(6*30*2*4+6*4)-p7_credited*24
    return dict(items=out,without_mask=without_mask,total=total,net=net)


def marker_length(kind,n):
    """file29.completion: compact ASCII array of three strings and a length."""
    natural(n,'encoded length',1)
    if kind not in KINDS:
        raise ValueError('slot')
    return 2+3+6+64+len(kind)+64+len(str(n))


def storage(lengths, allocation_unit=None):
    """New writer files only. No directory, preinstalled catalog or prior stores."""
    if tuple(lengths)!=KINDS:
        raise ValueError('body order')
    entries={'attempt':64}
    for k,n in lengths.items():
        entries[k+'.body']=n
        entries[k+'.commit']=marker_length(k,n)
    rounded=None
    if allocation_unit is not None:
        u=natural(allocation_unit,'allocation unit',1)
        rounded=sum(((n+u-1)//u)*u for n in entries.values())
    return dict(files=entries,count=len(entries),logical=sum(entries.values()),rounded=rounded)


def profile(shape, *, lengths=None, signatures=None, ptr=None):
    """Inventory nonoverlapping payloads at named checkpoints, not a global peak.

    D0 = choice signatures, D1 = original supplement signatures, D2 = ONLY
    additional unique signatures. Each D is a sum of day counts. D0 is not live
    with D1. D1 survives to the last private reduction. Support/days unknown
    until the original holder certifies them. M is TOTAL bytes of captured masks.
    """
    w,a,r=shape.windows,shape.actions,shape.replacements
    if lengths is not None:
        storage(lengths)
    if signatures is not None:
        if set(signatures)!={'D0','D1','D2'}:
            raise ValueError('day variables')
        for d in signatures.values():
            natural(d,'sum of days')
    if ptr is not None and natural(ptr,'pointer width') not in (4,8):
        raise ValueError('pointer width')
    values={'A':a,'W':w,'R':r,'M':shape.mask_total,'fixed':1,'ptr':ptr,
            **(signatures or {}),**{'B_'+k:v for k,v in (lengths or {}).items()}}
    parts={}
    def add(label,unit,factor,begin,end):
        quantity=values.get(unit)
        assert label not in parts and STAGES.index(begin)<=STAGES.index(end)
        parts[label]=dict(unit=unit,factor=factor,begin=begin,end=end,
                          bytes=None if quantity is None else quantity*factor)
    def base(label,unit,k):
        add(label,unit,k,'capture_end','bilateral')
    # Unique logical arrays in the retained Capture and the small length meter.
    base('trajectory','A',3*6*30*2*4)
    base('probability','A',3*6*4)
    base('winner','A',3*2)
    base('metrics','A',3*3*8)
    base('target','W',30*2*8)
    base('mask','M',1)
    base('meter','fixed',FIXED)
    # Only element-pointer payloads, no tuple/list headers or spare capacity.
    base('held_entries','ptr',14*w)
    add('before_now','ptr',28*w,'handoff','bilateral')
    add('parent_held','ptr',14*w,'primary','bilateral')
    # Views/aliases in records and means add no second metric or trajectory.
    add('choice_draws','D0',B*4,'choice','choice')
    add('R_calibrated','R',3*8,'six_done','extra_draws')
    add('R_fde','R',3*8,'six_done','extra_draws')
    add('S0_fde','W',3*8,'six_done','extra_draws')
    add('arms','W',3*6*4*8,'six_done','extra_draws')
    # Full gathers of S0 and legal R are alive together in three.from_buffers,
    # not for the lifetime of transfer, day bands, or the final writer.
    add('donor_target','W',30*2*8,'donor_gather','donor_gather')
    add('donor_six','W',3*6*30*2*4,'donor_gather','donor_gather')
    add('donor_top','W',3*2,'donor_gather','donor_gather')
    add('donor_eligible','W',3,'donor_gather','donor_gather')
    add('donor_swaps','R',3*30*2*4,'donor_gather','donor_gather')
    add('observer_true_prime_empty','W',3*(2*8+1),'donor_gather','donor_gather')
    add('donor_original','W',3*(4*8+1),'outcomes','extra_draws')
    add('donor_extra','W',3*(8+3*(8+1+1)),'outcomes','extra_draws')
    add('outcomes','W',3*3*4*8,'outcomes','extra_draws')
    add('native_R_copy','R',3*8,'transfer_build','bilateral_reduce')
    add('gain_and_H','W',(9+3)*8,'transfer_build','bilateral_reduce')
    add('transfer_mask','W',1,'transfer_build','bilateral_reduce')
    add('transfer_parts','W',9*5*8,'transfer_build','transfer_build')
    add('pair_rho','W',3*8,'transfer_build','transfer_build')
    add('acted','W',3,'transfer_build','transfer_build')
    add('old_draws','D1',B*4,'old_draws','bilateral_reduce')
    add('calibrated_H','W',3*8,'calibration','extra_draws')
    add('groups','W',3*2,'calibration','bilateral_reduce')
    add('new_draws','D2',B*4,'extra_draws','extra_draws')
    add('pair_targets','W',30*2*8,'bilateral_reduce','bilateral_reduce')
    for k in KINDS:
        add(k+'_encoded','B_'+k,1,k,k)
        add(k+'_returned','B_'+k,1,k,k)
    snapshots={}
    for j,phase in enumerate(STAGES):
        names=[k for k,v in parts.items() if STAGES.index(v['begin'])<=j<=STAGES.index(v['end'])]
        terms={}
        known=0
        for k in names:
            entry=parts[k]
            if entry['bytes'] is not None:
                known+=entry['bytes']
            else:
                key=entry['unit']
                terms[key]=terms.get(key,0)+entry['factor']
        snapshots[phase]=dict(items=names,known=known,symbols=terms,
            residual=['host_base_excl_counted','service_and_containers','prior_outputs',
                      'release_lag','workspace_'+phase])
    return dict(parts=parts,stages=snapshots,limits=limits(w,a),
                largest_action=shape.largest,largest_R=shape.largest_r,
                storage=None if lengths is None else storage(lengths))


def local_terms(shape, *, days=None, city=None):
    """Selected transient arrays by site. Individual expressions, never summed
    as simultaneous across sites. Not NumPy's internal work or allocator RSS.
    """
    n,r=shape.largest,shape.largest_r
    if days is not None:
        natural(days,'single signature days',1)
    if city is not None and (days is None or natural(city,'city days',1)>days):
        raise ValueError('city support')
    def term(x,k,name):
        return str(k)+'*'+name if x is None else x*k
    return {
        'checkpoint_current':str(14*shape.windows)+'*ptr',
        'six_raw64':term(n,30*2*8,'n_max'),
        'six_selection32':term(n,30*2*4,'n_max'),
        'donor_one_seed_six64':shape.windows*6*30*2*8,
        'donor_one_seed_gather32':shape.windows*6*30*2*4,
        'donor_one_seed_y64':shape.windows*30*2*8,
        'donor_one_seed_origins_and_errors':2*shape.windows*30*2*8,
        'donor_one_menu64':term(r,30*2*8,'r_max'),
        'donor_one_pseudo20_if_pool':20*30*2*8,
        'donor_one_choice_block_with_pool':term(None if r is None else min(128,r),
                                                 21*30*2*8,'min(128,r_max)'),
        'cal2_temporary_five_columns':3*5*shape.windows*8,
        'bilateral_two_current_menus64':term(r,2*30*2*8,'r_max'),
        'index_hash_bytes_largest_city':term(city,B*4,'d_city'),
        'band_selected_pair':term(days,2*B*8,'d'),
        'band_one_residual':term(city,B*8,'d_city'),
        'band_one_vector':B*8}
