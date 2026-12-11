import json

alert1 = '{"ip" : "192.168.1.5}, "status" : "blocked"'
alert2 = '{"ip" : "197.168.1.5", "status" : "blocked"}'

try:
    data = json.loads(alert1)
    print(data)
except json.JSONDecodeError:
    print("Invalid Json data detected for first alert")

try:
    data2 = json.loads(alert2)
    print(data2)
except json.JSONDecodeError:
    print("Invalid json data detected for second alert")