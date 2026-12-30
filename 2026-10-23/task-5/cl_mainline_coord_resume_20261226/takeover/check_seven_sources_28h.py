from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "730": [
    "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
    "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
  ],
  "3015": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_B3_STATIC_28H.md",
    "5e2f7c49c250c1de560e44aaf5b3c297e38f6ab119ad03e817eb65d502ddec8d"
  ],
  "3016": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_B3_STATIC_28H.txt",
    "b5af5ba9de539a6f6c5311ebf8b7e0862e11953c160136afa345ee1d989068ef"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


pair(3015)
txt=v[730]; tree=ast.parse(txt)
L=txt.splitlines()
# Static ordinary source only, no imported research module or result file.
def at(row,token,section):
    check(section+' L'+str(row)+' '+token,token in L[row-1],True)
def calls(name):
    a=[n for n in ast.walk(tree) if isinstance(n,ast.Call)]
    return sorted(n.lineno for n in a if (isinstance(n.func,ast.Attribute) and n.func.attr==name))
decl={n.name:n.lineno for n in tree.body if isinstance(n,ast.FunctionDef)}
for name,j in {'run':847,'rand_m':168,'window_stats':193,'terciles':726,'recombine':732,'t1_cell':261,'ab_cell':350,'wf_cell':451}.items():
    check(name,decl[name],j)
check('first_donor actual code sites',calls('first_donor'),[1126])
for group,terms in {
 'A09':{1128:"has = repl & (donor >= 0)",1129:'I4B_MENU',1134:'AutoBot NA',1135:'condition_4_stop'},
 'A10':{103:"PARAM_ARMS",948:'I4_PF_KEYS',950:'I4_UTIL_ARMS',970:'PARAM_ARMS',971:'outer_fold',973:'I4_PARAM',986:'I4_T1_KEYS',989:'I4_WF_ZV_KEYS'},
 'A11':{194:'raw menu gains',198:"H = max(0.0, float(g[j]))",1182:"'E', 'B', 'H'",1183:"I4_Q",1202:'I4_MINUSH'},
 'A24':{199:'nR=len(g)',202:'rand_m(g, m)',1205:'ratio_to_H',1207:"rband((m, sup, k), (m, sup, 'H'))"},
 'A25':{344:"'record_flag' if n6seen == {True} else 'increment_nonzero'",422:"increment_nonzero",505:'increment_nonzero',937:"c.a['nact']",967:"ci != 0.0",998:"'fbN6-N6'",1001:"'fbST-ST'",1233:'I4B_FALLBACK_PAIR'},
 'A26':{1035:"own & ~common",1038:"'ab_' + lab",1161:'draw_means',1166:'D.strict_band',1239:"('common', common), ('other', own & ~common)",1241:'I4_ABSPLIT'},
 'A27':{1040:"terciles(p['nR'], own)",1042:'own & (lay == k)',1044:'recombine',1048:'masks[k]',1245:"p['lay']",1246:"'H', 'W4', 'W2', 'W1', 'sact'",1247:'I4_TERCILE'}
}.items():
    for line,txt in terms.items():at(line,txt,group)
print("Static entry and field correspondence only. Does not establish use, retained columns, final masks, or external receipts.")
check('post',sha(script.read_bytes()),sys.argv[1])
