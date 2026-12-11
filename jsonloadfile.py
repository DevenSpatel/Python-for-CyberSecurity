import json

with open("security_alert.json", "r") as file:
    data = json.load(file)

if data["threat_level"] == "high":
    print("Immediate attention required")