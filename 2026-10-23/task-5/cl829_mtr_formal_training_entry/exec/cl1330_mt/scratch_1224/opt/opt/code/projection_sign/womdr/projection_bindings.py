"""Projection-sign release bindings (CL436 supplement 10 constraint 8). Written by s12/build/build_dev33_r2.py from
the freeze record (3fb122e4...) and the bytes packaged with it. Constants only."""
STAGE = 'projection_sign'
# registration v0.10 section 1.2: each site release confirms its coordinates (spec v0.3 line 52)
COORDINATE_SYSTEM = 'target agent heading-aligned at prediction time; first two coordinates in metres'
DOCS = {
    'freeze_record': ('governing/projection_sign/FREEZE_RECORD_PROJECTION_SIGN_v0_10.md',
        '3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf'),
    'addendum': ('governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md',
        '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'),
    'implementation_spec': ('governing/projection_sign/IMPLEMENTATION_SPEC_v1.md',
        'fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c'),
    'reader_spec_amendment': ('governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md',
        'f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b'),
}
CORE = {
    'frozen/cl485_core.py': '67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685',
    'frozen/cl474_core.py': '5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945',
    'cl298/cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
}
ADAPTER = {
    'womdr/projection_sign.py': 'c223652409978cdb92478568b430623b0026fb4ac0b73663f2b7af0b46c79244',
    'womdr/projection_sign_joint.py': 'fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2',
}


def release_identity():
    out = {k + '_sha256': v[1] for k, v in DOCS.items()}
    out.update(core_sha256=dict(CORE), adapter_sha256=dict(ADAPTER), stage=STAGE, coordinate_system=COORDINATE_SYSTEM)
    return out


def product_bindings():
    """What the seed and joint products carry (spec amendment 01, row 285): the binding digests only."""
    return {k: v for k, v in release_identity().items() if k.endswith('_sha256')}


def evidence_files():
    """Files the governing_specifications item must list: the freeze record and the reader specification amendment."""
    return [DOCS['freeze_record'], DOCS['reader_spec_amendment']]


def package_files():
    return dict(list(DOCS.values()) + list(CORE.items()) + list(ADAPTER.items()))
