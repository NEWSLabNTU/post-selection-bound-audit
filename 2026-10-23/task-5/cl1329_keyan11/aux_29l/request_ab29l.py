"""Single-cell 29L dispatch. For in-memory use by the registered custodian only."""
import hashlib

MODEL='AutoBot'
FIELDS=frozenset('scenario_id fold C_eval_minus_S0_mm S_F0_increment_mm N6_F0_increment_mm S_F0_total_mm N6_F0_total_mm CG_F0_total_mm replaceable nR S_F0_action_row window_quantities.H_top1'.split())
CORE={
  "aux_i.py": [
    "cl1329_keyan11/aux_28i/aux_i.py",
    "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
  ],
  "aux_i_key.py": [
    "cl1329_keyan11/aux_28i_key/aux_i_key.py",
    "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
  ],
  "cells_j.py": [
    "cl1329_keyan11/aux_nd_28j/cells_j.py",
    "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
  ],
  "reuse_j.py": [
    "cl1329_keyan11/aux_nd_28j/reuse_j.py",
    "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
  ],
  "cell_k.py": [
    "cl1329_keyan11/aux_nd_28k/cell_k.py",
    "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
  ],
  "one_pass_k.py": [
    "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
    "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
  ],
  "entry29l.py": [
    "cl1329_keyan11/aux_29l/entry29l.py",
    "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
  ]
}
OPTION={
  "ratio29.py": [
    "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
    "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
  ],
  "adapter29l.py": [
    "cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio/adapter29l.py",
    "8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a"
  ]
}

def required(native=False):
    if native and not OPTION:raise ValueError('native-unavailable')
    return {**CORE,**(OPTION if native else {})}

def dispatch(expected,source,allowed,held,take,confirm,keep,*,members,support=None,existing=None):
    """members maps exact module filenames to pre-bound source bytes.
    No reader here. Custodian must bind the exact loaded modules to these bytes.
    Nothing returned. keep receives the sole aggregate, in-process.
    """
    import entry29l as E
    want=required(existing is not None)
    E.need(set(members)==set(want),'member-set')
    for name,(_,digest) in want.items():
        E.need(type(members[name]) is bytes and hashlib.sha256(members[name]).hexdigest()==digest,'member-bytes')
    E.need(type(allowed) is frozenset and allowed<=FIELDS,'request-scope')
    E.request(MODEL,expected,source,allowed,held,take,confirm,keep,support=support,existing=existing)
