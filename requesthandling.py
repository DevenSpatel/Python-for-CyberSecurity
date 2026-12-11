import requests

response = requests.get("https://api.github.com")

data = response.json()

print(data["current_user_url"])
print(data["followers_url"])
print(data["repository_search_url"])
print(type(response.text))
print(type(response.json()))