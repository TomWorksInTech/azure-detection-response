name = "Tom"
role = "Incident Response Analyst"
alerts_this_week = 12

print(name, "is an", role)
print("Alerts this week:", alerts_this_week)

alerts = ["phishing", "malware", "impossible travel"]

print(alerts)
print("First alert:", alerts[0])
print("Number of alerts:", len(alerts))

event = {
    "OperationalName": "User signed in",
    "Actor": "attacker@example.com",
    "Target": "billing-app"
}

print("Who did it:", event ["Actor"])
print("WHat they hit:", event['Target'])

if "credentials" in event["OperationalName"].lower():
    print("ALERT: new secret added to", event["Target"])
else:
    print("Nothing suspicious") 