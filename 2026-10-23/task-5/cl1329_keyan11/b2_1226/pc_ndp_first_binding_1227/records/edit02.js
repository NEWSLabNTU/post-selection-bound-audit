let original=load('raw_records/sources_ndp01.txt').split(/\r?\n/).filter(s=>s.startsWith('C13044 ')).map(s=>/^C13044 (\d+|assembly) (.*)$/.exec(s)).map(m=>[m[1],m[2]])
let lines=Object.fromEntries(original);let old=Array.from({length:12},(_,i)=>lines[i+97]);let n=`            item=cfg['seeds'][str(s)]
            names=co.paths(m,s)
            if m=='NDPNet' and s==SEEDS[0]:
                # first_api is a separately pinned module from the custodian.
                need(tuple(names)==first_api.FIRST,'first-names')
                first=first_api.bind_first(expected=expected,
                    resolve_origin=resolve_origin,read_sealed=sealed,
                    inputs=item['inputs'],entry_pin=doc['order_folds_sha'])
                buf=first.buffers
                ids.extend(first.keys)
                folds.extend(first.folds)
                need(sha(enc(list(zip(ids,folds))))==first.order_folds_sha,'canonical')
                first=None
            else:
                need(set(item['inputs'])==set(names),'file-list')
                buf=[sealed(p,item['inputs'][p]) for p in names]`.split('\n')
let diff=`--- C13044/run_fb.py
+++ PROPOSAL_ONLY/run_fb.py
@@ -75,2 +75,2 @@
-${lines[75]}
+def application(wanted,*,first_api,expected,resolve_origin):
 ${lines[76]}
@@ -97,13 +97,${n.length+1} @@
${old.map(s=>'-'+s).join('\n')}
${n.map(s=>'+'+s).join('\n')}
 ${lines[109]}`
text(diff);await eval(load('w5'))('records/entry_delta01.diff',diff)
