from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import difflib
refs={"C505":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"C630":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\speed27.py","40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"],"C640":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py","2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"],"C216":["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],"C17":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],"C18":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],"C19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"C401":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py","94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24"],"C652":["cl_mainline_coord_resume_20261226\\takeover\\audit_speed_pc27_r2.py","20930f5f3dc7aee3acb63415e7b389b5c6e88284160bf3af131283b978670df7"],"C653":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_speed_pc27_r2.txt","6982cf58039c3a14e7d323e44a29d83eb5250e660b53afcea0dd50f8eb21b3c2"],"C660":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\HANDOFF_SPEED_PC.md","9e71edefb059f3b14dc43c20dff0269d4ce8702d527f74e5d660e857b8c63830"],"C661":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\CLAIMS_HANDOFF_SPEED_PC.txt","5d02f7b30202da974cf48876f7e46faeca14b52377f583d85acdeaf7bfed4126"],"C74":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md","bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"],"C331":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"]}
for k,(p,h) in refs.items():
    b=(root/p).read_bytes()
    ck(k+' '+p,sha(b),h)
    if k=='C505':src_text=b.decode('utf8')
    if k=='C661':q=b.decode('utf-8-sig').splitlines()
ck('handoff last',q[-1],'RESULT: PASS')
ck('handoff filled',[v for v in q if v.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+refs['C660'][1]])

# Exact surgical delta for these two functions only, loaded with the other original functions.
a=src_text[src_text.index("def low_speed("):src_text.index("def exact(")]+src_text[src_text.index("def analyse("):]
def swap(s,old,new):
    ck('unique source '+old[:38],s.count(old),1)
    return s.replace(old,new)
b=swap(a,'    s,b=reduction(M,Y,masks)',"""    # Lock the order of exactly the column of the per-window mean used below.
    Y.flags.writeable=False
    column=Y[:,4]
    column_pin=digest(column.tobytes())
    s,b=reduction(M,Y,masks)""")
b=swap(b,'R=result(R[0],R[1:],n))','R=result(R[0],R[1:],n)),column,column_pin')
b=swap(b,'    f,own,layer,cuts,groups=partition(roster)',"""    part=partition(roster)
    f,own,layer,cuts,groups=part""")
b=swap(b,'    rec=unpack(handed',"""    bind=segments.SameBatch(roster.order_sha256,roster.index,passes,cuts,segments.draw_signature(draws))
    rec=unpack(handed""")
b=swap(b,"    return dict(scope=scope,passers=list(passes),unit='mm',fallback=fb,", """    stats={}
    for key,mask in groups.items():
        stats[key],col,witness=low_speed(rows,mask,draws,eps)
        if key=='P10':
            delta,expected=col,witness
    # Verify exact row order, not a moment, fitted model or group sum.
    _verify_column(rows,delta,expected)
    extra=segments.appendix(post=post,roster=roster,part=part,binding=bind,passers=passes,
             delta_mm=delta,draws=draws,old_p10=stats['P10'],eps=eps)
    return dict(scope=scope,passers=list(passes),unit='mm',fallback=fb,""")
b=swap(b,"stationary={k:low_speed(rows,m,draws,eps) for k,m in groups.items()},","stationary=stats,")
b=swap(b,"middle_high='split_not_specified'","middle_high=extra")
b+="""

def _verify_column(rows,delta,expected):
    need(not delta.flags.writeable and digest(delta.tobytes())==expected,'column-pin')
    # This second route is only an equality witness; it cannot feed the appendix.
    need(np.array_equal(delta,mean_seed([inc[S]-inc[G] for inc,on,t,j in rows])),'column-order')
"""
def write(name,raw):
    with name.open('xb') as f:f.write(raw)
    ck(name.name+' exact bytes',sha(name.read_bytes()),sha(raw))
write(home/'reduce_join.py',b.encode('utf8'))
write(rec/'reduction.diff',''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='C505 low_speed and analyse',tofile='reduce_join.py')).encode('utf8'))
ck('after',sha(src.read_bytes()),sys.argv[1])
