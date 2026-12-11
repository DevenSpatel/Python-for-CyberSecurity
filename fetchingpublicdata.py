import requests

username = "DevWithOm"

url = f"https://api.github.com/users/{username}"

response = requests.get(url)

print(response.status_code)

data = response.json()

print("Username: ", data["login"])
print("Name: ", data["name"])
print("Public repos: ",data["public_repos"])
print("Followers: ",data["followers"])
print("Following: ",data["following"])

if response.status_code == 404:
    print("Github user not found!")