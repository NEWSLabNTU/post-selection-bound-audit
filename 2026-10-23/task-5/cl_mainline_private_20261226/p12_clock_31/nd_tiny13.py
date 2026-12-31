"""Local numerical replay of the first world from the existing tiny NDPNet toy. No credentials, no site or data inputs."""
from pathlib import Path
import sys, os, hashlib, time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','GOTOBLAS_MAIN_FREE','OPENBLAS_MAIN_FREE'):os.environ[k]='1'
T=Path.cwd()
q=T/r"cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\q13r"
w6=T/r"cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\fast30p\train30p\w6\ND\t5"
toy=T/r"cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\r2\toy_n_r2.py"
def verified(p,h):
    raw=p.read_bytes()
    got=hashlib.sha256(raw).hexdigest()
    print(p.name,got,'expected',h)
    assert got==h
    return raw
def main():
    manifest=verified(q/'SOFTWARE.tsv','0dd129a9a2b1ad03c6ad037f96170452523d72e8d54b5d00d391eae0dc3846ff')
    verified(toy,'ae2fabfb99c1cabb240aa1515cd33d85a8ca73780f14478a816b8a316d4be7ce')
    root=Path(__file__).resolve().parent/'tiny13src'
    root.mkdir()
    allow=set('choose_h kernels prepare_h wf29h wire29h book16 exact16 sample28c student28c reader_r2 primitives r9_input analysis_core cl243_core cl244_core cl245_core cl248_core cl253_core cl259_core blocks_29g intake_h ledger_fields_j packet_fields_j packet_j training_j fit_n_r3 supervise_p12_open weights_i meter_h reduced_h p12_bridge shared_target cl240_core ndp_m reduce_29g band_k bound30p link_n chain_i measured_next worlds_i common_link paired_h paired_pool parts_30p pool_parts entry_h plane_29d f029 job29r2'.split())
    seen=set()
    for row in manifest.decode().splitlines():
        kind,mode,path,sha=row.split('\t')
        p=Path(path)
        if kind!='software' or p.stem not in allow:continue
        assert not p.is_absolute() and '..' not in p.parts and p.suffix=='.py'
        which=next(f for f in [q/'rev'/p.name,w6/p,T/p] if f.is_file())
        raw=verified(which,sha)
        target=root/p
        target.parent.mkdir(exist_ok=True,parents=True)
        with target.open('xb') as h:h.write(raw)
        seen.add(p.stem)
    print('numerical source set observed',len(seen),'expected',len(allow))
    assert seen==allow
    where=root/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n'
    sys.path[:0]=[str(where),str(where/'r3'),str(toy.parent)]
    import link_n as link
    ctx=link.load('NDPNet')
    from toy_n_r2 import toy as tiny
    import fit_n_r3 as fit,parts_30p as parts,paired_h as ph,blocks_29g as blocks
    j=ctx.job; f=j.f; np=f.np
    print('local synthetic fixture only, numpy',np.__version__,'start',flush=True)
    tm=time.perf_counter()
    with parts.prestart(6):
        ph.require_team()
        proj,view=link.adapt(ctx,*tiny(ctx))
        src=f.prepare(proj,view,'NDPNet')
        cell=src.cell
        ids=ph.schedule(len(cell.keys))
        assert ids.shape==(2000,11)
        bank=f.bank_for(src,'AB')
        print('generate observed',len(bank),'expected 11; elapsed',time.perf_counter()-tm,flush=True)
        out=j.collect(src,bank,fit.teacher)
        print('fit-combine observed',len(out.rows),len(out.traces),'expected 30 rows 15 folds elapsed',time.perf_counter()-tm,flush=True)
        assert (len(out.rows),len(out.traces))==(30,15)
        fixed=j.pkt.c.fixed_bands(cell,out,ids)
        terms=j.ledger.series(cell,out,ids)
        print('fixed observed',len(fixed.paired),len(terms.draws),'expected 2000 2000 elapsed',time.perf_counter()-tm,flush=True)
        assert len(fixed.paired)==len(terms.draws)==2000
        layout=blocks.prepare(out.rows)
        live=np.asarray(cell.live,dtype=np.intp)
        freqs=[tuple(np.bincount(sampled,minlength=len(cell.keys))[live].tolist()) for sampled in ids[:1]]
        meter={}
        points,orders=parts.resolve(layout,freqs,meter)
        n=sum(int(v>0) for v in meter['workers'].values())
        print('profile original points and first draw only: registered workers, active workers, returned points, blocks, distinct jobs',len(meter['workers']),n,len(points),len(layout.blocks),meter['unique'],'expected 6, positive, one point per block; elapsed',time.perf_counter()-tm,flush=True)
        assert len(meter['workers'])==6 and n>0 and len(points)==len(layout.blocks)>0 and all(len(o)==1 for o in orders)
    print('RESULT: PASS. Windows local worker transport. Not a full profile or a station run.')
if __name__=='__main__':main()
