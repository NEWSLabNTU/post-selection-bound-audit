"""PC administrative headers only. No source selection and no model import."""
from pathlib import Path
from hashlib import sha256
import json
T=Path(__file__).resolve().parents[3]
E=T/'cl829_mtr_formal_training_entry/exec'
P=E/'cl1118_inputs/copies'
D=Path(__file__).resolve().parent
def H(b):return sha256(b).hexdigest()
def main():
    old=(D/'source_index.json').read_bytes()
    assert H(old)=='69b892e68e924ca9f7245b7feb22edfdec8af73a725a3e165bbe8fadaec44be6'
    x=json.loads(old)
    h06=(E/'cl1132_ordercert/from_241/cert_HEADER_s06.json').read_bytes()
    h07=(E/'cl1118_inputs/records/ssh139_02_facts.txt').read_text().splitlines()[30]
    assert h07.startswith('FILE s07_certificate HEADER.json ')
    h08=(P/'139__s08_certificate_A__HEADER.json').read_bytes()
    other=(P/'133__s08_certificate_B__HEADER.json').read_bytes()
    assert json.loads(other)['model']['matmul_precision']=='medium'
    assert H(other)=='a894f6f514480d951f6d23b734d1194c2a467209a63d8558997e2ae83a96caab'
    fhash=['33ff5eaaa3a522d71d5765d85faf23bcc15d5e18bc2c8f355d68af1f7cd6c932',
           '485f81ce513c9e65e416981e58d62a8e79804bf91dd8aa440ca102ebaede5798',
           'd02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8']
    chash=[H(h06),json.loads(h07[h07.index('{'):])['sha256'],H(h08)]
    for i,s in enumerate(('06','07','08')):
        host='241' if i==0 else '139'
        raw=(P/(host+'__s'+s+'_formal__HEADER.json')).read_bytes()
        assert H(raw)==fhash[i]
        f=json.loads(raw)
        assert f['model']['checkpoint_sha256']==x['seeds']['202610'+s]['checkpoint']
        assert f['model']['matmul_precision']=='medium' and f['batch_size']==128
        for k in (b'"batch_size":128',b'"packing":"formal"'):assert raw.count(k)==1
        alt=raw.replace(b'"batch_size":128',b'"batch_size":1').replace(b'"packing":"formal"',b'"packing":"certificate"')
        assert H(alt)==chash[i]
        print(s,'old comparison headers',H(raw),chash[i],f['model']['matmul_precision'])
    print('08 separate B header medium',H(other))
    print('Old O and O_CERT validation binds these historical setups. New highest pairing not established.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError()
    main()
