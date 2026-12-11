"""Validate transferred support and digest identities, then exercise the real partial-ledger refusal."""
import json
from copy import deepcopy
from pathlib import Path
import sys

from access_io import ROOT
from f3_inputs import require
from rehearse import BUNDLE, FILES, FORMAL_SHA, invoke, new, read, ref, stamp_input
from wfledger.storage import file_sha

pair = ROOT/sys.argv[1]
root = ROOT/'ledgers'
verified = read(root/'verified.json')
pack = read(FILES/'packing_receipt.json')
require(verified['formal/INDEX.json']==FORMAL_SHA, 'full identity changed across transfer')
for r in ('formal','certificate'):
    require(verified['pair_'+r+'/INDEX.json']==pack[r+'_sha256'], 'paired ledger copy differs')
partial=[p for p in verified if p.startswith('partial/')]
require(len([p for p in partial if p.endswith('.npz')])==818 and 'partial/INDEX.json' not in verified
        and 'partial/HEADER.json' in verified, 'incomplete certificate signature differs')
req = read(pair/'normal.request.json')
prior = file_sha(req['log'])
req['certificate']['path'] = str(root/'partial')
invoke(pair,'actual_partial_818','score',stamp_input(req,pair,'actual_partial_818'),False)
require(not (pair/'actual_partial_818.primary').exists() and file_sha(req['log'])==prior,'partial certificate consumed access')
new(pair/'PARTIAL_TRANSFER_ACCEPTANCE.json',dict(partial_shards=818,gate='preopen_refusal',
    formal_index_sha256=FORMAL_SHA,partial_header_sha256=verified['partial/HEADER.json'],
    verified_manifest_sha256=file_sha(root/'verified.json'),log_sha256=prior))
