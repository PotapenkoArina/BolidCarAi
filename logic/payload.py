import json

def serialize_payload(data: dict):
    return json.dumps(data)

def deserialize_payload(json_string: str):
    return json.loads(json_string)

