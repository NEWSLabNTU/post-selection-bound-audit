"""Stand-in for google.protobuf (local test only; the package is not installed on this PC). Scenes are JSON bytes."""
import json, types


class _Type:
    TYPE_DOUBLE = 1
    type = 1


class _Scene:
    @staticmethod
    def FromString(raw):
        d = json.loads(raw.decode())
        tracks = [types.SimpleNamespace(id=t['id'], object_type=t['type'], states=[types.SimpleNamespace(**s) for s in t['states']])
                  for t in d['tracks']]
        return types.SimpleNamespace(tracks=tracks, map=d['map'])


class _Pool:
    def Add(self, d):
        pass

    def FindMessageTypeByName(self, name):
        return types.SimpleNamespace(fields_by_name={'center_x': _Type, 'center_y': _Type})


descriptor_pool = types.SimpleNamespace(DescriptorPool=_Pool)
descriptor_pb2 = types.SimpleNamespace(FileDescriptorSet=types.SimpleNamespace(FromString=lambda b: types.SimpleNamespace(file=[])))
message_factory = types.SimpleNamespace(GetMessageClass=lambda t: _Scene)
