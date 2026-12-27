nvidia-smi --help >/dev/null 2>&1 || exit 70
set -eu
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB - <<'SC_VISIT_27'
import types
A=types.ModuleType("original")
exec('"""Read projections from the completed attempt only. No executable research imports."""\nimport os, sys, stat, re, json, math, hashlib, datetime\nfrom pathlib import Path\n\nROOT = \'/home/thsxw/mtr_womd_first_read_run1/root\'\nRELEASE = \'c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9\'\nCONTROL = {\'disclosures\':\'1e66805b3da7631fb9ad0dcb4cbe35d254e50781373bf1a6f6b52ae789cd629f\',\n           \'order_control\':\'259a1f6d78244542e112e6a005a5a8337cab4f05e68605913de65e69c0bdcb6f\'}\nSTEP = ROOT + \'/admin/JOINT_step_01.json\'\nEXIT = ROOT + \'/admin/EXIT_joint_01.json\'\nFOLDER = ROOT + \'/joint/a01\'\nRECORD = FOLDER + \'/MTR_F_EXIT.json\'\nMAIN = FOLDER + \'/MTR_F_MAIN_PRIVATE.tsv\'\nORDER = (EXIT, STEP, RECORD, MAIN)\nSEEDS = [20261006,20261007,20261008]\nEND = \'2026-12-27T00:20:04+0800\'\ndef ns(s):\n    return int(datetime.datetime.strptime(s,\'%Y-%m-%dT%H:%M:%S%z\').timestamp())*10**9\nLOW, HIGH = ns(\'2026-12-27T00:19:14+0800\'), ns(END)+10**9\nNOTE = \'main and supplement received\'\nNOTES = (\'certificate\',\'statistics\',\'projection\',\'profile\',\'endpoint\')\nKEYS = (\'primary\',\'supplement\') + NOTES\nCOLS = (\'B\',\'W3\',\'W4\',\'N6_S0\',\'W2\',\'W1\',\'S_S0\',\'B_minus_W3\')\nHEAD = ([\'line\',\'member\',\'unit\'] + [c+t for c in COLS for t in (\'_mm\',\'_lower_mm\',\'_upper_mm\')]\n        + [\'state_W4\',\'state_W2\',\'state_W1\',\'state_W3\',\'Delta_mm\',\'m_mm\'])\nMETRICS = (\'L\',\'K\',\'p\',\'TV_own\',\'TV_donor\')\nREAD = {\'an interpretable seed has no action with D < −1 mm\':\'loss_support_absent\',\n        \'values covered by the small-cell rule are suppressed\':\'small_cell\'}\n# No exception text or arbitrary suffix admitted from the supplement checker.\nWHY = {\'no record\',\'number\',\'flag type\',\'flag length\',\'choice index\',\'menu size\',\'length\',\n       \'action evidence\',\'flag and action disagree\',\'weights\',\'execution count\',\'paired arms\',\n       \'abstention with non-zero S gain\',\'empty flag\',\'executed on an empty menu\',\'partition\',\n       \'executed N6 share\',\'not-executed parts\',\'all abstain\',\'independent length\',\n       \'independent W2\',\'independent W4\',\'independent W1\'}\ndef fields():\n    marks = {\'point/\'+x+\'/\'+y for x in (\'primary\',\'switch\',\'stay\',\'top1\') for y in (\'L\',\'Kp\')}\n    marks.update(\'point/donor/\'+x+\'/\'+y for x in (\'own\',\'donor\') for y in (\'gain\',\'loss\',\'TV\'))\n    marks.update(\'point/\'+x for x in (\'band_D_mm\',\'B_mm\',\'zero_counts\',\'gain_side\',\'max_bound_violation_mm\'))\n    marks.update(\'intervals/\'+x for x in METRICS)\n    for m in (\'top1\',\'min6\'):\n        for g in (\'delete\',\'legal_delete\'):\n            base = \'companion/\'+m+\'/\'+g\n            marks.update(base+x for x in (\'\',\'/pearson\',\'/spearman\'))\n            for a in \'01\':\n                for b in (\'all\',\'switch\',\'stay\'):\n                    marks.update(base+\'/sign/\'+a+\'/\'+b+x for x in\n                                 (\'\',\'/action\',\'/window\',\'/action/donor\',\'/window/donor\'))\n    return {x:\'projection/\'+x for x in marks}\nMARK = fields()\nALLOWED = ({(v,\'small_cell\') for v in MARK.values()} |\n           {(\'projection_interval/\'+m,\'undefined\') for m in METRICS} |\n           {(\'projection_reading\',v) for v in READ.values()} |\n           {(\'profile/12b/\'+a,\'small_cell\') for a in (\'F\',\'C\')} |\n           {(\'supplement\',\'executed_share_unavailable\')})\n\nclass Stop(Exception):\n    pass\ndef need(ok, key):\n    if not ok:\n        raise Stop(key)\ndef sha(b):\n    return hashlib.sha256(b).hexdigest()\ndef digest(s):\n    return type(s) is str and re.fullmatch(\'[0-9a-f]{64}\',s) is not None\ndef compact(v):\n    return json.dumps(v,sort_keys=True,separators=(\',\',\':\'),allow_nan=False).encode(\'ascii\')\ndef parse(b):\n    v = json.loads(b)\n    need(type(v) is dict and compact(v)+b\'\\n\' == b,\'json\')\n    return v\ndef listing(out):\n    need(type(out) is str and out.endswith(\'\\n\') and \'\\r\' not in out,\'lines\')\n    lines = out[:-1].split(\'\\n\')\n    need(len(lines)>1 and lines[-1]==\'COMPLETE, some values held back\',\'verdict\')\n    found, seen = set(), set()\n    for line in lines[:-1]:\n        need(line.startswith(\'HELD \'),\'prefix\')\n        x = line[5:]\n        p = re.fullmatch(r\'item 12b, arm ([FC]), (2026100[678]): [1-9][0-9]* cells with four or fewer windows\',x)\n        i = re.fullmatch(r\'joint interval (L|K|p|TV_own|TV_donor), defined in (?:0|[1-9][0-9]{0,2}|1000) of 1000 draws\',x)\n        s = re.fullmatch(r\'MTR_F_SUPPLEMENT_PRIVATE\\.tsv: (2026100[678]|mean), (?:0|[1-9][0-9]*) blank cells, ([^,\\r\\n]+(?:, [^,\\r\\n]+){0,2})\',x)\n        if p:\n            pair, ident = (\'profile/12b/\'+p[1],\'small_cell\'),(\'profile\',p[1],p[2])\n        elif i:\n            pair, ident = (\'projection_interval/\'+i[1],\'undefined\'),(\'interval\',i[1])\n        elif x.startswith(\'projection, three seeds: \'):\n            tag = x[len(\'projection, three seeds: \'):]\n            need(tag in MARK,\'projection\')\n            pair, ident = (MARK[tag],\'small_cell\'),(\'projection\',tag)\n        elif x.startswith(\'reading of the three seeds: \'):\n            why = x[len(\'reading of the three seeds: \'):]\n            need(why in READ,\'reading\')\n            pair, ident = (\'projection_reading\',READ[why]),(\'reading\',)\n        elif s:\n            causes = s[2].split(\', \')\n            need((s[1]==\'mean\' or len(causes)==1) and all(c in WHY for c in causes),\'reason\')\n            pair, ident = (\'supplement\',\'executed_share_unavailable\'),(\'supplement\',s[1])\n        else:\n            raise Stop(\'unknown\')\n        need(ident not in seen and pair in ALLOWED,\'duplicate\')\n        seen.add(ident)\n        found.add(pair)\n    return [list(v) for v in sorted(found)]\ndef table(b):\n    text = b.decode(\'ascii\')\n    rows = [r.split(\'\\t\') for r in text.split(\'\\n\')]\n    need(len(rows)==6 and rows[-1]==[\'\'] and rows[0]==HEAD,\'header\')\n    for key,row in zip([\'20261006\',\'20261007\',\'20261008\',\'joint\'],rows[1:5]):\n        need(len(row)==33 and row[:3]==[\'MTR-F\',key,\'mm\'],\'member\')\n        nums = row[3:27]\n        if key==\'joint\':\n            need(all(v in (\'\',\'A\',\'B\',\'C\',\'D\',\'E\') for v in row[27:31]),\'grade\')\n            nums += row[31:]\n        else:\n            need(row[27:]==[\'\']*6,\'blank\')\n        for v in nums:\n            need(len(v)<=32 and re.fullmatch(r\'-?[0-9]+(?:\\.[0-9]+)?(?:e[+-][0-9]+)?\',v)\n                 and math.isfinite(float(v)) and repr(float(v))==v,\'numeric\')\n    return text\ndef packet(get):\n    e = parse(get(EXIT))\n    need(set(e)=={\'at\',\'rc\',\'seconds\',\'peak_mb\',\'out\',\'err\'} and e[\'at\']==END and\n         type(e[\'rc\']) is int and e[\'rc\']==0 and type(e[\'seconds\']) is float and e[\'seconds\']==50.1\n         and type(e[\'peak_mb\']) is int and e[\'peak_mb\']==1123,\'exit\')\n    # The parent hashes its child\'s streams, not the JSON written by that child.\n    need(digest(e[\'out\']) and e[\'out\']!=sha(b\'\') and e[\'err\']==sha(b\'\'),\'streams\')\n    q = parse(get(STEP))\n    need(set(q)=={\'release\',\'folder\',\'status\',\'note\',\'pins\',\'acceptance\',\'disclosures\',\'order_control\',\n                  \'out\',\'err\',\'seconds\',\'peak_mb\'},\'step\')\n    need(q[\'release\']==RELEASE and q[\'folder\']==FOLDER and\n         all(sha(compact(q[k]))==v for k,v in CONTROL.items()),\'batch\')\n    need(type(q[\'status\']) is int and q[\'status\']==0 and q[\'note\']==NOTE and\n         type(q[\'acceptance\']) is int and q[\'acceptance\']==2 and q[\'err\']==\'\' and\n         type(q[\'seconds\']) is int and 0<=q[\'seconds\']<=51 and\n         type(q[\'peak_mb\']) is int and q[\'peak_mb\']>0,\'acceptance\')\n    pins = q[\'pins\']\n    need(type(pins) is dict and set(pins)==set(KEYS)|{\'exit\'} and all(map(digest,pins.values())),\'pins\')\n    held = listing(q[\'out\'])\n    rb = get(RECORD)\n    need(sha(rb)==pins[\'exit\'],\'record-pin\')\n    r = parse(rb)\n    need(type(r.get(\'at_ns\')) is int and LOW<=r[\'at_ns\']<HIGH,\'clock\')\n    wanted = dict(line=\'MTR-F\',status=0,note=NOTE,passers=SEEDS,offered=[\'primary\',\'supplement\'],\n                  at_ns=r[\'at_ns\'],second_read_requested=False)\n    wanted.update({k:pins[k] for k in KEYS})\n    wanted.update({k+\'_note\':\'recorded\' for k in NOTES})\n    need(compact(wanted)==compact(r),\'members\')\n    b = get(MAIN)\n    need(sha(b)==pins[\'primary\']==r[\'primary\'],\'primary-pin\')\n    return compact({\'main\':table(b),\'held\':held})+b\'\\n\'\n',A.__dict__)
INTERPRETER='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
CONTRACT='96376d6b6b6c02f21de8535700c8f4b4758bc01c272035d86b0199d42d6c08fa'
PROGRAMS={'first': 'import numpy as np, math, json, csv, io, re\nfrom hashlib import sha256\nfrom types import SimpleNamespace\ndef unit_J():\n    env=globals().copy()\n    exec("def need(x):\\n    if not x:raise ValueError(\'unbound reporting populations\')\\ndef band(x,M):\\n    need(x.shape==(M.shape[1],) and np.isfinite(x).all())\\n    dist=np.concatenate([x[g].mean(1) for g in np.array_split(M,200)])\\n    return float(x.mean()),*map(float,np.quantile(dist,[.025,.975]))\\n",env)\n    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})\nJ=unit_J()\ndef unit_P():\n    env=globals().copy()\n    exec(\'class Stop(Exception):\\n    """Constant code only. No sensitive value in any candidate diagnostics."""\\ndef need(ok,code):\\n    if not ok:\\n        raise Stop(code)\\ndef digest(b):\\n    return sha256(b).hexdigest()\\ndef pin(h):\\n    return type(h) is str and re.fullmatch(\\\'[a-f0-9]{64}\\\',h) is not None\\ndef array(x,n,kind=\\\'f\\\'):\\n    a=np.asarray(x)\\n    need(a.dtype.kind in kind and a.shape==(n,) and np.isfinite(a).all(),\\\'vector\\\')\\n    return a\\ndef bit(x,n):\\n    a=array(x,n,\\\'bifu\\\')\\n    need(np.isin(a,(0,1)).all(),\\\'bit\\\')\\n    return a.astype(bool)\\ndef matrix_proof(M,n):\\n    need(M.shape==(20000,n) and M.dtype.kind in \\\'iu\\\',\\\'matrix-shape\\\')\\n    # Independent chunking. Never create another analysis stream or a full int64 matrix.\\n    g=np.random.Generator(np.random.PCG64(20261115))\\n    for j in range(0,len(M),250):\\n        need(np.array_equal(M[j:j+250],g.integers(0,n,(250,n))),\\\'matrix-order\\\')\\n    h=sha256()\\n    for j in range(0,2000,100):\\n        h.update(np.ascontiguousarray(M[j:j+100],dtype=\\\'<i8\\\').tobytes())\\n    return h.hexdigest()\\ndef unique(pairs):\\n    d=dict(pairs)\\n    need(len(d)==len(pairs),\\\'repeated-field\\\')\\n    return d\\ndef latest(receipts,arm):\\n    candidates=[x for x in receipts if x==arm or re.fullmatch(arm+r\\\'_(?:[2-9]|[1-9][0-9]+)\\\',x)]\\n    need(candidates and not any(x.startswith(arm+\\\'_\\\') and x not in candidates for x in receipts),\\\'receipt\\\')\\n    return max(candidates,key=lambda k:(len(k),k))\\ndef decode(blob,name,pin_sha,seed,subset,n):\\n    """One whole immutable buffer per member. Parse offsets, retain only approved vectors."""\\n    need(type(blob) is bytes and digest(blob)==pin_sha,\\\'member-sha\\\')\\n    edge=blob.find(b\\\'\\\\n\\\')\\n    need(edge>0,\\\'header\\\')\\n    h=json.loads(blob[:edge],object_pairs_hook=unique)\\n    need(h[\\\'seed\\\']==seed and h[\\\'version\\\']==1 and h[\\\'arm\\\']==name,\\\'member\\\')\\n    pos=edge+1\\n    seen=set()\\n    a={}\\n    for col,shape in h[\\\'arrays\\\']:\\n        need(col not in seen and type(shape) is list and all(type(k) is int and k>=0 for k in shape),\\\'layout\\\')\\n        seen.add(col)\\n        end=pos+8*math.prod(shape)\\n        need(end<=len(blob),\\\'length\\\')\\n        if col in subset:\\n            need(shape==[n],\\\'vector-shape\\\')\\n            v=np.frombuffer(blob,dtype=\\\'<f8\\\',count=n,offset=pos)\\n            need(np.isfinite(v).all(),\\\'nonfinite\\\')\\n            a[col]=v\\n        pos=end\\n    need(pos==len(blob) and set(a)==set(subset),\\\'missing-or-trailing\\\')\\n    return h,a\\n\',env)\n    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})\nP=unit_P()\ndef unit_D():\n    env=globals().copy()\n    exec(\'CHUNK_ROWS = 500\\ndef draw_means(M, X):\\n    """Per-draw means of each column of X over its finite entries, with multiplicity (womdr/draws.py Draws.sums)."""\\n    X = np.asarray(X, dtype=np.float64)\\n    if X.ndim == 1:\\n        X = X[:, None]\\n    R, n = M.shape\\n    fin = np.isfinite(X)\\n    V, F = np.where(fin, X, 0.0), fin.astype(np.float64)\\n    S, N = np.empty((R, X.shape[1])), np.empty((R, X.shape[1]))\\n    for r0 in range(0, R, CHUNK_ROWS):\\n        rows = M[r0:r0 + CHUNK_ROWS]\\n        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]\\n        C = np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)\\n        S[r0:r0 + len(rows)] = C @ V\\n        N[r0:r0 + len(rows)] = C @ F\\n    with np.errstate(divide=\\\'ignore\\\', invalid=\\\'ignore\\\'):\\n        return S / N\\ndef strict_band(d):\\n    """A95: linear 2.5% and 97.5% quantiles; NA if any draw is undefined (womdr/draws.py strict_band)."""\\n    d = np.asarray(d, dtype=np.float64)\\n    if not np.isfinite(d).all():\\n        return None\\n    q = np.quantile(d, [0.025, 0.975])\\n    return [float(q[0]), float(q[1])]\\ndef ding(T, Tb):\\n    """丁 for one model: T (10,) point differences, Tb (draws, 10).  Simultaneous band by the max statistic; the\\n    smallest of the ten with the A95 band of the per-draw minimum."""\\n    sd = Tb.std(axis=0, ddof=1)\\n    use = sd > 0\\n    z = np.abs(Tb[:, use] - T[use]) / sd[use]\\n    q = float(np.quantile(z.max(axis=1), 0.95)) if use.any() else 0.0\\n    bands = [[float(t - q * s), float(t + q * s)] if u else [float(t), float(t)] for t, s, u in zip(T, sd, use)]\\n    j = int(np.argmin(T))\\n    return dict(q=q, bands=bands, sd=sd, jmin=j, minband=strict_band(Tb.min(axis=1)))\\n\',env)\n    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})\nD=unit_D()\ndef registered(n):\n    """The shared scene draws, row-contiguous, one stream."""\n    rng = np.random.Generator(np.random.PCG64(20261115))\n    out = np.empty((20000, n), np.int16)\n    for k in range(0, 20000, 100):\n        out[k:k + 100] = rng.integers(0, n, size=(100, n))\n    return out\nGRADED = (\'W4\', \'W2\', \'W1\', \'W3\')\nCOLUMNS=(\'B\',\'W3\',\'W4\',\'N6_S0\',\'W2\',\'W1\',\'S_S0\',\'B_minus_W3\')\nCOLS=COLUMNS\nTEN = (\'N1|F0\', \'N2|F0\', \'N3|F0\', \'N4|F0\', \'N5|F0\', \'N6|F0\', \'N6-1se\', \'C|F0\', \'CG|F0\', \'M1\')\ndef check(ok,code):\n    if not ok:raise ValueError(code)\ndef read_w2(primary):\n    head=[\'line\',\'member\',\'unit\']+[k+x for k in COLS for x in (\'_mm\',\'_lower_mm\',\'_upper_mm\')]\n    head+=[\'state_\'+k for k in GRADED]+[\'Delta_mm\',\'m_mm\']\n    a=list(csv.reader(io.StringIO(primary.decode(\'utf8\')),delimiter=\'\\t\',strict=True))\n    check(len(a)==5 and a[0]==head,\'eight-columns\')\n    rows=[]\n    start=head.index(\'W2_mm\')\n    for member,row in zip((*map(str,SEEDS),\'joint\'),a[1:]):\n        check(row[:3]==[\'MTR-F\',member,\'mm\'] and len(row)==len(head),\'primary-member\')\n        parts=row[start:start+3]\n        check(all(math.isfinite(float(v)) and v==repr(float(v)) for v in parts),\'raw-cell\')\n        rows.append(tuple(float(v).hex() for v in parts))\n    return tuple(rows)\ndef anchor(rows,M,primary):\n    want=read_w2(primary)\n    per=[r.w for r in rows]\n    # joint.summarize L43-51, dual L70-74, never mean of per-seed intervals.\n    got=tuple(tuple(float(v).hex() for v in J.band(x,M))\n              for x in [*per,np.mean(per,axis=0)])\n    check(got==want,\'W2-bits\')\n    return got\nSEEDS=(20261006,20261007,20261008)\nS,N,G=\'S|F0\',\'N6|F0\',\'CG|F0\'\nFAMILY=(S,*TEN)\n\n"""Independent reader of one named column. No access to the primary decoder or arm map."""\nimport json,hashlib,struct\ndef source_cg(raw,seal,seed,version,index,formal,n,consumed):\n    def demand(x):\n        if not x:raise ValueError(\'source-CG\')\n    def pairs(seq):\n        obj={}\n        for key,value in seq:\n            demand(key not in obj)\n            obj[key]=value\n        return obj\n    demand(type(raw) is bytes and hashlib.sha256(raw).hexdigest()==seal)\n    start=raw.index(b\'\\n\')+1\n    h=json.loads(memoryview(raw)[:start].tobytes().decode(\'utf8\'),object_pairs_hook=pairs)\n    demand(h[\'version\']==1 and h[\'seed\']==seed and h[\'arm\']==version and h[\'index\']==index\n           and h[\'source\']==formal and h[\'unit\']==\'mm\' and h[\'gate\'][\'pass\'] is True)\n    cursor=start\n    found=None\n    names=set()\n    for label,dims in h[\'arrays\']:\n        demand(type(label) is str and label not in names and type(dims) is list)\n        names.add(label)\n        length=8\n        for size in dims:\n            demand(type(size) is int and size>=0)\n            length*=size\n        demand(cursor+length<=len(raw))\n        if label==\'CG|F0\':\n            demand(found is None and dims==[n] and length==n*8)\n            found=(cursor,length)\n        cursor+=length\n    demand(cursor==len(raw) and found is not None and len(consumed)==n*8)\n    pos,length=found\n    for offset in range(0,length,8):\n        demand(struct.unpack_from(\'<Q\',raw,pos+offset)==struct.unpack_from(\'<Q\',consumed,offset))\n    return pos,length,hashlib.sha256(consumed).hexdigest()\n\n"""Loaded after pinned_math and source_cg, within the memory-only stage."""\nimport base64\nST,AC,PR=\'F_statistics\',\'F_acted\',\'F_product\'\nPLAIN=\'C|F0\'\ndef u64(b):return base64.b64encode(b).decode(\'ascii\')\ndef raw64(s):return base64.b64decode(s,validate=True)\ndef verified(pack):\n    b=raw64(pack[\'bytes\'])\n    check(P.digest(b)==pack[\'pin\'],\'member-pin\')\n    return b\ndef role(rec,key):\n    k=rec[key][\'name\']\n    check(k==key or re.fullmatch(key+r\'_(?:[2-9]|[1-9][0-9]+)\',k),\'version\')\n    return k\ndef part(rec,key,cols,n):\n    z=rec[key]\n    b=verified(z)\n    h,x=P.decode(b,role(rec,key),z[\'pin\'],rec[\'seed\'],cols,n)\n    check(h[\'gate\'][\'pass\'] is True and h[\'index\']==rec[\'index\'] and h[\'source\']==rec[\'formal\'],\'member-batch\')\n    return h,x,b\ndef rows_of(job,arms,lead,prefix=None):\n    rows=[]\n    n=job[\'n\']\n    check(tuple(r[\'seed\'] for r in job[\'items\'])==SEEDS,\'seed-order\')\n    for rec in job[\'items\']:\n        seed=rec[\'seed\']\n        h,t,b=part(rec,ST,(\'baseline\',*arms),n)\n        j,a,_=part(rec,AC,(\'replaceable\',*arms),n)\n        check(h[\'gate\']==j[\'gate\'] and h[\'unit\']==\'mm\' and j[\'order_sha256\']==job[\'order\']\n              and rec[\'index\']==job[\'index\'],\'gate-order\')\n        if lead:\n            p,w,_=part(rec,PR,(\'W2\',),n)\n            check(h[\'gate\']==p[\'gate\'] and p[\'eps\']==job[\'tol\'],\'gate-eps\')\n            r=h[\'table\'][\'resampling\']\n            check(r[\'indices_sha256\']==prefix and r[\'replicates\']==2000 and r[\'scenarios\']==n,\'registered-prefix\')\n            check(np.array_equal(w[\'W2\'],t[S]-t[N]),\'W2-columns\')\n        own=P.bit(a[\'replaceable\'],n)\n        check(not rows or np.array_equal(own,rows[0].own),\'own-mask\')\n        flags={}\n        for name in arms:\n            on=flags[name]=P.bit(a[name],n)\n            check(not (on&~own).any() and np.array_equal(t[name][~on],t[\'baseline\'][~on]),\'closed\')\n            check(j[\'counts\'][name]==dict(acted=int(on.sum()),abstained=int((own&~on).sum()),\n                                            not_replaceable=int((~own).sum())),\'flags\')\n        if PLAIN in flags:check(np.array_equal(flags[PLAIN],own),\'C-mask\')\n        if \'M1\' in flags:check(np.array_equal(flags[\'M1\'],flags[N]),\'M1-mask\')\n        rows.append(SimpleNamespace(t=t,seed=seed,own=own,acted=flags,stat=b,\n                                    h=h,w=w[\'W2\'] if lead else None))\n    return rows\n\ndef paired(M,U,top,sub):\n    x=np.mean(np.stack(top),axis=0)-np.mean(np.stack(sub),axis=0)\n    z=np.where(U,x,np.nan)\n    check(int(U.sum())>4 and np.isfinite(x).all(),\'pair-support\')\n    draws=D.draw_means(M,z)[:,0]\n    return dict(point=float(np.nanmean(z)),ordinary95=D.strict_band(draws)),draws\n\ndef first(job):\n    n=job[\'n\']\n    check(4<n<=32768 and job[\'tol\']==1e-7,\'registration\')\n    M=registered(n)\n    prefix=P.matrix_proof(M,n)\n    rows=rows_of(job,(S,N,PLAIN,G),True,prefix)\n    primary=verified(job[\'main\'])\n    bits=anchor(rows,M,primary)\n    actual=[r.t[\'CG|F0\'] for r in rows]\n    source=[]\n    for r,rec,sub in zip(rows,job[\'items\'],actual):\n        # Compare the actual right-hand operand, including every sign bit.\n        check(sub.dtype==np.dtype(\'<f8\') and sub.shape==(n,),\'operand\')\n        sub.flags.writeable=False\n        pos,size,pin=source_cg(r.stat,rec[ST][\'pin\'],r.seed,rec[ST][\'name\'],job[\'index\'],\n                               rec[\'formal\'],n,sub.tobytes())\n        closed=r.own&~r.acted[G]\n        nclosed=int(closed.sum())\n        distinguishes=bool(np.any(r.t[PLAIN][closed]!=r.t[\'baseline\'][closed]))\n        source.append(dict(seed=r.seed,offset=pos,length=size,operand=pin,cg_closed=nclosed,\n                           identity=\'first-acceptance+closed\' if distinguishes else \'first-acceptance-only\'))\n    allw=np.ones(n,bool)\n    top=[r.t[S] for r in rows]\n    cg,y=paired(M,allw,top,actual)\n    control,z=paired(M,allw,top,[r.t[N] for r in rows])\n    check(cg[\'ordinary95\'] is not None and control[\'ordinary95\'] is not None,\'pair-band\')\n    ref=list(map(float.fromhex,bits[-1]))\n    check(all(math.isfinite(v) and abs(v-a)<=job[\'tol\'] for v,a in\n              zip([control[\'point\'],*control[\'ordinary95\']],ref)),\'same-route-W2\')\n    result=dict(support=\'all\',contrast=\'S|F0-CG|F0\',n=n,unit=\'mm\',**cg,\n                verified_W2_cells=12,same_route_W2=True,source=source)\n    reuse=dict(cg=cg,control=control,cg_draws=u64(y.astype(\'<f8\').tobytes()),\n               control_draws=u64(z.astype(\'<f8\').tobytes()),prefix=prefix,\n               stream=P.digest(memoryview(M).cast(\'B\')))\n    return result,reuse\n', 'tail': 'import numpy as np, math, json, csv, io, re\nfrom hashlib import sha256\nfrom types import SimpleNamespace\ndef unit_J():\n    env=globals().copy()\n    exec("def need(x):\\n    if not x:raise ValueError(\'unbound reporting populations\')\\ndef band(x,M):\\n    need(x.shape==(M.shape[1],) and np.isfinite(x).all())\\n    dist=np.concatenate([x[g].mean(1) for g in np.array_split(M,200)])\\n    return float(x.mean()),*map(float,np.quantile(dist,[.025,.975]))\\n",env)\n    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})\nJ=unit_J()\ndef unit_P():\n    env=globals().copy()\n    exec(\'class Stop(Exception):\\n    """Constant code only. No sensitive value in any candidate diagnostics."""\\ndef need(ok,code):\\n    if not ok:\\n        raise Stop(code)\\ndef digest(b):\\n    return sha256(b).hexdigest()\\ndef pin(h):\\n    return type(h) is str and re.fullmatch(\\\'[a-f0-9]{64}\\\',h) is not None\\ndef array(x,n,kind=\\\'f\\\'):\\n    a=np.asarray(x)\\n    need(a.dtype.kind in kind and a.shape==(n,) and np.isfinite(a).all(),\\\'vector\\\')\\n    return a\\ndef bit(x,n):\\n    a=array(x,n,\\\'bifu\\\')\\n    need(np.isin(a,(0,1)).all(),\\\'bit\\\')\\n    return a.astype(bool)\\ndef matrix_proof(M,n):\\n    need(M.shape==(20000,n) and M.dtype.kind in \\\'iu\\\',\\\'matrix-shape\\\')\\n    # Independent chunking. Never create another analysis stream or a full int64 matrix.\\n    g=np.random.Generator(np.random.PCG64(20261115))\\n    for j in range(0,len(M),250):\\n        need(np.array_equal(M[j:j+250],g.integers(0,n,(250,n))),\\\'matrix-order\\\')\\n    h=sha256()\\n    for j in range(0,2000,100):\\n        h.update(np.ascontiguousarray(M[j:j+100],dtype=\\\'<i8\\\').tobytes())\\n    return h.hexdigest()\\ndef unique(pairs):\\n    d=dict(pairs)\\n    need(len(d)==len(pairs),\\\'repeated-field\\\')\\n    return d\\ndef latest(receipts,arm):\\n    candidates=[x for x in receipts if x==arm or re.fullmatch(arm+r\\\'_(?:[2-9]|[1-9][0-9]+)\\\',x)]\\n    need(candidates and not any(x.startswith(arm+\\\'_\\\') and x not in candidates for x in receipts),\\\'receipt\\\')\\n    return max(candidates,key=lambda k:(len(k),k))\\ndef decode(blob,name,pin_sha,seed,subset,n):\\n    """One whole immutable buffer per member. Parse offsets, retain only approved vectors."""\\n    need(type(blob) is bytes and digest(blob)==pin_sha,\\\'member-sha\\\')\\n    edge=blob.find(b\\\'\\\\n\\\')\\n    need(edge>0,\\\'header\\\')\\n    h=json.loads(blob[:edge],object_pairs_hook=unique)\\n    need(h[\\\'seed\\\']==seed and h[\\\'version\\\']==1 and h[\\\'arm\\\']==name,\\\'member\\\')\\n    pos=edge+1\\n    seen=set()\\n    a={}\\n    for col,shape in h[\\\'arrays\\\']:\\n        need(col not in seen and type(shape) is list and all(type(k) is int and k>=0 for k in shape),\\\'layout\\\')\\n        seen.add(col)\\n        end=pos+8*math.prod(shape)\\n        need(end<=len(blob),\\\'length\\\')\\n        if col in subset:\\n            need(shape==[n],\\\'vector-shape\\\')\\n            v=np.frombuffer(blob,dtype=\\\'<f8\\\',count=n,offset=pos)\\n            need(np.isfinite(v).all(),\\\'nonfinite\\\')\\n            a[col]=v\\n        pos=end\\n    need(pos==len(blob) and set(a)==set(subset),\\\'missing-or-trailing\\\')\\n    return h,a\\n\',env)\n    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})\nP=unit_P()\ndef unit_D():\n    env=globals().copy()\n    exec(\'CHUNK_ROWS = 500\\ndef draw_means(M, X):\\n    """Per-draw means of each column of X over its finite entries, with multiplicity (womdr/draws.py Draws.sums)."""\\n    X = np.asarray(X, dtype=np.float64)\\n    if X.ndim == 1:\\n        X = X[:, None]\\n    R, n = M.shape\\n    fin = np.isfinite(X)\\n    V, F = np.where(fin, X, 0.0), fin.astype(np.float64)\\n    S, N = np.empty((R, X.shape[1])), np.empty((R, X.shape[1]))\\n    for r0 in range(0, R, CHUNK_ROWS):\\n        rows = M[r0:r0 + CHUNK_ROWS]\\n        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]\\n        C = np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)\\n        S[r0:r0 + len(rows)] = C @ V\\n        N[r0:r0 + len(rows)] = C @ F\\n    with np.errstate(divide=\\\'ignore\\\', invalid=\\\'ignore\\\'):\\n        return S / N\\ndef strict_band(d):\\n    """A95: linear 2.5% and 97.5% quantiles; NA if any draw is undefined (womdr/draws.py strict_band)."""\\n    d = np.asarray(d, dtype=np.float64)\\n    if not np.isfinite(d).all():\\n        return None\\n    q = np.quantile(d, [0.025, 0.975])\\n    return [float(q[0]), float(q[1])]\\ndef ding(T, Tb):\\n    """丁 for one model: T (10,) point differences, Tb (draws, 10).  Simultaneous band by the max statistic; the\\n    smallest of the ten with the A95 band of the per-draw minimum."""\\n    sd = Tb.std(axis=0, ddof=1)\\n    use = sd > 0\\n    z = np.abs(Tb[:, use] - T[use]) / sd[use]\\n    q = float(np.quantile(z.max(axis=1), 0.95)) if use.any() else 0.0\\n    bands = [[float(t - q * s), float(t + q * s)] if u else [float(t), float(t)] for t, s, u in zip(T, sd, use)]\\n    j = int(np.argmin(T))\\n    return dict(q=q, bands=bands, sd=sd, jmin=j, minband=strict_band(Tb.min(axis=1)))\\n\',env)\n    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})\nD=unit_D()\ndef registered(n):\n    """The shared scene draws, row-contiguous, one stream."""\n    rng = np.random.Generator(np.random.PCG64(20261115))\n    out = np.empty((20000, n), np.int16)\n    for k in range(0, 20000, 100):\n        out[k:k + 100] = rng.integers(0, n, size=(100, n))\n    return out\nGRADED = (\'W4\', \'W2\', \'W1\', \'W3\')\nCOLUMNS=(\'B\',\'W3\',\'W4\',\'N6_S0\',\'W2\',\'W1\',\'S_S0\',\'B_minus_W3\')\nCOLS=COLUMNS\nTEN = (\'N1|F0\', \'N2|F0\', \'N3|F0\', \'N4|F0\', \'N5|F0\', \'N6|F0\', \'N6-1se\', \'C|F0\', \'CG|F0\', \'M1\')\ndef check(ok,code):\n    if not ok:raise ValueError(code)\ndef read_w2(primary):\n    head=[\'line\',\'member\',\'unit\']+[k+x for k in COLS for x in (\'_mm\',\'_lower_mm\',\'_upper_mm\')]\n    head+=[\'state_\'+k for k in GRADED]+[\'Delta_mm\',\'m_mm\']\n    a=list(csv.reader(io.StringIO(primary.decode(\'utf8\')),delimiter=\'\\t\',strict=True))\n    check(len(a)==5 and a[0]==head,\'eight-columns\')\n    rows=[]\n    start=head.index(\'W2_mm\')\n    for member,row in zip((*map(str,SEEDS),\'joint\'),a[1:]):\n        check(row[:3]==[\'MTR-F\',member,\'mm\'] and len(row)==len(head),\'primary-member\')\n        parts=row[start:start+3]\n        check(all(math.isfinite(float(v)) and v==repr(float(v)) for v in parts),\'raw-cell\')\n        rows.append(tuple(float(v).hex() for v in parts))\n    return tuple(rows)\ndef anchor(rows,M,primary):\n    want=read_w2(primary)\n    per=[r.w for r in rows]\n    # joint.summarize L43-51, dual L70-74, never mean of per-seed intervals.\n    got=tuple(tuple(float(v).hex() for v in J.band(x,M))\n              for x in [*per,np.mean(per,axis=0)])\n    check(got==want,\'W2-bits\')\n    return got\nSEEDS=(20261006,20261007,20261008)\nS,N,G=\'S|F0\',\'N6|F0\',\'CG|F0\'\nFAMILY=(S,*TEN)\n\n"""Independent reader of one named column. No access to the primary decoder or arm map."""\nimport json,hashlib,struct\ndef source_cg(raw,seal,seed,version,index,formal,n,consumed):\n    def demand(x):\n        if not x:raise ValueError(\'source-CG\')\n    def pairs(seq):\n        obj={}\n        for key,value in seq:\n            demand(key not in obj)\n            obj[key]=value\n        return obj\n    demand(type(raw) is bytes and hashlib.sha256(raw).hexdigest()==seal)\n    start=raw.index(b\'\\n\')+1\n    h=json.loads(memoryview(raw)[:start].tobytes().decode(\'utf8\'),object_pairs_hook=pairs)\n    demand(h[\'version\']==1 and h[\'seed\']==seed and h[\'arm\']==version and h[\'index\']==index\n           and h[\'source\']==formal and h[\'unit\']==\'mm\' and h[\'gate\'][\'pass\'] is True)\n    cursor=start\n    found=None\n    names=set()\n    for label,dims in h[\'arrays\']:\n        demand(type(label) is str and label not in names and type(dims) is list)\n        names.add(label)\n        length=8\n        for size in dims:\n            demand(type(size) is int and size>=0)\n            length*=size\n        demand(cursor+length<=len(raw))\n        if label==\'CG|F0\':\n            demand(found is None and dims==[n] and length==n*8)\n            found=(cursor,length)\n        cursor+=length\n    demand(cursor==len(raw) and found is not None and len(consumed)==n*8)\n    pos,length=found\n    for offset in range(0,length,8):\n        demand(struct.unpack_from(\'<Q\',raw,pos+offset)==struct.unpack_from(\'<Q\',consumed,offset))\n    return pos,length,hashlib.sha256(consumed).hexdigest()\n\n"""Loaded after pinned_math and source_cg, within the memory-only stage."""\nimport base64\nST,AC,PR=\'F_statistics\',\'F_acted\',\'F_product\'\nPLAIN=\'C|F0\'\ndef u64(b):return base64.b64encode(b).decode(\'ascii\')\ndef raw64(s):return base64.b64decode(s,validate=True)\ndef verified(pack):\n    b=raw64(pack[\'bytes\'])\n    check(P.digest(b)==pack[\'pin\'],\'member-pin\')\n    return b\ndef role(rec,key):\n    k=rec[key][\'name\']\n    check(k==key or re.fullmatch(key+r\'_(?:[2-9]|[1-9][0-9]+)\',k),\'version\')\n    return k\ndef part(rec,key,cols,n):\n    z=rec[key]\n    b=verified(z)\n    h,x=P.decode(b,role(rec,key),z[\'pin\'],rec[\'seed\'],cols,n)\n    check(h[\'gate\'][\'pass\'] is True and h[\'index\']==rec[\'index\'] and h[\'source\']==rec[\'formal\'],\'member-batch\')\n    return h,x,b\ndef rows_of(job,arms,lead,prefix=None):\n    rows=[]\n    n=job[\'n\']\n    check(tuple(r[\'seed\'] for r in job[\'items\'])==SEEDS,\'seed-order\')\n    for rec in job[\'items\']:\n        seed=rec[\'seed\']\n        h,t,b=part(rec,ST,(\'baseline\',*arms),n)\n        j,a,_=part(rec,AC,(\'replaceable\',*arms),n)\n        check(h[\'gate\']==j[\'gate\'] and h[\'unit\']==\'mm\' and j[\'order_sha256\']==job[\'order\']\n              and rec[\'index\']==job[\'index\'],\'gate-order\')\n        if lead:\n            p,w,_=part(rec,PR,(\'W2\',),n)\n            check(h[\'gate\']==p[\'gate\'] and p[\'eps\']==job[\'tol\'],\'gate-eps\')\n            r=h[\'table\'][\'resampling\']\n            check(r[\'indices_sha256\']==prefix and r[\'replicates\']==2000 and r[\'scenarios\']==n,\'registered-prefix\')\n            check(np.array_equal(w[\'W2\'],t[S]-t[N]),\'W2-columns\')\n        own=P.bit(a[\'replaceable\'],n)\n        check(not rows or np.array_equal(own,rows[0].own),\'own-mask\')\n        flags={}\n        for name in arms:\n            on=flags[name]=P.bit(a[name],n)\n            check(not (on&~own).any() and np.array_equal(t[name][~on],t[\'baseline\'][~on]),\'closed\')\n            check(j[\'counts\'][name]==dict(acted=int(on.sum()),abstained=int((own&~on).sum()),\n                                            not_replaceable=int((~own).sum())),\'flags\')\n        if PLAIN in flags:check(np.array_equal(flags[PLAIN],own),\'C-mask\')\n        if \'M1\' in flags:check(np.array_equal(flags[\'M1\'],flags[N]),\'M1-mask\')\n        rows.append(SimpleNamespace(t=t,seed=seed,own=own,acted=flags,stat=b,\n                                    h=h,w=w[\'W2\'] if lead else None))\n    return rows\n\ndef paired(M,U,top,sub):\n    x=np.mean(np.stack(top),axis=0)-np.mean(np.stack(sub),axis=0)\n    z=np.where(U,x,np.nan)\n    check(int(U.sum())>4 and np.isfinite(x).all(),\'pair-support\')\n    draws=D.draw_means(M,z)[:,0]\n    return dict(point=float(np.nanmean(z)),ordinary95=D.strict_band(draws)),draws\n\ndef first(job):\n    n=job[\'n\']\n    check(4<n<=32768 and job[\'tol\']==1e-7,\'registration\')\n    M=registered(n)\n    prefix=P.matrix_proof(M,n)\n    rows=rows_of(job,(S,N,PLAIN,G),True,prefix)\n    primary=verified(job[\'main\'])\n    bits=anchor(rows,M,primary)\n    actual=[r.t[\'CG|F0\'] for r in rows]\n    source=[]\n    for r,rec,sub in zip(rows,job[\'items\'],actual):\n        # Compare the actual right-hand operand, including every sign bit.\n        check(sub.dtype==np.dtype(\'<f8\') and sub.shape==(n,),\'operand\')\n        sub.flags.writeable=False\n        pos,size,pin=source_cg(r.stat,rec[ST][\'pin\'],r.seed,rec[ST][\'name\'],job[\'index\'],\n                               rec[\'formal\'],n,sub.tobytes())\n        closed=r.own&~r.acted[G]\n        nclosed=int(closed.sum())\n        distinguishes=bool(np.any(r.t[PLAIN][closed]!=r.t[\'baseline\'][closed]))\n        source.append(dict(seed=r.seed,offset=pos,length=size,operand=pin,cg_closed=nclosed,\n                           identity=\'first-acceptance+closed\' if distinguishes else \'first-acceptance-only\'))\n    allw=np.ones(n,bool)\n    top=[r.t[S] for r in rows]\n    cg,y=paired(M,allw,top,actual)\n    control,z=paired(M,allw,top,[r.t[N] for r in rows])\n    check(cg[\'ordinary95\'] is not None and control[\'ordinary95\'] is not None,\'pair-band\')\n    ref=list(map(float.fromhex,bits[-1]))\n    check(all(math.isfinite(v) and abs(v-a)<=job[\'tol\'] for v,a in\n              zip([control[\'point\'],*control[\'ordinary95\']],ref)),\'same-route-W2\')\n    result=dict(support=\'all\',contrast=\'S|F0-CG|F0\',n=n,unit=\'mm\',**cg,\n                verified_W2_cells=12,same_route_W2=True,source=source)\n    reuse=dict(cg=cg,control=control,cg_draws=u64(y.astype(\'<f8\').tobytes()),\n               control_draws=u64(z.astype(\'<f8\').tobytes()),prefix=prefix,\n               stream=P.digest(memoryview(M).cast(\'B\')))\n    return result,reuse\n\nimport types\nbr_env=dict(np=np,P=P)\nexec(\'from fractions import Fraction\\nneed=P.need\\nS=\\\'S|F0\\\'\\nD=\\\'Sdonor|F0\\\'\\ndef mean_seed(x):\\n    y=np.stack(x)\\n    need(y.ndim==2,\\\'seed-axis\\\')\\n    return y.mean(axis=0)\\n\\ndef reduction(M,Y,masks):\\n    """Paired columns on each mask. The denominator is the draw\\\'s actual mass."""\\n    n=M.shape[1]\\n    need(Y.ndim==2 and Y.shape[0]==n and np.isfinite(Y).all(),\\\'draw-input\\\')\\n    X=np.column_stack([np.column_stack((Y*m[:,None],m.astype(float))) for m in masks])\\n    out=np.empty((len(M),len(masks),Y.shape[1]+1))\\n    for j in range(0,len(M),100):\\n        b=M[j:j+100].astype(np.int64,copy=False)\\n        idx=b+np.arange(len(b))[:,None]*n\\n        counts=np.bincount(idx.ravel(),minlength=b.size).reshape(b.shape)\\n        out[j:j+len(b)]=(counts@X).reshape(len(b),len(masks),-1)\\n    need(np.isfinite(out).all(),\\\'sum\\\')\\n    masses=out[:,:,-1]\\n    return out[:,:,:-1],masses\\n\\ndef ratio(x,n):\\n    return np.divide(x,n,out=np.full_like(x,np.nan,dtype=float),where=np.asarray(n)>0)\\n\\ndef result(point,draws,n):\\n    need(point is None or np.isfinite(point),\\\'point\\\')\\n    defined=np.isfinite(draws)\\n    good=bool(defined.all())\\n    return dict(point=float(point) if point is not None else None,n=int(n),\\n                A95=list(map(float,np.quantile(draws,[.025,.975]))) if good and point is not None else None,\\n                missing=None if good and point is not None else (\\\'empty_support\\\' if not n else \\\'empty_draw\\\'))\\n\\ndef agree(a,b,code,eps):\\n    need(np.allclose(a,b,rtol=0.,atol=eps,equal_nan=True),code)\\ndef exact(x):\\n    return Fraction.from_float(float(x))\\n\\ndef paired_point(st,dt,m):\\n    # Compute separately from the two raw arms, with no subtraction of rounded displays.\\n    K=len(st)*int(m.sum())\\n    if not K:\\n        return None,None,None\\n    s=sum((exact(x) for y in st for x in y[m]),Fraction())/K\\n    d=sum((exact(x) for y in dt for x in y[m]),Fraction())/K\\n    p=sum((exact(x)-exact(y) for a,b in zip(st,dt) for x,y in zip(a[m],b[m])),Fraction())/K\\n    need(p==s-d,\\\'donor-exact\\\')\\n    return float(p),float(s),float(d)\\n\\ndef donor(rows,own,M,eps,primary,passes):\\n    masks=(np.ones(len(own),bool),own)\\n    st=[t[S] for inc,on,t,j in rows]\\n    dt=[t[D] for inc,on,t,j in rows]\\n    paired=mean_seed([x-y for x,y in zip(st,dt)])\\n    z,count=reduction(M,paired[:,None],masks)\\n    values={}\\n    for i,(key,m) in enumerate(zip((\\\'all\\\',\\\'own\\\'),masks)):\\n        p,s,d=paired_point(st,dt,m)\\n        if p is not None:\\n            agree(p,paired[m].mean(),\\\'donor-direct\\\',eps)\\n        sample=ratio(z[:,i,0],count[:,i])\\n        values[key]=dict(paired=result(p,sample,m.sum()),S_mm=s,Sdonor_mm=d,\\n                         independent_S=\\\'not_evidenced\\\',independent_Sdonor=\\\'not_evidenced\\\')\\n    if primary is not None:\\n        # This is mtr_parent29\\\'s repr(float()) point, never a value rounded for display.\\n        member=\\\'joint\\\' if len(passes)>1 else str(passes[0])\\n        need(set(primary)=={\\\'member\\\',\\\'line\\\',\\\'unit\\\',\\\'column\\\',\\\'raw\\\'} and\\n             (primary[\\\'member\\\'],primary[\\\'line\\\'],primary[\\\'unit\\\'],primary[\\\'column\\\'])==\\n             (member,\\\'MTR-F\\\',\\\'mm\\\',\\\'S_S0_mm\\\'),\\\'main-column\\\')\\n        ref=float(primary[\\\'raw\\\'])\\n        # Reproduce the original strided column reduction of the 8-column matrix.\\n        block=np.zeros((len(st[0]),8))\\n        block[:,6]=mean_seed(st)\\n        orig=float(block[:,6].mean())\\n        need(primary[\\\'raw\\\']==repr(ref) and orig.hex()==ref.hex(),\\\'main-point\\\')\\n        values[\\\'all\\\'][\\\'independent_S\\\']=\\\'matched_original_point\\\'\\n    return values\\n\',br_env)\nborrowed=br_env["donor"]\n\n"""Same M, same masks. Only the approved all-window native upper and two paired borrowed-arm rows."""\ndef native_h(rows,job,prefix):\n    summary=json.loads(verified(job[\'stats\']),object_pairs_hook=P.unique)\n    check(summary[\'line\']==\'MTR-F\' and summary[\'seeds\']==list(SEEDS)\n          and summary[\'beside_the_tables\'][\'passers\']==list(SEEDS)\n          and summary[\'small_cells\']==\'n <= 4: n only\',\'H-summary\')\n    per=[]\n    for r,a in zip(rows,job[\'items\']):\n        table=summary[\'gates\'][str(r.seed)]\n        source=r.h[\'table\']\n        sampling=table[\'resampling\']\n        check(sampling==source[\'resampling\'] and sampling[\'replicates\']==2000\n              and sampling[\'scenarios\']==job[\'n\'] and sampling[\'indices_sha256\']==prefix,\'H-draws\')\n        check(not a[\'held_h\'] and table[\'H\']==source[\'H\'],\'H-identity\')\n        x=table[\'H\']\n        check(x[\'n\']==job[\'n\'] and type(x[\'ci95\']) is list and len(x[\'ci95\'])==2\n              and all(type(y) in (float,int) and math.isfinite(y) and y>=0 for y in [x[\'mean\'],*x[\'ci95\']])\n              and x[\'ci95\'][0]<=x[\'ci95\'][1],\'H-form\')\n        per.append(dict(seed=r.seed,mean=x[\'mean\'],existing95=x[\'ci95\']))\n    return dict(support=\'all\',basis=\'native_single_swap\',unit=\'mm\',seed=per,\n                joint_mean=math.fsum(v[\'mean\'] for v in per)/len(SEEDS),joint95=None)\n\ndef tail(job):\n    n=job[\'n\']\n    # Reconstruct the identical deterministic index matrix as scratch in this child.\n    R=job[\'reuse\']\n    M=registered(n)\n    check(P.digest(memoryview(M).cast(\'B\'))==R[\'stream\'],\'draw-reuse\')\n    seen={}\n    for r in job[\'items\']:\n        sets=[]\n        for a in (ST,AC):\n            b=verified(r[a])\n            h=json.loads(b[:b.index(b\'\\n\')],object_pairs_hook=P.unique)\n            sets.append({x[0] for x in h[\'arrays\']})\n        seen[r[\'seed\']]=sets[0]&sets[1]\n    arms=tuple(k for k in TEN if all(k in x for x in seen.values()))\n    missing={k:[s for s,x in seen.items() if k not in x] for k in TEN if k not in arms}\n    check({N,G,PLAIN}<=set(arms),\'fixed-core\')\n    check(all(\'Sdonor|F0\' in columns for columns in seen.values()),\'donor-required\')\n    rows=rows_of(job,(S,*arms,\'Sdonor|F0\'),False)\n    h=native_h(rows,job,R[\'prefix\'])\n    own=rows[0].own\n    out={}\n    allw=np.ones(n,bool)\n    top=[r.t[S] for r in rows]\n    for sup,u in [(\'all\',allw),(\'own\',own)]:\n        size=int(u.sum())\n        if size<=4:\n            out[sup]={\'n\':size}\n            continue\n        counts=[]\n        for r,rec in zip(rows,job[\'items\']):\n            counts.append(dict(seed=r.seed,acted={k:int((r.acted[k]&u).sum())\n                       if k not in rec[\'restricted\'] else None for k in (S,N,G)}))\n        def mean(a):return float(np.nanmean(np.where(u,np.mean(np.stack(a),axis=0),np.nan)))\n        levels={}\n        for k in (S,*arms):\n            inc=[r.t[k]-r.t[\'baseline\'] for r in rows]\n            check(all(np.isfinite(d).all() for d in inc),\'increments\')\n            levels[k]=dict(native=mean([r.t[k] for r in rows]),increment=mean(inc))\n        pairs={}\n        cols=[]\n        for k in arms:\n            if sup==\'all\' and k in (G,N):\n                label=\'cg\' if k==G else \'control\'\n                v=R[label].copy()\n                y=np.frombuffer(raw64(R[label+\'_draws\']),dtype=\'<f8\')\n                check(y.shape==(20000,) and np.isfinite(y).all(),\'reused-distribution\')\n            else:v,y=paired(M,u,top,[r.t[k] for r in rows])\n            pairs[k]=v\n            cols.append(y)\n        T=np.array([pairs[k][\'point\'] for k in arms])\n        tb=np.column_stack(cols)\n        check(np.isfinite(T).all(),\'family-points\')\n        undef=int((~np.isfinite(tb).all(axis=1)).sum())\n        if undef:\n            check(all(x[\'ordinary95\'] is None for x in pairs.values()),\'same-support\')\n            q=None\n            bands=[None]*len(arms)\n        else:\n            d=D.ding(T,tb)\n            q,bands=d[\'q\'],d[\'bands\']\n            check(math.isfinite(q) and np.isfinite(bands).all() and len(bands)==len(arms),\'family\')\n        for k,z in zip(arms,bands):pairs[k][\'simultaneous95\']=z\n        out[sup]=dict(n=size,arms=levels,counts=counts,comparison_order=list(arms),\n                      coverage=0 if undef else len(arms),undefined_draws=undef,\n                      critical=q,pairs=pairs)\n    shares={k:out[\'all\'][\'arms\'][k][\'native\']/h[\'joint_mean\'] if h[\'joint_mean\'] else None for k in (S,N,G)}\n    primary=verified(job[\'main\'])\n    raw=primary.decode(\'ascii\').splitlines()\n    header=raw[0].split(\'\\t\')\n    check(header.count(\'S_S0_mm\')==1 and header.index(\'S_S0_mm\')==21,\'S-column\')\n    ref=raw[-1].split(\'\\t\')\n    column=dict(member=ref[1],line=ref[0],unit=ref[2],column=\'S_S0_mm\',raw=ref[21])\n    support_rows=[(None,None,r.t,None) for r in rows]\n    donor=borrowed(support_rows,own,M,job[\'tol\'],column,SEEDS)\n    for key in (\'all\',\'own\'):\n        item=donor[key]\n        check(item[\'paired\'][\'n\']==out[key][\'n\'],\'borrowed-mass\')\n        if out[key][\'n\']<=4:donor[key]={\'n\':out[key][\'n\']}\n    return dict(unit=\'mm\',n_replaceable=int(own.sum()),missing=missing,by_support=out,\n                H=h,native_share_all=shares,donor=donor),None\n'}
"""In foreground only, authenticated original run. Accepted admin namespace is A."""
import os,sys,re,stat,math,hashlib,json,base64,time
from pathlib import Path
from types import SimpleNamespace
H=hashlib.sha256
def require(x,reason):
    if not x:raise ValueError(reason)
def digest(b):return H(b).hexdigest()
def wire(x):return json.dumps(x,allow_nan=False,sort_keys=True,separators=(',',':')).encode('ascii')
def packed(b):return dict(bytes=base64.b64encode(b).decode(),pin=digest(b))
def dedup(pairs):
    d=dict(pairs)
    require(len(d)==len(pairs),'duplicate')
    return d
def js(data):return json.loads(data,object_pairs_hook=dedup)
PIN_MAIN='c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b'
PIN_HELD='3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb'
PIN_RECEIVED='001b047a98bd2e2261c0dacbf1cb73839f5243454d69375a535590f4dd14dc68'
REF='8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7'
SPARE='/mnt/evo/thsxw/mtr_womd_first_read_run1_spare/mtr_womd_first_read_run1'
KINDS=('F_statistics','F_acted','F_product')
STATS=A.FOLDER+'/MTR_F_STATISTICS_PRIVATE.json'
STEPS=(('2026-12-26T21:29:46+0800',3558.7,5347),
       ('2026-12-26T23:16:45+0800',3888.9,5490),
       ('2026-12-27T00:19:14+0800',3748.8,5389))
def official():
    return dict(n=5858,main=PIN_MAIN,listing=PIN_HELD,received=PIN_RECEIVED,ref=REF,tol=1e-7)

def dirs(seed,locations):
    require(type(locations) is list and 1<=len(locations)==len(set(locations)),'folders')
    stage=None
    for i,name in enumerate(locations):
        par,leaf=name.rsplit('/',1)
        require(par in [f'{p}/records_{seed}' for p in (A.ROOT,SPARE)],'record-root')
        if i==0:
            require(par==f'{A.ROOT}/records_{seed}' and re.fullmatch('stage_[0-9]{2,}',leaf),'stage')
            stage=int(leaf[6:])
            require(stage>0 and leaf=='stage_%02d'%stage,'stage-number')
        else:
            m=re.fullmatch(r'finish_([0-9]{2,})(?:_of_([0-9]{2,}))?',leaf)
            require(m and int(m[1])>0 and leaf=='finish_%02d'%int(m[1])+('' if stage==1 else '_of_%02d'%stage),'finish')
    return locations

def front(store,policy):
    # Check all administrative evidence before resolving any vector file.
    ordered=[]
    idx=None
    for s,step in zip(A.SEEDS,STEPS):
        def admin(name):
            return A.parse(store.read(A.ROOT+'/admin/'+name+'.json'))
        pre=admin('PRELABEL_%d'%s)
        require(pre['release']==A.RELEASE and pre['seed']==s and pre['windows']==policy['n']
                and A.digest(pre['index']),'prelabel')
        if idx is None:idx=pre['index']
        require(idx==pre['index'],'cross-index')
        e=admin('EXIT_%d_01'%s)
        require(type(e['rc']) is int and e['rc']==0 and (e['at'],e['seconds'],e['peak_mb'])==step
                and A.digest(e['out']) and e['out']!=digest(b'') and e['err']==digest(b''),'seed-exit')
        c=admin('CHECK_%d_01'%s)
        z=admin('HANDED_%d'%s)
        lines=c['out'].splitlines()
        require(type(c['rc']) is int and c['rc']==0 and not c['err'] and len(lines)>=2
                and lines[0]=='seed %d, %d windows, gate passed'%(s,policy['n'])
                and lines[-1]=='F ACCEPTED, C accepted'
                and all(x.startswith('HELD ') for x in lines[1:-1]),'seed-check')
        require(z['seed']==s and z['release']==A.RELEASE and z['folders']==c['folders']
                and z['closed']=='by the process of the read' and z['judged']=='none'
                and type(z['acceptance']) is int and z['acceptance']==0
                and z['open']==[] and not z['differs'],'handover')
        h=z['handed']
        require(h['seed']==s and h['index']==idx and A.digest(h['receipts']['F']),'handed-index')
        names={}
        for key in KINDS:
            candidates=[v for v in h['receipts'] if v==key or v.startswith(key+'_')]
            # The prior administrative record names exactly these unsuffixed versions.
            require(candidates==[key] and A.digest(h['receipts'][key])
                    and not any(v==key or v.startswith(key+'_') for v in h['unrecorded']),'last-version')
            names[key]=h['receipts'][key]
        held=[line for line in lines[1:-1] if line.startswith(('HELD F_acted:','HELD F_statistics:','HELD F_product:'))]
        require(not any(line.startswith('HELD F_acted: replaceable') for line in held),'held-support')
        held_h=any(line=='HELD F_statistics: H' or line.startswith('HELD F_statistics: H ') for line in held)
        # Only propagate an administrative count restriction, never a reason text.
        restricted=[k for k in ('S|F0','N6|F0','CG|F0') if any(
                    line.startswith('HELD F_acted: '+k+' ') for line in held)]
        ordered.append(dict(seed=s,index=idx,formal=h['receipts']['F'],pins=names,
                            folders=dirs(s,z['folders']),restricted=restricted,held_h=held_h))
    memo={}
    def get(path):
        require(path==A.ORDER[len(memo)],'order')
        if path==A.MAIN:
            step=memo[A.STEP]
            held=A.listing(step['out'])
            t=('field\tcategory\n'+''.join(a+'\t'+b+'\n' for a,b in held)).encode('ascii')
            require(digest(t)==policy['listing'] and step['pins']['primary']==policy['main'],'prior-identity')
            for rec in ordered:
                for key in KINDS:
                    rec[key]=dict(name=key,path=store.locate(rec['folders'],key))
        raw=store.read(path)
        memo[path]=A.parse(raw) if path!=A.MAIN else raw
        return raw
    previous=A.packet(get)
    require(digest(previous)==policy['received'],'prior-output')
    store.same()
    return ordered,idx,packed(memo[A.MAIN]),memo[A.STEP]['pins']['statistics']

def collect(store,policy):
    ordered,idx,main,stats=front(store,policy)
    order=None
    for r in ordered:
        for k in KINDS:
            raw=store.read(r[k]['path'])
            require(digest(raw)==r['pins'][k],'receipt-digest')
            h=js(raw[:raw.index(b'\n')])
            require(h['seed']==r['seed'] and h['version']==1 and h['arm']==k and h['source']==r['formal']
                    and h['index']==idx and h['gate']['pass'] is True,'vector-header')
            if k=='F_acted':
                if order is None:order=h['order_sha256']
                require(A.digest(order) and order==h['order_sha256'],'cross-order')
            r[k].update(packed(raw))
    store.same()
    return dict(n=policy['n'],tol=policy['tol'],main=main,order=order,index=idx,items=ordered),stats

class Disk:
    """No directory listing, no retry. Resolve only named members of accepted folders."""
    def __init__(self):
        self.reads={}
        self.files={}
        self.positions={}
    def stamp(self,name,optional=False):
        p=Path(name)
        base=next((b for b in (A.ROOT,SPARE) if name.startswith(b+'/')),None)
        require(base and str(p)==name and '..' not in p.parts,'scope')
        for d in p.parents:
            t=d.lstat()
            require(stat.S_ISDIR(t.st_mode),'component')
            if str(d)==base or str(d).startswith(base+'/'):
                require(t.st_uid==1000090 and stat.S_IMODE(t.st_mode)==0o700,'directory')
        try:t=p.lstat()
        except FileNotFoundError:
            if optional:return None
            raise
        require(stat.S_ISREG(t.st_mode) and t.st_uid==1000090 and stat.S_IMODE(t.st_mode)==0o600 and
                t.st_nlink==1 and 0<t.st_size<=64*1024*1024 and p.resolve(strict=True)==p,'private-file')
        if name in A.ORDER or name==STATS:
            require(A.LOW<=t.st_mtime_ns<A.HIGH and A.LOW<=t.st_ctime_ns<A.HIGH,'joint-time')
        return self.identity(t)
    def identity(self,t):
        return t.st_dev,t.st_ino,t.st_uid,t.st_mode,t.st_nlink,t.st_size,t.st_mtime_ns,t.st_ctime_ns
    def locate(self,folders,k):
        require(k in KINDS,'arm')
        hits=[]
        for d in folders:
            name=d+'/'+k
            current=self.stamp(name,True)
            self.positions[name]=current
            if current is not None:hits.append(name)
        require(len(hits)==1,'position')
        return hits[0]
    def read(self,name):
        require(name not in self.reads,'repeat')
        before=self.stamp(name)
        require(self.positions.get(name,before)==before,'route-drift')
        with os.fdopen(os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC),'rb') as f:
            require(self.identity(os.fstat(f.fileno()))==before,'descriptor')
            raw=f.read(before[5]+1)
            require(len(raw)==before[5] and self.identity(os.fstat(f.fileno()))==before,'changed')
        self.files[name]=before
        self.reads[name]=digest(raw)
        return raw
    def same(self):
        for name,old in self.positions.items():require(self.stamp(name,True)==old,'position-drift')
        for name,old in self.files.items():require(self.stamp(name)==old,'member-drift')

"""One foreground visit. Only this supervisor has the store. No network or file writer."""
import subprocess
def stamp():
    return time.time_ns()
def send(kind,code,value,prior):
    body=wire(dict(version=1,kind=kind,contract=CONTRACT,release=A.RELEASE,previous=prior,
                   process=code,payload=value))
    data=b'SC27 %d %s\n'%(len(body),digest(body).encode())+body+b'\n'
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    return digest(data)

CHILD="""import sys,json,os,time
try:
    code,phase,job=json.loads(sys.stdin.buffer.read())
    frame={}
    exec(compile(code,'<checked-stage>','exec'),frame)
    out=frame[phase](job)
    sys.stdout.buffer.write(json.dumps(out,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii'))
    sys.stdout.buffer.flush()
except BaseException as e:
    key=str(e) if type(e) is ValueError else ''
    if key not in ('source-CG','closed','W2-columns','W2-bits','same-route-W2','H-identity','donor-required','gate-order','rolled-back'):key='stage-error'
    sys.stderr.buffer.write(key.encode('ascii'))
    sys.exit(73)
"""
def worker(kind,job):
    code=PROGRAMS[kind]
    b=wire([code,kind,job])
    before=stamp()
    p=subprocess.Popen([sys.executable,'-IB','-c',CHILD],stdin=subprocess.PIPE,
                       stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    out,err=p.communicate(b)
    rc=p.wait()
    proof=dict(pid=p.pid,started=before,ended=stamp(),rc=rc,program=digest(code.encode()),
               input=digest(b),output=digest(out),stderr=digest(err))
    if rc or err:
        return proof,None,None
    result,reuse=js(out)
    require(wire([result,reuse])==out and type(result) is dict,'worker-output')
    return proof,result,reuse

def visit(store,policy):
    previous='0'*64
    phase='front'
    try:
        job,stats=collect(store,policy)
        require(len(store.reads)==25,'first-reads')
        phase='first'
        proof,result,reuse=worker('first',job)
        if result is None:
            send('first-failed',proof,None,previous)
            return 81
        require(result['verified_W2_cells']==12 and result['same_route_W2'] is True
                and result['n']==policy['n'] and reuse['cg']['point']==result['point']
                and reuse['cg']['ordinary95']==result['ordinary95'],'first-verdict')
        store.same()
        previous=send('first',proof,dict(row=result,files=list(store.reads.items()),
                      index=job['index'],order=job['order'],reference=policy['ref'],
                      main=policy['main'],holds=policy['listing'],statistics=stats),previous)
        phase='tail'
        # This is the only extra member, and is inaccessible until first commit.
        last=store.read(STATS)
        require(digest(last)==stats and len(store.reads)==26,'summary')
        job.update(stats=packed(last),reuse=reuse)
        for r in job['items']:del r['F_product']
        proof,result,unused=worker('tail',job)
        if result is None:
            send('tail-failed',proof,None,previous)
            return 82
        require(unused is None,'tail-output')
        store.same()
        send('tail',proof,dict(tables=result,extra=[STATS,stats]),previous)
        return 0
    except BaseException:
        send(phase+'-aborted',None,None,previous)
        return 83

def station():
    import pwd,platform,resource
    require(os.uname().nodename=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
            and pwd.getpwuid(1000090).pw_name=='thsxw' and not os.getenv('CUDA_VISIBLE_DEVICES'),'identity')
    require(sys.flags.isolated and sys.dont_write_bytecode and sys.executable==INTERPRETER
            and platform.python_version()=='3.10.22','runtime')
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    # This code is loaded only under the separate approved resource check.
    import numpy
    require(numpy.__version__=='2.2.6','numpy')
    return visit(Disk(),official())

# Executed once in the original interpreter. No access to the store or alternate paths.
EXPECTED_EXECUTABLE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
def resource_entry():
    try:
        actual=hashlib.sha256()
        with open('/proc/self/exe','rb') as f:
            for chunk in iter(lambda:f.read(1024*1024),b''):
                actual.update(chunk)
        if actual.hexdigest()!=EXPECTED_EXECUTABLE:return 91
    except BaseException:
        return 91
    try:
        with open('/proc/meminfo','rb') as f:
            fields=[line for line in f if line.startswith(b'MemAvailable:')]
        if len(fields)!=1:return 92
        field=re.fullmatch(rb'MemAvailable:[ \t]+([0-9]+)[ \t]+kB[ \t]*\n?',fields[0])
        if not field or int(field[1])<2*1024*1024:return 92
    except BaseException:
        return 92
    try:
        if len(os.sched_getaffinity(0))<1:return 93
    except BaseException:
        return 93
    return station()
if __name__=='__main__':
    try:status=resource_entry()
    except BaseException:status=85
    sys.exit(status)
SC_VISIT_27
