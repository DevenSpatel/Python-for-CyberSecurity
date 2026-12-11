import json

alert = {
    "ip" : "10.0.0.25",
    "status" : "blocked",
    "attempts" : 25,
    "threat_level" : "high"
}

with open("security_alert.json", "w") as file:
    json.dump(alert, file, indent=4)

print("Security alert saved successfully!")