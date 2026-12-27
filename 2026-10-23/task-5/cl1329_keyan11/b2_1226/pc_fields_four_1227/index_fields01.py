from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'DISPATCH_WOMD_FOUR_FIELDS_PC_20261227.md','d8a3c643781cbd3e06669b2147f6bb9ea42314d9104a1131a4e1a020a91931f6','10061f52143297c279d459be5430ad90d612c05c81e835c8c31249b92709e301')
import re
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked_bytes(k):
    path,h=pins[k]
    ck('present '+k+' '+str(path.relative_to(T)),path.is_file(),True)
    b=path.read_bytes()
    ck(k+' sha',hashlib.sha256(b).hexdigest(),h)
    return b

# Static software locators only. Do not import or run the source.
index={
 "C17": "265:repl;266:common;314:menu;315:keys_of",
 "C18": "227:outside;228:top1;232:R order;248:N6_abstain;252:S_abstain;264:S_action;268:rb[p];312:per_fold;313:acted_counts;325:scenario_id;328:action_ids;333:L_w;335:S_F0_action_row;349:R.index;414:WF_ARMS;415:duals;421:x[0];422:wf_expected;430:x[1];450:increment_nonzero;469:inner_U;619:canon;630:fold_of",
 "C19": "103:PARAM_ARMS;705:speed_layers;711:decile_cuts;714:stratum_p10;971:outer_fold;1059:vk;1074:hist;1126:first_donor;1134:day_index;1135:no_speed_read",
 "C20": "125:donor;129:score_menu;165:residuals;173:Etil;204:pred;224:chC;226:chG;231:repl.copy;288:chooser;291:SS;292:isfinite;293:jch;300:actD;306:n6_fit;327:n6_lookup;342:n6_corr;367:chooser;374:c6_out;444:n6_fixed",
 "C21": "94:svd;98:median;123:has;124:kappa;154:lam;168:best_first;171:sub[j];243:first_donor",
 "C22": "15:y0 - c",
 "C23": "26:searchsorted;74:argmax",
 "C24": "50:isfinite",
 "C25": "224:chC;226:chG;293:jch;300:actD;374:c6_out;442:per_fold;443:donor_choice",
 "C105": "26:frozenset;31:frozenset;52:acted",
 "C13098": "206:replacement6;224:design;235:S_action;241:ordered_ids_sha256;242:fold_sha;333:donor_indices;338:rows",
 "C13152": "162:gate;172:F0-29;175:C_eval;177:other_totals;186:abstain;204:C_eval_minus_S0_mm;206:C_F0_total_mm;219:S_F0_action_row;233:arms;235:duals;236:arms;244:bijection;247:fold",
 "C216": "185:key-fold;191:outside;200:plain",
 "C507": "116:resolve_origin;134:ids_digest;135:fold_of;143:read_once;150:rows;153:read_once;160:row-order;162:row-fold;165:Bound",
 "C13044": "100:sealed;108:order_folds_sha;109:extract"
}
n=0
for key,spec in index.items():
    lines=checked_bytes(key).decode("utf-8-sig").splitlines()
    for part in spec.split(';'):
        num,token=part.split(':',1)
        line=lines[int(num)-1]
        ck(key+' L'+num+' field', token if token in line else '(absent)',token)
        n+=1
print('source files',len(index),'locations',n,'only literal locators, no data or calculations')
