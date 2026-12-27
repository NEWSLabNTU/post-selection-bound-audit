from pathlib import Path
base=Path('../cl1220_offline')
def emit(name,s):
    compile(s,name,'exec')
    with open(name,'x',encoding='utf8',newline='\n') as f:f.write(s)
s=(base/'paired_r2/offline1220.py').read_text(encoding='utf8')
s=s[:s.index('def prepare(')]+s[s.index('def serialize('):]
s=s[:s.index('def retain(')]+s[s.index('def pair('):]
s=s.replace("    out={'units':'mm','all':hierarchical(rows,E,full)[0].tolist(),'bins':[]}", """    coverage=[dict(windows=int(z.sum()),days=len(set(np.asarray(pop.vday)[z])),
                   recordings=len(set(np.asarray(pop.recording)[z]))) for z in masks]
    out={'units':'mm','all':hierarchical(rows,streams,full)[0].tolist(),'bins':[],
         'columns':[*SYSTEMS,'mean'],'coverage':coverage}""")
s=s.replace("return {'status':'insufficient support'}","return {'status':'insufficient support','coverage':coverage}")
s=s.replace('conditional=(point/p).tolist()', 'conditional=(pts[k]/p).tolist()')
s=s.replace('contribution=hierarchical(rows,E*mask[:,None],full)[0].tolist()', '''original_mass=hierarchical(rows,mask,full)[0],
                   contribution=hierarchical(rows,streams*mask[:,None],full)[0].tolist()''')
s=s.replace("        out['bins'].append(entry)", """        entry['original_weight_mean']=(np.array(entry['contribution'])/entry['original_mass']).tolist()
        out['bins'].append(entry)""")
s=s.replace('    return out\n\ndef primary_adapter', '''    if all(out['bins']):
        for j,val in enumerate(out['all']):
            require(abs(fsum(item['contribution'][j] for item in out['bins'])-val)<=1e-9)
    return out

def primary_adapter''')
s=s.replace("            out.append({k:pair(entry['point'],(entry[k]['low'],entry[k]['high']) if entry[k]['usable'] else None)\n                        for k in ('day','cluster')})", """            bands={}
            for k in ('day','cluster'):
                band=entry[k]
                bands[k]=dict(pair(entry['point'],(band['low'],band['high']) if band['usable'] else None),
                              usable=band['usable'],reasons=band['reasons'])
            out.append(bands)""")
emit('scene.py',s)
s=(base/'v2/ho_label.py').read_text(encoding='utf8')
s=s.replace('    import offline1220 as extension\n    binding1220, provider = extension.prepare(R,pop)', '''    import scene as extension
    provider=R.provider
    binding1220=provider.prepare(R,pop,extension.PURPOSE)''')
s=s.replace("        receipt = extension.retain(provider,loss,n)\n        U.put_json(os.path.join(R.root,'WRITE_RECEIPT.json'),receipt)", """        receipt,hits=provider.retain(loss,n)
        R.event('memory_names',strict_date_hits=hits)""")
s=s.replace("        if bad:\n","        if bad or sum(len(e) for v in want.values() for e in v.values()) != 24:\n")
s=s.replace("        U.put_json(os.path.join(R.root,'SCENE_AGGREGATES.json'),results)", """        if 'all' in results:
            for s,v in zip((*U.SYSTEMS,'average'),results['all']):
                U.need(abs(v+reg['S-N6'][str(s)]['point'])<=1e-9,'F0 sign or aggregation')
        U.put_json(os.path.join(R.root,'SCENE_AGGREGATES.json'),results)""")
s=s.replace("            head, sign='A-B", "            head, auxiliary_note='看过 WOMD 与留出单对象结果后提出', sign='A-B")
s=s.replace('def main(argv=None):','def main(argv=None, *, provider=None):')
s=s.replace('    os.umask(0o077)',"""    U.need(provider is not None and a.mode=='standin','offline provider required')
    os.umask(0o077)""").replace('        R = Run(a, cfg)','        R = Run(a, cfg)\n        R.provider=provider')
s=s.replace('    os.umask(0o077)',"""    from isolation import Ordinary
    Ordinary(provider.session.plan,provider.session.auth).allow(a.root,a.config,a.release,a.release+'.start_line')
    os.umask(0o077)""")
emit('ho_label.py',s)
