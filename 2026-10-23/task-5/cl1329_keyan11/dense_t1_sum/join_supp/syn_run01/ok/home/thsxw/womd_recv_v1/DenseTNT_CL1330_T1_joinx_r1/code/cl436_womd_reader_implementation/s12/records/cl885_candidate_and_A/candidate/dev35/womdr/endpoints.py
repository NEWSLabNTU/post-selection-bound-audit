"""The signed Amendment 02 class-G endpoint products."""
import math

from .common import SUPPRESS_AT, Stop

NATIVE = ('E_FDE', 'H_FDE', 'Hdel_FDE')
PAIRS = ('W4_FDE', 'W2_FDE')
ALL = frozenset((*NATIVE, *PAIRS))


def suppressed(n):
    return {'support': n, 'suppressed_small_cell': True}


def scene_summary(values, n):
    """One value per final scene. Keep observations out of the returned object."""
    values = [float(v) for v in values]
    if len(values) != n or n < 1 or not all(math.isfinite(v) for v in values):
        raise Stop('fde_support', 'endpoint observations differ from final support')
    if n <= SUPPRESS_AT:
        return suppressed(n)
    point = math.fsum(values) / n
    centered = math.fsum((v - point) ** 2 for v in values)
    return {'point': point, 'unit': 'mm', 'support': n, 'se_mm': math.sqrt(centered / (n * (n - 1)))}


def check_cell(cell, se, support=None):
    """Exact closed payload shape for one endpoint aggregate."""
    if not isinstance(cell, dict):
        raise Stop('fde_product', 'endpoint cell type')
    n = cell.get('support')
    if type(n) is not int or n < 1 or (support is not None and n != support):
        raise Stop('fde_product', 'endpoint support')
    if n <= SUPPRESS_AT:
        if cell != suppressed(n):
            raise Stop('fde_product', 'small endpoint cell carries an observation')
        return
    fields = {'point', 'support', 'unit'} | ({'se_mm'} if se else set())
    if set(cell) != fields or cell['unit'] != 'mm':
        raise Stop('fde_product', 'endpoint fields or unit')
    values = [cell['point'], cell['se_mm']] if se else [cell['point']]
    if any(type(v) not in (float, int) or not math.isfinite(v) for v in values) or (se and cell['se_mm'] < 0):
        raise Stop('fde_product', 'endpoint value')


def check_seed(obj, n, passed):
    keys = ALL if passed else set(NATIVE)
    if not isinstance(obj, dict) or obj.keys() != keys:
        raise Stop('fde_product', 'seed endpoint field set')
    for cell in obj.values():
        check_cell(cell, se=True, support=n)


def pool(seed_products, passers, n):
    """Pool paired seed means on the independently verified common final roster."""
    for seed, obj in seed_products.items():
        check_seed(obj, n, seed in passers)
    if len(passers) < 2:
        return {}
    if n <= SUPPRESS_AT:
        return {key: suppressed(n) for key in PAIRS}
    return {key: {'point': math.fsum(seed_products[s][key]['point'] for s in passers) / len(passers),
                  'unit': 'mm', 'support': n} for key in PAIRS}
