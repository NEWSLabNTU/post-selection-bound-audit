# Evidence for the consultation

## Study population and information
The aligned training pool covers 100 fixed WOMD v1.1 training shards and 48,379 input scenes. A physical join of the earlier training indices found 486,484 reference (scenario, center track) pairs and 507 additional MTR rows. The reference uses the filtered center tracks, not just the SDC and not the official tracks-to-predict list. Seed-specific physical orders are available for 20261006, 20261007 and 20261008. Eligibility uses the reference filtering policy, which can use full-track summaries for construction of the training population. This does not give the prediction model access to future samples at inference.

In a 91-frame, 10 Hz scenario numbered 0–90, previous training used observations 0–20 and labels 21–80. Native model examples ordinarily have 11 observations ending at 10 and 80 future frames. From raw 20 there are at most 70 real future frames. The scoring of ego Top-1 uses the first 30 future positions. The prospective users of either model need both inside-roster deletions and swaps with outside candidates, where available. A prior WOMD audit counted 4,972 / 3,247 / 1,084 of 5,858 retained windows with more than 14 / 31 / 63 non-ego actors, respectively. These are historical input counts using at least one valid observation in the full 21-frame history. They do not measure eligibility of the two native model paths or training-label completeness.

Training membership, membership order, prediction center, model node order and optimization batch are distinct. A training target can differ from the SDC. Observations available at decision time, per-target training labels and endpoint validity for evaluation are also distinct. For the proposed models there are no measured raw-label coverage counts, qualified pilot timing, GPU allocations or end-to-end native throughput in this consultation.

## Native routes
NDPNet uses a heterogeneous graph with lane topology, boundary geometry and traffic-light state. The released README uses WOMD 1.3, 11/80, six modes, batch 8 per device on four devices, a 30-step near branch and a 32-epoch budget. Its natural sampling unit is a scene with multiple supervised actors. An external fixed roster or single-center unit changes exposure and may change the loss weights. Its published checkpoint confirms the head/loss switches. In the retained configuration the vehicle heading term compares a predicted position-derived angle calculation to the x-scale channel. The target heading increment in code has the opposite subtraction order from the paper description. The effect on accuracy has not been measured.

M2I DenseTNT uses a Waymo Example parser and native Cython vectorization. Source data previously established are raw WOMD Scenario protos, not corresponding Examples. The model consumes actor and road polylines, goal candidates and physical frame information. A conversion that discards map geometry, changes traffic lights, or silently selects another center changes the study. The M2I marginal paper/reference supplies 30 epochs and an eight-device batch of 64, while the vector-only configuration differs from its released raster-plus-vector recipe. The native score decoder selects six goals after suppression, and their log scores are taken from a larger distribution. A final checkpoint and validation-based choice have different exposure implications. The other new line also has its own score convention.

Batch padding can change DenseTNT context through attention to padded keys. In its global graph the validity mask is constructed along a single axis; a longer batchmate can change the padding available to a scene. This is a code-level mechanism, not a measured effect size on the study population.

## Selected source excerpts
Line coordinates refer to the source repositories or retained training sources. Ellipses between excerpts indicate omitted code. Each excerpt below is reproduced without rewriting it.

### base_dataset.py (998–1020)

~~~

        tracks_to_preidct = {}
        for idx,(k,v) in enumerate(obj_summary.items()):
            type = v['type']
            positions = trajs[idx, :, 0:2]
            validity = trajs[idx, :, -1]
            if type not in ['VEHICLE', 'PEDESTRIAN', 'CYCLIST']: continue
            valid_ratio = v['valid_length']/v['track_length']
            if valid_ratio < 0.5: continue
            moving_distance = v['moving_distance']
            if moving_distance < 2.0 and type=='VEHICLE': continue
            is_valid_at_m = validity[current_idx]>0
            if not is_valid_at_m: continue

            # past_traj = positions[:current_idx+1, :]  # Time X (x,y)
            # gt_future = positions[current_idx+1:, :]
            # valid_past = count_valid_steps_past(validity[:current_idx+1])


            future_mask =validity[current_idx+1:]
            future_mask[-1]=0
            idx_of_first_zero = np.where(future_mask == 0)[0]
            idx_of_first_zero = len(future_mask) if len(idx_of_first_zero) == 0 else idx_of_first_zero[0]
~~~

### NDPNet.py (177–197)

~~~
    def training_step(self,
                      data,
                      batch_idx):
        if isinstance(data, Batch):
            data['agent']['av_index'] += data['agent']['ptr'][:-1]
        else:
            data['agent']['ptr'] = torch.tensor([0, data['agent']['num_nodes']], device=self.device)
            data['map_polygon']['ptr'] = torch.tensor([0, data['map_polygon']['num_nodes']], device=self.device)
            data['map_point']['ptr'] = torch.tensor([0, data['map_point']['num_nodes']], device=self.device)
        inds_last = (data['agent']['predict_mask'] *
                     torch.arange(1, data['agent']['predict_mask'].size(-1) + 1, device=self.device)).argmax(dim=-1)
        ped_cyc_mask = ((data['agent']['type'] == 2) | (data['agent']['type'] == 3)) & (inds_last >= 40)
        data['agent']['predict_mask'][~(data['agent']['target_mask'] |
                                        data['agent']['interact_mask'] |
                                        index_to_mask(data['agent']['av_index'], size=data['agent']['num_nodes']) |
                                        ped_cyc_mask), self.num_historical_steps:] = False

        reg_mask = data['agent']['predict_mask'][:, self.num_historical_steps:]
        cls_mask = data['agent']['predict_mask'][:, [40, 60, 90]].all(dim=-1)
        pred = self(data)

~~~

### NDPNet.py (247–273)

~~~
        head_l2_loss = compute_head_dynamic_loss(
            traj_refine_best=traj_refine_best,
            gt_target=data['agent']['target'],
            reg_mask=reg_mask,
            loss_steps=self.loss_steps,
            num_agents=data['agent']['num_nodes'],
            device=self.device,
            output_dim=self.output_dim,
            output_head=self.output_head,
            head_lr=self.head_lr,
            agent_type=data['agent']['type'],
        )

        cls_target = torch.zeros_like(pi)
        cls_target[torch.arange(cls_target.size(0)), best_mode] = 1.0
        ignore = is_match(pred=traj_refine[..., :2],
                        target=gt[..., :2],
                        head=(data['agent']['heading'][:, self.num_historical_steps:] -
                                data['agent']['heading'][:, self.num_historical_steps - 1].unsqueeze(-1)),
                        vel=data['agent']['velocity'][:, self.num_historical_steps - 1, :2])
        ignore[torch.arange(ignore.size(0)), best_mode] = 0.0
        cls_mask = cls_mask.unsqueeze(-1) & ~ignore.bool()
        cls_loss = self.cls_loss(pi, cls_target) * cls_mask
        cls_loss = cls_loss.sum() / cls_mask.sum().clamp_(min=1)
        cls_loss *= 10

        self.log('train_reg_loss_propose', reg_loss_propose, prog_bar=False, on_step=True, on_epoch=True, batch_size=1)
~~~

### utils.py (94–114)

~~~
        ptr: Optional[torch.Tensor] = None,
        joint: bool = False) -> torch.Tensor:
    thres = target.new_tensor([[2.0, 1.0], [3.6, 1.8], [6.0, 3.0]])
    num_steps = target.size(-2)
    eval_inds = target.new_tensor([num_steps * 3 // 8 - 1, num_steps * 5 // 8 - 1, num_steps - 1], dtype=torch.long)
    head = head[:, eval_inds]
    cos, sin = head.cos(), head.sin()
    rot_mat = torch.stack([torch.stack([cos, -sin], dim=-1),
                           torch.stack([sin, cos], dim=-1)],
                          dim=-2)
    displacement_vector = torch.matmul((pred[..., eval_inds, :2] -
                                        target[:, eval_inds, :2].unsqueeze(1)).transpose(-3, -2),
                                       rot_mat)
    vel_magnitude = torch.norm(vel[:, :2], p=2, dim=-1)
    scale = (vel_magnitude - 1.4) * 0.5 / (11.0 - 1.4) + 0.5
    scale[vel_magnitude < 1.4] = 0.5
    scale[vel_magnitude > 11.0] = 1.0
    thres = thres.unsqueeze(0) * scale.reshape(-1, 1, 1)
    match = (torch.abs(displacement_vector) < thres.unsqueeze(-2)).all(dim=-1).any(dim=-2)
    if joint:
        if mask is None:
~~~

### motion_consistency_loss.py (79–100)

~~~
        cur_pose = torch.zeros(num_agents, 1, output_dim).to(device)
        whole_traj_2d = torch.cat([cur_pose, traj_refine_best[:, :loss_steps, :output_dim]], dim=-2)
        motion_vector_2d = whole_traj_2d[:, 1:, :] - whole_traj_2d[:, :-1, :]
        head_cal = torch.atan2(motion_vector_2d[..., 1], motion_vector_2d[..., 0])
        pred_proximal_head = torch.concat(
            [cur_head, head_cal[:, :-1].unsqueeze(-1)], dim=-2).squeeze(-1)  # [N, T]
        dyn_head = pred_proximal_head + dt_theta
        # original index: output_dim + output_head (= output_dim + 0 = output_dim → scale_x)
        head_target = traj_refine_best[:, :loss_steps, output_dim + output_head]  # [N, T]

    head_l2_loss = (torch.norm(dyn_head.unsqueeze(-1) - head_target.unsqueeze(-1), p=2, dim=-1)
                    * reg_mask[:, :loss_steps])

    # Zero out non-vehicle agents
    head_l2_loss = head_l2_loss * vehicle_mask.unsqueeze(-1)

    head_lr_weight = torch.zeros(head_l2_loss.size()).to(device)
    for i in range(head_lr_weight.size(1)):
        head_lr_weight[:, i] = head_lr
    head_l2_loss = head_lr_weight * head_l2_loss
    head_l2_loss = head_l2_loss.sum(dim=0) / vehicle_mask.sum().clamp_(min=1)
    head_l2_loss = head_l2_loss.mean()
~~~

### dataset_waymo.py (540–572)

~~~
        select = None

        if not gt_future_is_valid[0, history_frame_num - 1]:
            return None
        last_valid_index = history_frame_num - 1

        speed = utils.get_dis_point2point((gt_trajectory[0, history_frame_num - 1, 5], gt_trajectory[0, history_frame_num - 1, 6]))
        waymo_yaw = gt_trajectory[0, last_valid_index, 4]
        track_type_int = tracks_type[0]
        trajectory_type = utils_cython.classify_track(gt_future_is_valid[0], gt_trajectory[0])
        headings = gt_trajectory[0, history_frame_num:, 4].copy()

        angle = -waymo_yaw + math.radians(90)

        normalizer = utils.Normalizer(gt_trajectory[0, last_valid_index, 0], gt_trajectory[0, last_valid_index, 1], angle)

        gt_trajectory[:, :, :2] = utils_cython.get_normalized(gt_trajectory[:, :, :2], normalizer)
        if 'train_reactor' in args.other_params:
            if 'gt_influencer_traj' in args.other_params:
                gt_influencer[:, :2] = utils_cython.get_normalized(gt_influencer[:, :2][np.newaxis, :], normalizer)[0]
            else:
                influencer_pred_rst[:, :, :2] = utils_cython.get_normalized(influencer_pred_rst[:, :, :2], normalizer)
        if 'relation_wpred' in args.other_params:
            gt_trajectory_pair[0, :, :, :2] = utils_cython.get_normalized(gt_trajectory_pair[0, :, :, :2], normalizer)
            gt_trajectory_pair[1, :, :, :2] = utils_cython.get_normalized(gt_trajectory_pair[1, :, :, :2], normalizer)

        labels = gt_trajectory[0, history_frame_num:history_frame_num + args.future_frame_num, :2].copy() * \
                 gt_future_is_valid[0, history_frame_num:history_frame_num + args.future_frame_num, np.newaxis]

        yaw_labels = gt_trajectory[0, history_frame_num:history_frame_num + args.future_frame_num, 2].copy() * \
                     gt_future_is_valid[0, history_frame_num:history_frame_num + args.future_frame_num]

        labels_is_valid = gt_future_is_valid[0, history_frame_num:history_frame_num + args.future_frame_num].copy()
~~~

### decoder.py (125–140)

~~~
                                       labels_is_valid: List[np.ndarray]):
        """
        Calculate loss for a training example
        """
        final_idx = mapping[i].get('final_idx', -1)
        gt_yaws = mapping[i].get('yaw_labels')
        gt_goal = gt_points[final_idx]
        DE[i][final_idx] = np.sqrt((highest_goal[0] - gt_points[final_idx][0]) ** 2 + (highest_goal[1] - gt_points[final_idx][1]) ** 2)
        loss[i] += F.nll_loss(scores.unsqueeze(0),
                              torch.tensor([mapping[i]['goals_2D_labels']], device=device))

        if 'tnt' in args.other_params or 'densetnt' in args.other_params:
            target_feature = self.goals_2D_mlps(
                torch.tensor(goals_2D[mapping[i]['goals_2D_labels']], dtype=torch.float, device=device))
            attention_states = self.tnt_cross_attention(
                target_feature.unsqueeze(0).unsqueeze(0), inputs[i][:inputs_lengths[i]].unsqueeze(0)).squeeze(0).squeeze(0)
~~~

### decoder.py (164–174)

~~~
            else:
                predict_traj = self.tnt_decoder(
                    torch.cat([hidden_states[i, 0, :], target_feature, attention_states], dim=-1)).view([self.future_frame_num, 2])
                loss[i] += args.traj_loss_coeff * F.smooth_l1_loss(predict_traj, torch.tensor(gt_points, dtype=torch.float, device=device))

                if args.short_term_loss_coeff > 0:
                    # Add additional regression loss at critical points (3s and 5s).
                    if predict_traj.shape[0] > 30:
                        loss[i] += args.short_term_loss_coeff * F.smooth_l1_loss(predict_traj[29], torch.tensor(gt_points[29], dtype=torch.float, device=device))
                    if predict_traj.shape[0] > 50:
                        loss[i] += args.short_term_loss_coeff * F.smooth_l1_loss(predict_traj[49], torch.tensor(gt_points[49], dtype=torch.float, device=device))
~~~

### decoder.py (188–199)

~~~
        """
        if args.do_train:
            final_idx = mapping[i].get('final_idx', -1)
            assert labels_is_valid[i][final_idx]

        gt_points = labels[i].reshape([self.future_frame_num, 2])

        stage_one_topk_ids = None
        goals_2D_tensor = torch.tensor(goals_2D, device=device, dtype=torch.float)
        get_scores_inputs = (inputs, hidden_states, inputs_lengths, i, mapping, device)

        scores = self.get_scores(goals_2D_tensor, *get_scores_inputs)
~~~

### vectornet.py (278–291)

~~~

        if 'train_relation' in args.other_params and 'raster_only' in args.other_params:
            return self.decoder(mapping, batch_size, lane_states_batch, None, None, None, device)

        inputs, inputs_lengths = utils.merge_tensors(element_states_batch, device=device)
        max_poly_num = max(inputs_lengths)
        attention_mask = torch.zeros([batch_size, max_poly_num, max_poly_num], device=device)
        for i, length in enumerate(inputs_lengths):
            attention_mask[i][:length][:length].fill_(1)

        hidden_states = self.global_graph(inputs, attention_mask, mapping)

        utils.logging('time3', round(time.time() - starttime, 2), 'secs')

~~~
