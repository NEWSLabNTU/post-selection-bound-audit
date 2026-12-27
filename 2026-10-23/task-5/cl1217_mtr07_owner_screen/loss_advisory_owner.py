"""CL1212 retrospective only. No dependency from training or exact checks."""
import math
import struct
from statistics import median

# CL1217. Owner chose uncalibrated retrospective gross-error notices only.
LIMITS = (1e-8, 1.0, 0.5)

def screen(before, after):
    try:
        if len(before)!=5 or len(after)!=5:
            return {'notice':'UNASSESSABLE','reason':'incomplete window'}
        epoch=before[-1]['epoch']
        if not 1<=epoch<40:
            return {'notice':'UNASSESSABLE','reason':'epoch'}
        values=[]
        for side,rows in enumerate((before,after)):
            for i,row in enumerate(rows):
                batch=i if side else 11024+i
                count=40 if batch==11028 else 64
                step=(epoch+side-1)*2758+(2758 if batch==11028 else (batch+1)//4)
                if (row['epoch'],row['batch_idx'],row['indices_count'],row['global_step'],row['loss_dtype'])!=(
                        epoch+side,batch,count,step,'torch.float32'):
                    return {'notice':'UNASSESSABLE','reason':'alignment'}
                value,=struct.unpack('<f',bytes.fromhex(row['loss_hex']))
                if not math.isfinite(value):
                    return {'notice':'UNASSESSABLE','reason':'nonfinite'}
                values.append(value)
        a,b=values[:5],values[5:]
        scale=median(map(abs,a))
        if scale==0:
            return {'notice':'UNASSESSABLE','reason':'zero scale'}
        pair=(b[0]-a[-1])/scale
        shift=(median(b)-median(a))/scale
        result=dict(pair=pair,shift=shift,notice='UNASSESSABLE')
        if LIMITS is None:
            return dict(result,reason='pending owner decision')
        floor,pair_limit,shift_limit=LIMITS
        if not all(math.isfinite(v) and v>0 for v in LIMITS) or scale<=floor:
            return dict(result,reason='scale or limits')
        result['notice']='WARNING' if abs(pair)>pair_limit or abs(shift)>shift_limit else 'NO_WARNING'
        return result
    except Exception as exc:
        return {'notice':'UNASSESSABLE','reason':str(exc)}
