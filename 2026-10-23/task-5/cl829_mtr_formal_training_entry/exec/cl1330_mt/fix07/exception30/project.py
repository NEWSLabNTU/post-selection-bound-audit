"""Inactive internal projection only. No access, grant, terminal or release.
Caller supplies authenticated ordered streams and reviewed original modules.
C summaries stay inside the domain. This is NOT an original exit or readback receipt.
"""
from pair139 import need,encode,digest,downstream,metrics,evidence,union_witness_for_future_windows,np
from .ordered_review import OrderedReview

def project(entry,items,chosen,fh,ch,fr,cr,stream,census):
    need(fh['packing']=='formal' and ch['packing']=='certificate')
    need(fh['batch_size']==128 and ch['batch_size']==1 and fh['model']==ch['model'])
    need(fh['window_order']==ch['window_order']==[w['window_id'] for w in chosen])
    need(len(chosen)==5858 and sum(w['n_actions'] for w in chosen)==3150786)
    A_S0,A_DEL,A_REP=entry.A_S0,entry.A_DEL,entry.A_REP
    prediction_view=entry.prediction_view
    summaries=[]; counts=[]; review=OrderedReview()
    for k,(item,w,f,row,(fb,cb,diag)) in enumerate(zip(items,chosen,fr,cr,stream,strict=True)):
        need(f['file']==row['file']=='w/'+digest(w['window_id'].encode())[:24]+'.npz')
        x,u=downstream.read_shard(fb,f,item,w,fh)
        y,v=downstream.read_shard(cb,row,item,w,ch)
        metrics.schema(x,w['n_actions'])
        metrics.schema(y,w['n_actions'])
        census.push(k,item,w,x,u,y,v)
        arrays,side=y,v
        view = prediction_view(arrays, side)
        sample = [int(np.flatnonzero(arrays['a_type'] == k)[0]) for k in (A_S0, A_DEL, A_REP) if np.any(arrays['a_type'] == k)]
        summaries.append({'window_id': side['window_id'], 'actions': side['n_actions'],
                          'batches': side['batches'], 'raw_shape': list(view['raw_xy_metres'].shape),
                          'probability_shape': list(view['raw_probabilities'].shape),
                          'kept_shape': list(view['minade6_xy_metres'].shape),
                          'examples': [{'action_key': view['action_keys'][j], 'post_ids': side['post_ids'][j],
                                        'top1': int(arrays['top1'][j]), 'actual_kept_ids': arrays['kept_ids'][j].tolist(),
                                        'input_tensor_sha256': side['tensor_sha256'][j]} for j in sample]})
        need(all(u[f]==v[f] for f in ('tensor_sha256','post_ids','fixed_window_fields_sha256')))
        need(all(np.array_equal(x[f],y[f]) for f in ('a_type','o_slot','i_index','w_center_objects_world','w_map_center','w_track_index_to_predict')))
        z=metrics.compare(x,y)
        union=list(union_witness_for_future_windows(x,y))
        for pos,metric in enumerate(('winner','ordered','all64')):
            need(sum(vals[pos]>1 for j,vals in union)==z[metric][3])
        need(diag==encode(dict(k=k,window=w['window_id'],formal_sha256=f['sha256'],
            certificate_sha256=row['sha256'],counts=z,above1=metrics.outliers(x,y),
            union=union,details=evidence.witnesses(x,y,union))))
        review.push(diag)
        counts.append(z)
    summary=metrics.total(counts)
    from .ordered_review import cover
    cover(review.rows,summary)
    return dict(census=census.finish(),summary=summary,masks=[review.masks[i] for i in range(1,8)],
                ordered_sha=review.h.hexdigest(),private_C=summaries,
                C_exit=1,C_end='UNKNOWN',release=False)

