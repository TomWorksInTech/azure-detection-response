from detector import is_suspicious

def test_flags_new_secret():
    event = {"OperationName": "Add service principal Credentials"}
    assert is_suspicious(event) == True

def test_ignores_normal_signin():
    event = {"OperationName": "User signed in"}
    assert is_suspicious(event) == False