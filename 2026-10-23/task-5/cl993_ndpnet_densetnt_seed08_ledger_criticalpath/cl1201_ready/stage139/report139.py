import hashlib,sys,csv
from pathlib import Path
p=Path(__file__).resolve().parent
r=p/'records'; w=p.parent; root=Path.cwd()
def local(x):return 'T5\\'+str(x.relative_to(root))
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
files=[r/sys.argv[1],r/'MEASUREMENTS_139.tsv',r/'two.json',r/'p1.json',r/'p2.json',p/'src/read139.py',p/'src/numerical139.sh',r/'CL1220_139_active.tsv',r/'sums139',r/'verify139.txt',r/'pre139.txt',r/'start139.txt',p/'logs/native.tar.txt',p/'logs/runtime.tar.gz.txt',p/'logs/bundle139.tar.txt',r/'relay_inventory.tsv',r/'cleanup139.txt',r/'cl1201_sendenv133_15103600.metadata',r/'env133.sha256',r/'common139.txt',r/'localdeps.txt',r/'site01.txt',p/'aggregate139.py',w/'formal_s0_20261008.npz',w/'formal_s0_20261008.json',root/'cl1246_recovery_queue/SUPPLEMENT_CL1246A_NDPNET_139_D_RELAY_r3.md',root/'cl1220_multiobj_readiness_and_deployment/DEPLOYMENT_RULE_CL1220.md',w/'REPORT_CL1201_NUMERICAL_133_139_r2.md',w/'sendenv133.sh',r/'unpack01.txt',r/'cl1201_pull118_15101614.metadata',p/'relay_inventory.py',p/'pack139.py',r/'origin139.tsv',p/'site_table.py',root/'cl1201_dispatch_ndpnet_08_noise_on_133_139/DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md']
rows=list(csv.DictReader(files[1].open(),delimiter='\t'))
table='\n'.join('| '+' | '.join(row[k] for k in ['comparison','rows','xy_equal','scores_equal','combined_equal_rows','changed_top','over_1e-3_60'])+' | [C02] |' for row in rows)
body=f"""# CL1201 section 3 | NDPNet 20261008 | Independent 139 diagnostic
Tier 1 - A mistaken equivalence decision could affect production. Hold production and retain the measurements.
Action: read-only

## Diagnostic results

The original 243 S0 reference was already staged [C24][C25]. The same two windows and both S0 passes ran in a single tmux sequence on 139 [C01][C07][C12][C36][C41]. The terminal record binds the three JSON files [C03][C04][C05][C23]. Full precision maxima for 60 frames, 30 frames and scores, plus both exceedance counts, are in [MEASUREMENTS_139.tsv](stage139/records/MEASUREMENTS_139.tsv) [C02][C23].

| Pair | Rows | Equal XY | Equal scores | Equal combined | Changed first choice | Above 1e-3 m over 60 frames | Evidence |
|---|---|---|---|---|---|---|---|
{table}

The reporting copy compares integer indices by value, all six modes across 60 frames and all six scores as corresponding little-endian float64 bytes. The prior mixed-width index byte counter is excluded. Separate coordinate and score counts are shown alongside the combined count [C06][C28]. N1 covers 589 keys. N2 covers 653 keys for identity and value checks, with only the two S0 keys compared numerically against own S0 [C03][C06]. No inference about full action equivalence [N01].

The cross-host discrepancy remains a hold under the owner instruction. Tolerance and exact agreement are separate. The results are diagnostic only [C02][C26][N01].

## Deployment and relay

The executor verified 27274 entries on 139, with 27274 matches, zero missing, zero conflicts and zero unchecked within the manifest. The active site table, dependency manifest, verification time with offset and start receipt are retained [C08][C09][C10][C11][C12][C27][C34][C35][C39][C40]. Selected libraries came from 133. Matching libraries and separately pinned interpreter and host packages were used in place on 139. No whole-environment equality is claimed [C11][C19][C20][C21][C22][C33][N01].

The runtime from 133 to D was 2186549141 compressed bytes before base64. Its entire local relay record including encoding and metadata occupied 2916829310 bytes [C14][C16][C18][C29]. The earlier estimate used a different compression level [C28][C29][N01]. From D to 139 the input, runtime and bundle were 2661324800, 2186549141 and 170475520 bytes. Together these were 5018349461 bytes before transport overhead [C13][C14][C15]. Keep PC and server time stamps separate. Extraction warned of future modification times on sums139 and read139.py. The subsequent content checks matched [C10][C15][C30][N01].

At the owner's request six verified PC relay copies were removed, totaling 5580463061 bytes. The inventory retains full file digests. The two encoded streams retain metadata with payload placeholders. Original server files were left in place [C16][C17][C18][C31][C32][N01].

```claims
"""
for i,x in enumerate(files,1):body+=f'C{i:02d} | sha | {local(x)} | {sha(x)}\n'
body+=f"""N01 | nocode | Owner instructions, operational notes and scope limits
C39 | output | {local(files[9])} | regex ^MATCH 27274 | exactly 1
C40 | output | {local(files[7])} | regex MATCH | exactly 27274
C41 | output | {local(files[0])} | regex ^JOB_END rc=0 | exactly 1
```
"""
out=w/'REPORT_CL1201_NUMERICAL_139.md'
with out.open('x',encoding='utf8',newline='\n') as f:f.write(body)
print(sha(out))
