"""P09 / 29N. Documentary inspection. No import of research software, no input readers, no evaluation."""
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import sys, ast, re, json
D = Path(__file__).resolve().parent
T = D.parents[7]
R = D / "records"
TABLE = [[2010,"cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md","201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"],
[2011,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt","84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"],
[2012,"cl_mainline_coord_resume_20261226/takeover/records/signed_heldout_29n.json","30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a"],
[2013,"cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md","7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"],
[2014,"cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt","81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5"],
[2015,"cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md","739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87"],
[2016,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/accepted.json","af1673264813004e40db0fe253a1565cbb518a506e2f43954ce378940f941ee3"],
[2017,"cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
[2018,"cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
[2019,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md","405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"],
[2020,"cl1330_keyan10/wf/REQUEST_WF241_CUDA.md","d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93"],
[2021,"cl1330_keyan10/wf/OWNER_WF241.md","a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22"],
[2022,"cl1330_keyan10/wf/RESUME_WF241.md","34c499fbf3bfa5336becf6a6bb314983358f5d191534ac3e64d5924424998a20"],
[2023,"cl1330_keyan10/wf/WF241_RECEIPT_r2.md","612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce"],
[2024,"cl1330_keyan10/wf/CLAIMS_WF241_RECEIPT_r2.txt","ab0a90cb0664d9b9686c05c25f5517304dc85f936b2dc7623d4addcd0baf8c1f"],
[2025,"cl1330_keyan10/wf/approval22/service_pc01/FIT_TIMING.md","2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51"],
[2026,"cl1330_keyan10/wf/approval22/service_pc01/CLAIMS_FIT_TIMING.txt","2ed94466e0c0cf21f98b8880e9a5250c90d6776b14aaa133cdc890bb03f2e4f1"],
[2027,"wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/CODE43.projected.sha256","d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87"],
[2028,"wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/sources.txt","592fd193d3c3d0641730f4c6c05595197d09d93b44ac251cecff520ca29f6775"],
[2029,"wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/project.py","c0baa99343468fad7086dd5bc248d2720fcfa4233864960313f0bd5554913e8c"],
[2030,"wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/adm02/admit_pc_adm02.py","2d1404c64921003e76b9ed703f1af569df6773d733c23af21ddb65839818bc38"],
[2031,"cl1302_keyan10_preparation/site/b/launch/blindfit_launch.sh","ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22"],
[2032,"wayformer_posttraining_ports/policy31/cl1206_7b/pdiff_cuda_20261219/setB/launch241.py","4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf"],
[2033,"cl1302_keyan10_preparation/site/b/cl449/supervisor.py","158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0"],
[2034,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/worker.py","15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"],
[2035,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/inputs.py","9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9"],
[2036,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/truth.py","1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc"],
[2037,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/fitcore.py","90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5"],
[2038,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/receipt.py","3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef"],
[2039,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/seal.py","2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f"],
[2040,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl244_core.py","97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"],
[2041,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl245_core.py","d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"],
[2042,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl248_core.py","2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"],
[2043,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl253_core.py","e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"],
[2044,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl259_core.py","1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"],
[2045,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl162v12/cl162/core.py","9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a"],
[2046,"cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22/actions.py","84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2"],
[2047,"cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22/bridge.py","40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d"],
[2048,"cl1330_keyan10/wf/approval22/preflight13/install01/INSTALL71.json","02cc1f199772c5ceceaf79c20c35430ba3e8293bc4067abc09be9200a55fca95"]]
pin = {n: h for n,p,h in TABLE}
name = {n: p for n,p,h in TABLE}
def digest(x):
    return sha256(x).hexdigest()

def inspect_paper(f):
    count = 0
    def check(k, ob, ex):
        nonlocal count
        print(k, "observed", repr(ob), "expected", repr(ex), file=f, flush=True)
        if ob != ex:
            raise ValueError(k)
        count += 1

    def in_text(k, n, parts):
        check(k, [part for part in parts if part in src[n]], list(parts))

    def pair(s,h):
        lines = s.splitlines()
        return (len(lines)>2 and lines[1]=="draft sha256 after fill: "+h
                and lines[-1]=="RESULT: PASS" and "flags: 0" in lines)
    def vals(n,targets):
        data = {}
        for a in ast.parse(src[n]).body:
            if isinstance(a,ast.Assign) and len(a.targets)==1:
                k = getattr(a.targets[0],"id","")
                if k in targets:
                    data[k]=ast.literal_eval(a.value)
        return data

    check("script.before",digest(Path(__file__).read_bytes()),sys.argv[1])
    check("acceptance.plan",digest((D/"PLAN_STATIC.tsv").read_bytes()),sys.argv[2])
    check("scope size",len(TABLE),39)
    src = {}
    for n,p,h in TABLE:
        raw = (T/p).read_bytes()
        check("C%d %s"%(n,p),digest(raw),h)
        src[n]=raw.decode("utf-8-sig")
    for doc,claim in [(2010,2011),(2013,2014),(2023,2024),(2025,2026)]:
        check("receipt C%d"%doc,pair(src[claim],pin[doc]),True)
        check("NEG C%d alternate filled hash"%doc,pair(src[claim],"0"*64),False)
    for n in [2012,2013,2014,2016,2017,2018]:
        check("dispatch binding C%d"%n,pin[n] in src[2010],True)
    in_text("signed exceptions",2012,["同意，带这条限定签转","不重开原封存件","报完等我单批"])
    in_text("this role",2010,["独立选参只用零尺度候选","停在拟合前","CG_S 只核行政凭据及程序可行性"])
    in_text("CG scope",2013,["单取 κ = 0","没有合法替换的窗，两条臂都不出手","S 的门槛","这次开发拟合要负责人单批"])
    in_text("old selection",2015,["selector-fold-v1|","排除 {k,j}","全部评估窗零扩展","不重取门槛分位数","不得读任何 U"])
    a=json.loads(src[2016])
    check("P09 admin only",[a[k] for k in ["n","rc","wrapper_rc","state"]],[12832,0,0,"SOFTWARE_ONLY"])
    in_text("historical population",2019,["2,915 个 dev 锚点","40 个车日"])
    for n in (2020,2021,2022):
        check("prior release C%d"%n,pin[n] in src[2023],True)
    in_text("historical use",2023,["三颗均在 241 GPU0","仅 P_diff 使用 CUDA","8,745 次取窗","ACCOUNTED_DECLARATION_ONLY"])
    in_text("archived timing",2025,["首次拟合时已核","未重新解码","依据上述拟合时检查及原成功链核验"])
    check("B manifest tied to prior order",pin[2027] in src[2020],True)
    manifest={p:h for h,p in (r.split() for r in src[2027].splitlines() if r.strip())}
    check("member index only",len(manifest),43)
    members={}
    for n in [2031]+list(range(2033,2046)):
        p=name[n].split("/fit241/code/")[-1].split("/site/b/")[-1]
        check("B code "+p,manifest[p],pin[n])
        members[p]=pin[n]
    check("subset of B code",len(members),14)
    check("NEG swapped worker",manifest["cl449/worker.py"]==pin[2033],False)
    for n in (2031,2032,2033,2034):
        check("B source C%d"%n,pin[n] in src[2028],True)
    in_text("source split",2029,["'cl449/supervisor.py','launch/blindfit_launch.sh'","'fit241/code'"])
    in_text("consumed PC route",2030,["'wf'+seed+'_a01'","out_adm02"])
    in_text("fixed launcher",2032,["CL1206_DEV_BLIND_FIT_ONLY","'wf%d_a01'","cl449/supervisor.py"])
    in_text("supervisor",2033,["'worker.py'","publish_delay_s","publish_period_s","_worker_env(b, run_root, system)"])
    in_text("worker",2034,["inputs.LabelFree(","check_release(","DEV_READ_RESERVED","E[k] = Y0[k] - y","res = fitcore.run_section2(fd, hooks)","pd = pdiff.fit(","sleep_until(slot_time(slots, k))"])
    in_text("sealed input structure",2035,["check_folds(","ledger.read_predictions(row)","self.S0S = np.empty((n, 15))","self.F0.shape == (len(r_idx), 36)","Nw[r_idx] / 100.0","Lw[r_idx] / 100.0","dev.v0[r_idx]"])
    in_text("registered source only",2036,["class RealTruth:","CM.check_split('dev', 'scoring', unlock)","return self.t.get(wid)"])
    in_text("fit core",2037,["self.lookups.get(Z.resid_key(K, self.fold[x]), x)","fd.residuals(frozenset())","ridge(fd.F0[tr], RK[tr], a)","'ridge_S': rS","'ridge_N6': rN"])
    route=next(z for z in ast.parse(src[2037]).body if getattr(z,"name",None)=="run_section2")
    families=[z.args[-1].value for z in ast.walk(route) if isinstance(z,ast.Call) and getattr(z.func,"id","")=="pooled_table"]
    check("old fitted candidate tables",families,["N6","S"])
    check("NEG mistake old entry for CG","CG" in families,False)
    in_text("receipt clock",2038,["the bound publication slot","not a measured completion time"])
    in_text("ridge",2040,["np.linalg.solve(","np.eye(X.shape[1])","np.linalg.norm(e - c"])
    in_text("fold and pool",2041,["frozenset(K) | {int(g)}","PC.grid_thresholds(S)","(sc > tau)","PC.agg3(dev, inc, keep)"])
    in_text("strict gate",2042,["def gate_score(p)","1000.0 * np.linalg.norm","np.asarray(score) > tau"])
    in_text("CG scoring and ties",2043,["def cg_outer(","W.gate_score(p)","Q.corr_gain(R, p)","(c['lam'], -c['alpha'], c['rate'], c['grid'])"])
    in_text("selection alias",2044,["return K5.select_joint3(cands, tol)","LAM8 = K5.LAM_GATED_B"])
    in_text("all points",2045,["def agg3(","def grid_thresholds(S)","(1, math.inf)","out.append((12, 0.0))"])
    # No fitting or trajectory data. Only constants and public admin clocks.
    reg=vals(2037,{"ALPHAS","LAM8","N_FOLDS","N_GRID","SEL_TOL_MM"})
    comp=vals(2043,{"ALPHAS_B","LAM_GATED_B"})
    grid=vals(2045,{"N_FOLDS","N_GRID","SEL_TOL_MM"})
    check("alpha list",reg["ALPHAS"],comp["ALPHAS_B"])
    check("lambda list",reg["LAM8"],comp["LAM_GATED_B"])
    check("registered grid",{k:reg[k] for k in grid},{"N_FOLDS":5,"N_GRID":12,"SEL_TOL_MM":1e-6})
    check("grid agreement",{k:reg[k] for k in grid},grid)
    def work(scales):
        if scales!=(0,):
            return None
        k,g,a,l=grid["N_FOLDS"],grid["N_GRID"],len(reg["ALPHAS"]),len(reg["LAM8"])
        return (a,l,g,a*l*g,k*a+1)
    check("one system, rows and solves ceiling",work((0,)),(5,8,12,480,26))
    check("NEG nonzero scale in scope",work((1,)),None)
    results=re.findall(r"\|\s*wf(2026100[678])_a01\s*\|\s*(\d\d:\d\d:\d\d)\s*\|\s*(\d\d:\d\d:\d\d)\s*\|\s*(\d+)\s*秒\s*\|",src[2023])
    check("prior order of admin time lines",[v[0] for v in results],["20261006","20261007","20261008"])
    def sec(t):
        z=datetime.strptime(t,"%H:%M:%S")
        return z.hour*3600+z.minute*60+z.second
    for k,s,e,d in results:
        check("clock "+k+" "+s+" to "+e,sec(e)-sec(s),int(d))
    wall=sum(int(v[-1]) for v in results)
    total=sec(results[-1][2])-sec(results[0][1])
    check("elapsed, full span, between runs / s",(wall,total,total-wall),(2703,2888,185))
    check("NEG altered end",sec("20:51:08")-sec(results[0][1])==int(results[0][3]),False)
    check("three systems rows and solves ceiling",tuple(x*len(results) for x in work((0,))[-2:]),(1440,78))
    in_text("old timing release",2020,["首个发布时点 900 秒","仅 P_diff 改用 GPU","每颗原程序上限 28,800 秒"])
    install=json.loads(src[2048])
    for n in (2046,2047):
        check("apply code C%d"%n,install["code/"+Path(name[n]).name],pin[n])
    check("NEG bridge in actions slot",install["code/actions.py"]==pin[2047],False)
    in_text("sealed S names",2039,["fin['ridge_S']","A['s.lam']","'.beta'","'.tau'","'.keep'","'.safe_sd'","'.grid'","'.row'"])
    in_text("application scope",2046,["baseline = native - correction","s_rhat = ridge(arrays, 's', features)","s_ready & (s_gate > arrays['s.tau'][0])","return private, displacement"])
    in_text("application source only",2047,["handoff_ctx.take(system)","load(blob,receipt['handoff_sha256'])","return apply_system(batch,arrays,F,native,get,core,pc)"])
    check("old emitted CG_S literal present","CG_S" in src[2046],False)
    check("script.after",digest(Path(__file__).read_bytes()),sys.argv[1])
    print("PASS static only",count,"checks. No fit, ledger, real handoff, label, launch, action or score.",file=f)

if __name__=="__main__":
    with (R/"static.txt").open("x",encoding="utf8",newline="\n") as f:
        inspect_paper(f)
