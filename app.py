import sys
import urllib.request
import json



username = sys.argv[1]
url = f"https://api.github.com/users/{username}/events"
print(url)

response = urllib.request.urlopen(url)
print(response)

data = response.read()
print(data)

text = data.decode
print(text)

event = json.load(text)
print(event)