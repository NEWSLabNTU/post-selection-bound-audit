"""30J, coordinator-side mechanical text rendering. No signing, issuance or I/O.
For use only inside the original approval and reservation workflow.
Neither an unsigned rendering nor a hash authorizes anything. Original approval,
authentication of the six originals and atomic ownership remain external.
"""
from hashlib import sha256
import json

SEEDS = (20261006, 20261007, 20261008)
DECISION = '39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760'
ORDER = 'b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370'
CATALOG = 'ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55'
REGISTRATION = '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'
COMMIT = '3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0'
ORIGIN = '4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48'
ENGINE = '7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6'
PAGE = '7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861'
ARM = 'Wayformer.nuPlan.dev.CG(F0).v1'
OWNER_MESSAGE = '01a2c070-f2bf-7121-8d51-7e774d240698'
COORDINATOR = '01a278fd-4f4d-72d1-9018-7cd1f5bd5826'


def _need(condition, label):
    if not condition:
        raise ValueError(label)


def _sha(b):
    _need(type(b) is bytes and b, 'original bytes')
    return sha256(b).hexdigest()


def _text(t):
    return type(t) is str and bool(t.strip())


def _wire(x):
    return (json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False,
                       separators=(',', ':'))+'\n').encode('utf8')


def _names(batch, issues):
    _need(_text(batch) and type(issues) is tuple and len(issues) == 3 and
          all(_text(s) for s in issues) and len(set(issues)) == 3 and
          not set(issues).intersection('wf%d_a01'%s for s in SEEDS), 'fresh issue names')


def bodies(decision, application, catalog, *, batch=None, issues=None):
    """No arguments for site events. Omit both operational names for blank PC copies.
    With names: an ordered tuple of three candidate byte strings for one
    original coordinator order. Do not use their digests to assert acceptance.
    """
    _need(_sha(decision) == DECISION and _sha(application) == ORDER, 'owner decision or application')
    _need(_sha(catalog) == CATALOG, 'catalog')
    answer = json.loads(decision)
    _need(answer['original']['id'] == OWNER_MESSAGE and answer['threadId'] == COORDINATOR,
          'owner message')
    source = json.loads(catalog)
    _need(tuple(m['seed'] for m in source['members']) == SEEDS and
          (source['arm'],source['plan'],source['program'],source['original'],source['review']) ==
          (ARM,REGISTRATION,ENGINE,ORIGIN,COMMIT), 'source identities')
    if batch is None and issues is None:
        issues = (None,)*3
    else:
        _names(batch,issues)
    return tuple(_wire(dict(
        batch=batch, issue=issues[i], seed=s, source_basis=source['members'][i]['basis'],
        all_sources=[[k,issues[j],source['members'][j]['basis']] for j,k in enumerate(SEEDS)],
        coordinator=COORDINATOR, owner_message=OWNER_MESSAGE, owner_decision=DECISION,
        application=ORDER, registration=REGISTRATION, page=PAGE, program=ENGINE,
        arm=ARM, site='newslab-server-241', profile='BOUND_DEV',
        source_catalog=CATALOG, predecessor_seeds=list(SEEDS[:i]),
        source_scope='同批三份原来源按序各占用一次。共用源只取一次，独立核同窗及三份承诺后才形成绑定。',
        member_scope='本颗只限开发集 CG(F0) 单臂盲拟合。整件身份核验一次，2915 窗逐窗一次，仅前 30 帧平面目标和有效位。新件单独私存、回读并封存，只交行政回执。',
        condition=('三来源、真实读取器、私存和独立监督核齐，统筹单独核发首颗方可启动。'
                   if not i else '只作同批来源绑定。前序各自真退、读回、锁定并独立对账，统筹逐颗核发后才可启动。'),
        limits='不重用旧号、原锁、旧权限或旧产物。不含留出、评分、其他臂、推送或开旧封存。异常或未知即停，不重试。'
    )) for i,s in enumerate(SEEDS))


def attach(batch, issues, approved_bodies, original_slots):
    """Byte packing only, after authentication by the original owner and the
    independent witness. No creation, decoding or reserialization of slot records.
    approved_bodies are the exact approved renderings, original_slots the actual
    exclusive originals in the same order. Never pass previews to this step.
    """
    _names(batch,issues)
    _need(all(type(x) is tuple and len(x)==3 for x in (approved_bodies, original_slots)),
          'three original pairs')
    pairs = tuple(zip(SEEDS,issues,approved_bodies,original_slots))
    _need(len({_sha(x) for x in approved_bodies + original_slots}) == 6, 'six distinct originals')
    for s,issue,raw,slot in pairs:
        doc = json.loads(raw)
        _need((doc['batch'],doc['seed'],doc['issue']) == (batch,s,issue)
              and tuple((k,i) for k,i,_ in doc['all_sources']) == tuple(zip(SEEDS,issues))
              and doc['owner_decision'] == DECISION and doc['application'] == ORDER,
              'original order attachment')
    return pairs
