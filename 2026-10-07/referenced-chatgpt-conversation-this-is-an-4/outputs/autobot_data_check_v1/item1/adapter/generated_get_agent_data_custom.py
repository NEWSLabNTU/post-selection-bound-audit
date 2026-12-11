# verbatim copy of BaseDataset.get_agent_data with ONE line replaced by a selection hook
def get_agent_data_custom(
        self, center_objects, obj_trajs_past, obj_trajs_future, track_index_to_predict, sdc_track_index, timestamps,
        obj_types
):

    num_center_objects = center_objects.shape[0]
    num_objects, num_timestamps, box_dim = obj_trajs_past.shape
    obj_trajs = self.transform_trajs_to_center_coords(
        obj_trajs=obj_trajs_past,
        center_xyz=center_objects[:, 0:3],
        center_heading=center_objects[:, 6],
        heading_index=6, rot_vel_index=[7, 8]
    )

    object_onehot_mask = np.zeros((num_center_objects, num_objects, num_timestamps, 5))
    object_onehot_mask[:, obj_types == 1, :, 0] = 1
    object_onehot_mask[:, obj_types == 2, :, 1] = 1
    object_onehot_mask[:, obj_types == 3, :, 2] = 1
    object_onehot_mask[np.arange(num_center_objects), track_index_to_predict, :, 3] = 1
    object_onehot_mask[:, sdc_track_index, :, 4] = 1

    object_time_embedding = np.zeros((num_center_objects, num_objects, num_timestamps, num_timestamps + 1))
    for i in range(num_timestamps):
        object_time_embedding[:, :, i, i] = 1
    object_time_embedding[:, :, :, -1] = timestamps

    object_heading_embedding = np.zeros((num_center_objects, num_objects, num_timestamps, 2))
    object_heading_embedding[:, :, :, 0] = np.sin(obj_trajs[:, :, :, 6])
    object_heading_embedding[:, :, :, 1] = np.cos(obj_trajs[:, :, :, 6])

    vel = obj_trajs[:, :, :, 7:9]
    vel_pre = np.roll(vel, shift=1, axis=2)
    acce = (vel - vel_pre) / 0.1
    acce[:, :, 0, :] = acce[:, :, 1, :]

    obj_trajs_data = np.concatenate([
        obj_trajs[:, :, :, 0:6],
        object_onehot_mask,
        object_time_embedding,
        object_heading_embedding,
        obj_trajs[:, :, :, 7:9],
        acce,
    ], axis=-1)

    obj_trajs_mask = obj_trajs[:, :, :, -1]
    obj_trajs_data[obj_trajs_mask == 0] = 0

    obj_trajs_future = obj_trajs_future.astype(np.float32)
    obj_trajs_future = self.transform_trajs_to_center_coords(
        obj_trajs=obj_trajs_future,
        center_xyz=center_objects[:, 0:3],
        center_heading=center_objects[:, 6],
        heading_index=6, rot_vel_index=[7, 8]
    )
    obj_trajs_future_state = obj_trajs_future[:, :, :, [0, 1, 7, 8]]  # (x, y, vx, vy)
    obj_trajs_future_mask = obj_trajs_future[:, :, :, -1]
    obj_trajs_future_state[obj_trajs_future_mask == 0] = 0

    center_obj_idxs = np.arange(len(track_index_to_predict))
    center_gt_trajs = obj_trajs_future_state[center_obj_idxs, track_index_to_predict]
    center_gt_trajs_mask = obj_trajs_future_mask[center_obj_idxs, track_index_to_predict]
    center_gt_trajs[center_gt_trajs_mask == 0] = 0

    assert obj_trajs_past.__len__() == obj_trajs_data.shape[1]
    valid_past_mask = np.logical_not(obj_trajs_past[:, :, -1].sum(axis=-1) == 0)

    obj_trajs_mask = obj_trajs_mask[:, valid_past_mask]
    obj_trajs_data = obj_trajs_data[:, valid_past_mask]
    obj_trajs_future_state = obj_trajs_future_state[:, valid_past_mask]
    obj_trajs_future_mask = obj_trajs_future_mask[:, valid_past_mask]

    obj_trajs_pos = obj_trajs_data[:, :, :, 0:3]
    num_center_objects, num_objects, num_timestamps, _ = obj_trajs_pos.shape
    obj_trajs_last_pos = np.zeros((num_center_objects, num_objects, 3), dtype=np.float32)
    for k in range(num_timestamps):
        cur_valid_mask = obj_trajs_mask[:, :, k] > 0
        obj_trajs_last_pos[cur_valid_mask] = obj_trajs_pos[:, :, k, :][cur_valid_mask]

    center_gt_final_valid_idx = np.zeros((num_center_objects), dtype=np.float32)
    for k in range(center_gt_trajs_mask.shape[1]):
        cur_valid_mask = center_gt_trajs_mask[:, k] > 0
        center_gt_final_valid_idx[cur_valid_mask] = k

    max_num_agents = self.config['max_num_agents']
    object_dist_to_center = np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)

    object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10
    topk_idxs = self._select(object_dist_to_center, valid_past_mask, max_num_agents)

    topk_idxs = np.expand_dims(topk_idxs, axis=-1)
    topk_idxs = np.expand_dims(topk_idxs, axis=-1)

    obj_trajs_data = np.take_along_axis(obj_trajs_data, topk_idxs, axis=1)
    obj_trajs_mask = np.take_along_axis(obj_trajs_mask, topk_idxs[..., 0], axis=1)
    obj_trajs_pos = np.take_along_axis(obj_trajs_pos, topk_idxs, axis=1)
    obj_trajs_last_pos = np.take_along_axis(obj_trajs_last_pos, topk_idxs[..., 0], axis=1)
    obj_trajs_future_state = np.take_along_axis(obj_trajs_future_state, topk_idxs, axis=1)
    obj_trajs_future_mask = np.take_along_axis(obj_trajs_future_mask, topk_idxs[..., 0], axis=1)
    track_index_to_predict_new = np.zeros(len(track_index_to_predict), dtype=np.int64)

    obj_trajs_data = np.pad(obj_trajs_data, ((0, 0), (0, max_num_agents - obj_trajs_data.shape[1]), (0, 0), (0, 0)))
    obj_trajs_mask = np.pad(obj_trajs_mask, ((0, 0), (0, max_num_agents - obj_trajs_mask.shape[1]), (0, 0)))
    obj_trajs_pos = np.pad(obj_trajs_pos, ((0, 0), (0, max_num_agents - obj_trajs_pos.shape[1]), (0, 0), (0, 0)))
    obj_trajs_last_pos = np.pad(obj_trajs_last_pos,
                                ((0, 0), (0, max_num_agents - obj_trajs_last_pos.shape[1]), (0, 0)))
    obj_trajs_future_state = np.pad(obj_trajs_future_state,
                                    ((0, 0), (0, max_num_agents - obj_trajs_future_state.shape[1]), (0, 0), (0, 0)))
    obj_trajs_future_mask = np.pad(obj_trajs_future_mask,
                                   ((0, 0), (0, max_num_agents - obj_trajs_future_mask.shape[1]), (0, 0)))

    return (obj_trajs_data, obj_trajs_mask.astype(bool), obj_trajs_pos, obj_trajs_last_pos,
            obj_trajs_future_state, obj_trajs_future_mask.astype(bool), center_gt_trajs, center_gt_trajs_mask,
            center_gt_final_valid_idx,
            track_index_to_predict_new)
