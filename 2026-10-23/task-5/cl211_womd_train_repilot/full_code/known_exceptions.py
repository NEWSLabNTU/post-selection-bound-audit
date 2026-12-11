def known_exception_category(item,unitraj_root):
    common=str(unitraj_root)+'/unitraj/datasets/common_utils.py'
    locations=item['location']
    if not locations: return None
    end=locations[-1]
    if item['type']=='TypeError' and item['message']=="'NoneType' object is not iterable" and end==dict(file=common,line=349,function='get_kalman_difficulty'):
        return 'kalman_NoneType_349'
    if item['type']=='IndexError' and item['message']=='index 0 is out of bounds for axis 0 with size 0' and end==dict(file=common,line=197,function='<listcomp>') and dict(file=common,line=197,function='find_true_segments') in locations:
        return 'empty_mask_197'
    return None
