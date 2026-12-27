"""CL449 fixed-schema receipt writer (spec v0.2 section 4).  Standard library only.

The receipt is built field by field from predeclared typed scalars and digests: no dictionary argument, no object
formatter, no exception text, no log callback.  Field order, key spelling and value encoding are fixed here; every
value is type-checked and range-checked before it is encoded, and anything else raises ReceiptTypeError (the caller then
falls back to the all-null FAILED template).

Bound encoding (also for incomplete execution):
  status SUCCESS / exit 0 : every field present; nonfinite_flag 0.
  status REFUSED / exit 2 : the entry stopped before constructing any truth reader.  fold_counts, p10_to_p3_fallbacks,
                            n6_1se_m, handoff_sha256, h5_sha256 null; nonfinite_flag 1 if the refusal was a non-finite
                            label-free required input, else null.
  status FAILED / exit 3  : anything after the truth phase began, a signal, an incomplete write, an unparseable worker
                            record or a supervisor fault.  The same fields null; nonfinite_flag 1 only when the worker
                            itself stopped on an unexpected non-finite required quantity, else null.
  code_manifest_sha256    : the measured digest of the fixed code list, emitted only when it equals the binding's code
                            table; null ('unavailable') only on REFUSED, when it could not be measured or did not match.
  input_sha256 entries    : a measured digest only when it equals the bound value; otherwise null (and the launch is REFUSED).
  receipt_utc             : SUCCESS / FAILED: the bound publication slot (launch + publish_delay_s + k * publish_period_s),
                            not a measured completion time; REFUSED: the launch second.
"""
import re
import time

SCHEMA = 'cl449-blindfit-receipt-v1'
ENTRY_VERSION = 'cl1025-wf-blindfit-1.0'
STATUS = {'SUCCESS': 0, 'REFUSED': 2, 'FAILED': 3}
INPUT_KEYS = ('features_manifest', 'folds_csv', 'ledger_header', 'ledger_index', 'cache_index', 'eval_window_list')
_HEX = re.compile(r'[0-9a-f]{64}\Z')
_LAUNCH = re.compile(r'[A-Za-z0-9_-]{1,40}\Z')


class ReceiptTypeError(Exception):
    pass


def _hex(x, nullable):
    if x is None and nullable:
        return 'null'
    if type(x) is not str or not _HEX.match(x):
        raise ReceiptTypeError()
    return '"' + x + '"'


def _int(x, nullable, lo=0, hi=(1 << 62)):
    if x is None and nullable:
        return 'null'
    if type(x) is not int or not lo <= x <= hi:
        raise ReceiptTypeError()
    return '%d' % x


def _flag(x):
    if x is None:
        return 'null'
    if type(x) is not int or x not in (0, 1):
        raise ReceiptTypeError()
    return '%d' % x


def _utc(t):
    if type(t) is not int or t < 0:
        raise ReceiptTypeError()
    return '"' + time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)) + '"'


def _counts(c):
    if c is None:
        return 'null'
    if type(c) is not tuple or len(c) != 5:
        raise ReceiptTypeError()
    parts = []
    for row in c:
        if type(row) is not tuple or len(row) != 4:
            raise ReceiptTypeError()
        parts.append('[' + ','.join(_int(v, False) for v in row) + ']')
    return '[' + ','.join(parts) + ']'


def build(launch_id, system, status, code_manifest_sha256, binding_sha256, input_sha256, h5_sha256, fold_counts,
          fallbacks, nonfinite_flag, n6_1se_m, handoff_sha256, receipt_utc):
    if type(launch_id) is not str or not _LAUNCH.match(launch_id):
        raise ReceiptTypeError()
    if type(status) is not str or status not in STATUS:
        raise ReceiptTypeError()
    if type(input_sha256) is not tuple or len(input_sha256) != len(INPUT_KEYS):
        raise ReceiptTypeError()
    if status != 'SUCCESS' and (fold_counts is not None or fallbacks is not None or n6_1se_m is not None
                                or handoff_sha256 is not None or h5_sha256 is not None):
        raise ReceiptTypeError()
    if status == 'SUCCESS' and (fold_counts is None or fallbacks is None or n6_1se_m is None or handoff_sha256 is None
                                or nonfinite_flag != 0):
        raise ReceiptTypeError()
    if status != 'SUCCESS' and nonfinite_flag == 0:
        raise ReceiptTypeError()
    inputs = ','.join('"%s":%s' % (k, _hex(v, True)) for k, v in zip(INPUT_KEYS, input_sha256))
    text = ('{"schema":"%s",' % SCHEMA
            + '"entry_version":"%s",' % ENTRY_VERSION
            + '"launch_id":"%s",' % launch_id
            + '"system":%s,' % _int(system, False, 10000000, 99999999)
            + '"status":"%s",' % status
            + '"exit_status":%d,' % STATUS[status]
            + '"code_manifest_sha256":%s,' % _hex(code_manifest_sha256, status == 'REFUSED')
            + '"binding_sha256":%s,' % _hex(binding_sha256, True)
            + '"input_sha256":{%s},' % inputs
            + '"h5_sha256":%s,' % _hex(h5_sha256, True)
            + '"fold_counts_days_recordings_windows_replaceable":%s,' % _counts(fold_counts)
            + '"p10_to_p3_fallbacks":%s,' % _int(fallbacks, True)
            + '"nonfinite_flag":%s,' % _flag(nonfinite_flag)
            + '"n6_1se_m":%s,' % _int(n6_1se_m, True)
            + '"handoff_sha256":%s,' % _hex(handoff_sha256, True)
            + '"receipt_utc":%s}\n' % _utc(receipt_utc))
    return text.encode('ascii')
