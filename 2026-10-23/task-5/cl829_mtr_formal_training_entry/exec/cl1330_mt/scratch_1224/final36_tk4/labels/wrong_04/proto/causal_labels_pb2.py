"""Made-up stand-in for the generated module: the message is JSON here. 241 has the generated one and google.protobuf."""
import json
from types import SimpleNamespace


class CausalLabels:
    scenario_id, labeler_results = '', ()

    def ParseFromString(self, data):
        d = json.loads(data)
        self.scenario_id, self.labeler_results = d['id'], [SimpleNamespace(causal_agent_ids=x) for x in d['labelers']]
