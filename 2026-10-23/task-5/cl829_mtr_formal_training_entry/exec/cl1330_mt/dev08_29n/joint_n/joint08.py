"""In-memory comparison of administrative facts only. No file, network or signing API.
The caller has to establish which original documents the two sides describe.
A match is not proof of issuance. This does not open or accept any row data.
"""
import re

COMMON=('seed','split','purpose','formal_index','checkpoint')
FN=('scorer','eligibility','windows','matched','scene_manifest')
SOURCES={
 'C1':('approved entry and active registration','deployed package and module export evidence'),
 'C2':('same formal ledger and ordinal basis','controlled mapping and in-domain ordinal comparison'),
 'C5':('registered A1, five file versions and group reference','non-rehearsal assembly and full group check')}
VER={
 'C1':('package','registration'),
 'C2':('cache_index','ordinal_code','canonical_code','formal_reader','index_builder'),
 'C5':('f3_inputs','a1','groups')+FN}
ONE={
 'C1':('SEED','FORMAL','CHECKPOINT','PLAN_SHA'),
 'C2':('ordinal_count','duplicate_windows','missing_cache_windows','normalized_digest_mismatches'),
 'C5':('assembled_count','unique_matched','rehearsal','a1_mismatches','identity_mismatches',
       'group_keys','distinct_groups','missing_group_keys','extra_group_keys')}
COUNT={'C1':(), 'C2':('formal_count',), 'C5':('formal_count','registered_count')}

def schema(lane):
    shared=COMMON+VER[lane]+COUNT[lane]
    return dict(source=list(shared),check=list(shared+ONE[lane]))

def compare(basis,lane,source=None,check=None):
    """Bound scalar versions and counts only. Never manufacture an input or an approval."""
    if type(lane) is not str or lane not in SOURCES:
        return 'unknown-scope'
    if source is None or check is None:
        return 'unverified'
    wanted=schema(lane)
    for side,report in [('source',source),('check',check)]:
        if type(report) is not dict or set(report)!=set(wanted[side]):
            return 'unexpected-fields'
        for k,v in report.items():
            if k in ('seed','SEED') or k in COUNT[lane] or (k in ONE[lane] and lane!='C1'):
                if type(v) is not int or v<0:
                    return 'count-type'
            elif k in ('purpose','split'):
                if type(v) is not str:
                    return 'scope-type'
            elif type(v) is not str or not re.fullmatch(r'[0-9a-f]{64}',v):
                return 'version-type'
    expected=basis['expected']
    for k in COMMON:
        if not source[k]==check[k]==expected[k]:
            return 'scope-'+k
    for k in VER[lane]+COUNT[lane]:
        if source[k]!=check[k]:
            return 'different-'+k
    n=expected['formal_count']
    if lane!='C1' and source['formal_count']!=n:
        return 'formal-count'
    if lane=='C1':
        for export,k in [('SEED','seed'),('FORMAL','formal_index'),('CHECKPOINT','checkpoint'),('PLAN_SHA','registration')]:
            if check[export]!=source[k]:
                return 'export-'+export
    elif lane=='C2':
        if source['cache_index']!=expected['cache_index']:
            return 'cache-version'
        # Applicable to this previously accepted implementation, not an equivalence
        # decision about alternative releases. A drift requires independent review.
        for key,name in [('ordinal_code','cl807_forward.py'),('canonical_code','storage.py'),
                         ('formal_reader','ledger.py'),('index_builder','index_mtr_ledger.py')]:
            if source[key]!=basis['C2']['static_versions'][name]:
                return 'basis-'+key
        if check['ordinal_count']!=n:
            return 'ordinal-count'
        for k in ONE[lane][1:]:
            if check[k]!=0:
                return 'violations-'+k
    else:
        m=source['registered_count']
        if not 0<m<=n or not check['assembled_count']==check['unique_matched']==m:
            return 'matched-support'
        for k in ('rehearsal','a1_mismatches','identity_mismatches'):
            if check[k]!=0:
                return 'violations-'+k
        if check['group_keys']!=n or check['distinct_groups']!=n:
            return 'group-cardinality'
        if check['missing_group_keys'] or check['extra_group_keys']:
            return 'group-coverage'
    return 'administrative-match-only'

def describe(basis):
    return {k:dict(roles=list(SOURCES[k]),schema=schema(k),status=compare(basis,k))
            for k in SOURCES}

ASK=[
 ('C1','08 原包出具岗与登记保管岗',
  '同号旧记录如已有，请只回 08 开发判定的生效登记、核定入口包及原部署对应的版本凭据，含四个导出常量的版本核符。缺部署依据请标未证。'),
 ('C2','原正式索引与缓存保管岗',
  '沿原 I01 正式索引和缓存。请只回同号既有的受控映射版本与 CL807 规范摘要比对凭据，含覆盖、重复、漏窗和摘要不符计数。没有旧比对则留缺。'),
 ('C5','原 A1 登记与分组保管岗',
  '同号如已有，请只回非演练匹配登记、五输入和分组版本，登记与装配数量、有序身份不符数、全窗分组覆盖差数及不同组数。摘要原值和名单均留原域。')
]
