import json

with open("sample_events.json") as f:
    events = json.load(f)

for event in events:
    if "credentials" in event["OperationName"].lower():
        print("ALERT:", event["Actor"], "added a secret to", event["Target"])
    else:
        print("OK:", event["OperationName"])
        