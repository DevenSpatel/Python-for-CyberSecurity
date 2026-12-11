import json

#json manipulation program
'''alert = '''
{
    "ip" : "10.0.0.25",
    "status" : "blocked",
    "attempts" : 25,
    "protocol" : "TCP"
}
'''

data = json.loads(alert)
print(data["ip"])
print(data["attempts"])

if data["attempts"] > 20:
    print("High suspicious activity detected!")
'''

#reversing the proccess through json dumps
alert = {
    "ip" : "10.0.0.25",
    "status" : "blocked",
    "attempts" : 25,
    "threat_level" : "high"
}

json_data = json.dumps(alert, indent=4)
print(json_data)

