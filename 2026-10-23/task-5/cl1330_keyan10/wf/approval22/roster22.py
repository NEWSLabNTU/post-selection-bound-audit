"""For a trusted 241 builder, in memory only. No files opened or approvals issued."""
import csv,hashlib,io,json

SELECTED='e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494'
HELPER='e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a'
CITY={'boston':21,'las_vegas':141,'pittsburgh':19,'singapore':40,'未认证':22}
def digest(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok: raise ValueError('WF population binding')
def _map(data):
    tab=csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline=''))
    cols=tab.fieldnames
    names=('recording_id','vehicle_day','city')
    need(cols and len(cols)==len(set(cols)) and set(names)<=set(cols))
    records=[]
    for row in tab:
        need(None not in row and all(type(row[k]) is str and row[k].strip() for k in names))
        # Original CL139 registration helper lines 28-44, applied only to the frozen day field.
        date,veh=row['vehicle_day'].split('_veh-',1)
        need(date.strip() and veh.strip())
        records.append(dict({k:row[k] for k in names},date=date,vehicle=veh))
    need(len(records)==len({r['recording_id'] for r in records})==len({r['vehicle_day'] for r in records})==243)
    need(len({r['date'] for r in records})==86 and len({r['vehicle'] for r in records})==27)
    need({c:sum(r['city']==c for r in records) for c in CITY}==CITY)
    return sorted(records,key=lambda r:(r['city'].encode('utf8'),r['vehicle_day'].encode('utf8')))

def roster(data, independent, *, approved_proof_sha256):
    """The trusted caller supplies the one approved CSV buffer and an authenticated proof.
    independent is the native registration helper's projection from those same bytes.
    This is a cross-check of mapping, not a second independent source of observations.
    """
    need(type(data) is bytes and digest(data)==SELECTED)
    records=_map(data)
    groups=[{k:r[k] for k in ('city','vehicle_day','date','vehicle')} for r in records]
    need(groups==independent)
    need(type(approved_proof_sha256) is str and len(approved_proof_sha256)==64 and
         all(x in '0123456789abcdef' for x in approved_proof_sha256) and
         approved_proof_sha256 not in (SELECTED,HELPER,'0'*64))
    return dict(list_sha256=SELECTED,verified_mapping_sha256=approved_proof_sha256,recordings=records)

class _OriginalBuffer:
    def __init__(self,b):self._b=b
    def open(self,mode,*,encoding,newline):
        need((mode,encoding,newline)==('r','utf-8-sig',''))
        return io.StringIO(self._b.decode(encoding),newline=newline)

def project(data,*,native,verified_helper_sha,approved_proof_sha256):
    # native is the bound read_confirmation_structure from the original code.
    need(verified_helper_sha==HELPER and type(data) is bytes and digest(data)==SELECTED)
    return roster(data,native(_OriginalBuffer(data)),approved_proof_sha256=approved_proof_sha256)
