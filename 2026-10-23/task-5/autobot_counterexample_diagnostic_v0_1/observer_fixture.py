"""LOCAL SYNTHETIC FUNCTIONS ONLY. Not UniTraj or native validation evidence."""
import numpy as np


class FixtureBase:
    def preprocess(self,scenario):
        ids=list(scenario['tracks'])
        data={'track_infos':{'object_id':ids,'trajs':scenario['history']},
              'object_summary':scenario['metadata']['object_summary']}
        self.trajectory_filter(data)
        data['tracks_to_predict']={'track_index':[1,0]}
        return data

    def trajectory_filter(self,data):
        return {tid:{'track_index':i,'track_id':tid} for i,tid in enumerate(data['object_summary']) if i<2}

    def process(self,internal_format):
        h=internal_format['track_infos']['trajs'];indices=np.array([1,0])
        arrays=self.get_agent_data(h[indices,-1],h,indices)
        return [dict(center_objects_id=np.str_(internal_format['track_infos']['object_id'][i]),
                     obj_trajs_pos=arrays[2][c],obj_trajs_last_pos=arrays[3][c],
                     obj_trajs=arrays[0][c],obj_trajs_mask=arrays[1][c]) for c,i in enumerate(indices)]

    def get_agent_data(self,center_objects,obj_trajs_past,track_index_to_predict):
        valid_past_mask=obj_trajs_past[:,:,-1].sum(-1)!=0
        obj_trajs_mask=np.tile(obj_trajs_past[valid_past_mask,:,-1],(2,1,1))
        obj_trajs_data=np.tile(obj_trajs_past[valid_past_mask],(2,1,1,1))
        object_dist_to_center=np.tile(np.arange(obj_trajs_data.shape[1],dtype=np.float64),(2,1))
        if getattr(self,'tie_fixture',False):object_dist_to_center[:,4]=3.0
        topk_idxs=np.argsort(object_dist_to_center,axis=-1)[:,:15]
        selected=np.take_along_axis(obj_trajs_data,topk_idxs[:,:,None,None],axis=1)
        selected=np.pad(selected,((0,0),(0,15-selected.shape[1]),(0,0),(0,0)))
        mask=selected[:,:,:,-1].astype(bool)
        return (selected,mask,selected[:,:,:,:3],selected[:,:,-1,:3],
                np.zeros((2,15,60,4)),np.zeros((2,15,60),dtype=bool),
                np.zeros((2,60,4)),np.zeros((2,60)),np.zeros(2),np.zeros(2,dtype=np.int64))
