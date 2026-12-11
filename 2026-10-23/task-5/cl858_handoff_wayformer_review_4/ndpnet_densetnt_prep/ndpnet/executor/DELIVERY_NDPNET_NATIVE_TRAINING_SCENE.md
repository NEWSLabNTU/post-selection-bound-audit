# NDPNet native input graph from one real WOMD training Scenario

Tier 1 - Extrapolating this scene to the training population could bias the choice of time anchor and supervision. The raw scenario, member receipt, source and resulting graph permit an independent readback.
Action: none

The PC built the native CPU input graph from record 0 of training shard 00008, scenario 7e56d643fe08a4ed. The original 91-frame payload is 1,022,286 bytes. The reference member IDs are 0, 1, 7, 9 and 35. The SDC has ID 35. The SHA of the input payload and the scenario ID matched the shared receipt. Scope comprises the source implementation's own 11-history/80-future convention, without fixing that convention for the research design. No GPU, checkpoint, forward, optimizer or evaluation split was used. [C01][C02][C03][C04][C05][N01]

## Physical identity and the two time anchors

| Accepted training track | Original index | Native graph index | Raw frame 20 valid | Published tracks-to-predict mask | Native future valid rows |
|---|---:|---:|---|---|---:|
| 0 | 0 | 0 | yes | yes | 80 |
| 1 | 1 | 1 | yes | no | 56 |
| 7 | 7 | 7 | yes | yes | 80 |
| 9 | 9 | absent | yes | absent | — |
| 35 (SDC) | 24 | 9 | yes | no | 80 |

These five tracks belong to the prior frame-20 reference membership. The native 11-frame history ending at raw frame 10 retained four of them, with ten valid history-vector rows per retained member. Its tracks-to-predict mask marked two. Track 9 is observed at raw frame 20 and absent from the source-window graph. Its disappearance demonstrates the effect of carrying that native historical eligibility into a different target population. The target mask here represents one input field; the published training loss also considers other categories. [C02][C04][C06][C07]

## Map graph and measured cost

The scene contained 25 original tracks. Native feature construction produced 10 agents, 65 map polygons, 24,614 points, 24,614 point-to-polygon edges and 202 polygon topology edges. The polygons comprise 54 freeway and 11 surface-street lanes. Point sides comprised 10,683 left-boundary, 11,408 right-boundary and 2,523 centerline points. The map's signal mask had shape 65 by 11 and zero active cells. This scene provides geometric and lane-topology evidence. Positive signal states and the polygon interpolation branches had zero scene support. [C04]

Elapsed seconds on this Windows CPU process were 0.04480 for descriptor/scene decoding and setup, 0.00816 for agent features, 0.07297 for map features and 0.01096 for graph assembly, validation and serialization. The serialized input graph is 1,087,369 bytes [C13]. Timings exclude Python startup and initial package imports. The one-scene measurement does not establish aggregate time, disk footprint, training throughput or launch readiness. [C04][C05][N01]

## Producer, configuration and limitations

The executor reused the earlier synthetic run's CPython 3.9 environment with CPU Torch and PyG, adding Shapely 2.0.7 and protobuf 4.25.8 under the new task's private folder. The sibling's real training record supplied the serialized Scenario and transitive message descriptors. The adapter reads them with the genuine protobuf types, supplies the map enum classes to the source module, and uses a PyG dataset subclass that skips split-wide disk lifecycle methods. It calls the upstream agent and map feature builders on the intact Scenario. The private source copy applies the straight-segment interpolation repair and delays TensorFlow import until the file-based TFRecord reader actually runs. This single-scene entry consumed the shared serialized payload directly. The source checkout used by the survey remains identified by the governing dispatch. [C01][C03][C05][C08][C09][C10][N01]

The graph passed PyG structural validation. PyG warned that the agent node type has no stored incident edge type. The input includes the map edges listed above; the encoder constructs its temporal and radius edges in the model path. PyG also reported an unavailable optional spline convolution extension. Model execution and that extension are outside this observation. No training time or ranking effect was measured. [C04][C05][C11][C12][N01]

The generation command used the old environment's Python with bytecode disabled to execute build_training_scene_graph.py, supplying the bound payload, descriptor, member receipt and a fresh output path, in that order; JSON stdout and stderr are adjacent to the output. The input/script digest inventory was recorded before execution. No formal model configuration was selected. [C01][C02][C03][C04][C05][C08][C09][C10][C11][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\matched_training_scenario.pb | 4257f87164f268c953daa6964a9641894de995cf31f4e55ea8f889fe46955166
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\matched_training_member.json | 10120fd9cce9e560497c2096d2062730e53e87eb44db6db6d21ee6fed6765937
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\scenario_descriptor_set.pb | 3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\records\native_graph.json | 05e801440aaf2306f62d655920901e8f36ea33a5cc8e441269aaa0af714ada1f
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\build_training_scene_graph.py | dbec61dfa29536c61464ee078fb33890e6fa599e712a5567b7556cbdd4aec6f2
C06 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\datasets\waymo_dataset.py | 241 | contains "for state in track.states[:self.num_historical_steps]"
C07 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 189 | contains "data['agent']['target_mask']"
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 09255ab448d0ed5aa29c3928b31c98292430277850dfac224122a101957fcc6d
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\records\input_digests.txt | a0018bf204c48cffcfe234c6975c0268a6b55bf6af8a173bfcfdfa296a42bbe3
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\DISPATCH_NDPNET_WOMD_PREPARATION.md | bf03123e56cf7284d892544de5a7df2b78a005bf84f0383ebf329f98ecbcf088
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\records\native_graph_stderr.txt | 5ad679869ce727b0527543b833d5b826a5a855eba1138c2f6d8d184a3b07ecf4
C12 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\modules\NDPNet_agent_encoder.py | 173 | contains "edge_index_pl2a = radius("
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\records\native_graph.pt | de0630369fd77525a8dfa29853c50083944d08e8dafc13a5cd11df4325cc7459
N01 | nocode | This one-scene preparation and its scientific scope, environment and timing exclusions.
```
