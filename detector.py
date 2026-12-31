def is_suspicious(event):
    return "credentials" in event["OperationName"].lower()