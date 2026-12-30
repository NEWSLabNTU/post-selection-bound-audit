"""Pure projected administrative joins. No data reader, issuer or device contact."""
from hashlib import sha256
import re
import json
from reference_n import REFERENCE

KEYS=('20261006','20261007','20261008')
BASE={'native':'roster','cache':'cache_sha','features':'features_sha'}
LEDGER=('manifest','manifest_sha','payload','checkpoint','S0_F0_sha')
def need(ok,code):
    if not ok: raise ValueError(code)
def digest(x):
    return type(x) is str and re.fullmatch('[0-9a-f]{64}',x) is not None
def identity(v):
    return sha256(json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()).hexdigest()

def _match(first,landed,evidence,ref):
    # These MUST be separately authenticated upstream projections, not self-attestations.
    f,e=first,evidence
    need(f['model']=='NDPNet' and f['scope']=='T1' and f['review_only'] is False,'scope')
    need(digest(f['binding']) and f['binding']==e['deployed_binding'],'deployment')
    need(e['refs_sha']==ref['REF_SHA'],'refs')
    need(all(f[k]==v for k,v in ref['INPUTS'].items()),'inputs')
    need(set(f['ledgers'])==set(e['refs'])==set(KEYS),'seed-set')
    need(len(landed)==3 and tuple(r['seed'] for r in landed)==tuple(map(int,KEYS)),'landed-seeds')
    members={k:f[v] for k,v in BASE.items()}
    for i,(k,entry) in enumerate(zip(KEYS,landed)):
        b=f['ledgers'][k]
        need(all(b[x]==e['refs'][k][x] for x in LEDGER),'ledger-ref')
        need(all(digest(b[x]) for x in LEDGER[1:]),'ledger-digest')
        need(b['manifest']==entry['manifest']=='ndpnet_'+k+'.manifest.json' and
             b['manifest_sha']==entry['manifest_sha256'],'manifest')
        need(entry['sha256']==b['payload'] and b['checkpoint']==ref['CP'][i],'payload')
        need(entry['bytes']==ref['rows']*2933 and entry['file'] and
             type(entry['file']) is str and not any(c in entry['file'] for c in '/\\')
             and entry['file'] not in ('.','..'),'extent')
        members['manifest/'+k]=b['manifest_sha']
        members['stream/'+k]=b['payload']
    need(len(set(t['file'] for t in landed))==3,'alias')
    need(set(e['members'])==set(members),'allowlist')
    for role,h in members.items():
        m=e['members'][role]
        need(m['isolated_no_label'] is True and m['sha256']==h,'member-'+role)
    need(e['support_bound'] is True and digest(e['support_sha']),'support')
    return members

def check(first,landed,evidence):
    """Metadata only. A match is not authorization. No history-receipt requirement."""
    return _match(first,landed,evidence,REFERENCE)

def status(first,landed,evidence):
    try:
        check(first,landed,evidence)
    except KeyError:
        return 'MISSING_ADMIN_FIELD'
    except ValueError as exc:
        return 'STOP '+str(exc)
    except (TypeError,IndexError,AttributeError):
        return 'STOP malformed'
    return 'ADMIN_MATCH_ONLY'
