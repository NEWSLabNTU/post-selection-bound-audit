"""Administrative SHA anchors. Separate signed parents must authorize TRAIN or ORDER."""
PINS={20261006: {'checkpoint': 'c42d9f59b74e8158a52234086d173d074c1e1167736c05619e0769a0376b9326', 'source': 'f705d4e5d26b92522ebb938df8dabde24a6305fde7977076e12eb540aa113ebe', 'config': '23f46c40749d08c70c0a89b54c987c207cb3569924548a421114a18a56a5a86f', 'F_seal': '9a3472df78834946fb9a1c7ab345b03830771542f733f267a3fbb7477b2a6493'}, 20261007: {'checkpoint': '5930d1359f27b6541625049c5e9976e8d7920f320ba7e6016522f439f8fee1bb', 'source': 'f705d4e5d26b92522ebb938df8dabde24a6305fde7977076e12eb540aa113ebe', 'config': '6a2fa28e5c4e3ab29c1e7faebe5d468682142cada239cc46a0484813b7ce0460', 'F_seal': 'edb72c88fb1bcfa6b6d9291e4941350395f09197bcbec54a67ca5ce6a10775dc'}, 20261008: {'checkpoint': '92814961b533ec65df92cd84da8fca6e0bba7d0e30f8555998249aa5ab9d84f1', 'source': 'f705d4e5d26b92522ebb938df8dabde24a6305fde7977076e12eb540aa113ebe', 'config': 'c6b369b613ac4ad82cb5373315a0139184f34aa1e8e21e5adf226a3933cacfcd', 'F_seal': 'c5f37173355f765f5c9582f3a12b1a175c323f69710ada374380a3160fda5614'}}
SEEDS=tuple(PINS)
def need(x):
    if not x:raise ValueError('WF_INPUT_REJECTED')
def bound(site,stage,seed):
    need(stage in ('TRAIN','ORDER') and seed in SEEDS)
    ident=PINS[seed]
    need(site.verified_context(stage,seed,ident.copy()) is True)
    adapter,factory,checkpoint,device=site.pinned_adapter_factory(stage,seed)
    model=adapter.load_wayformer_checkpoint(factory,checkpoint,ident['checkpoint'],
             config_sha256=ident['config'],source_sha256=ident['source'],device=device)
    need(model.identity['epoch']==150 and model.identity['model']=='Wayformer')
    need(site.verify_live_model(stage,seed,model.identity) is True)
    return model
