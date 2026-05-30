import sys
import urllib.request
import json
import urllib.error


if len(sys.argv) != 2:
    print("You haven't provided a username.")
    sys.exit(1)

username = sys.argv[1]
url = f"https://api.github.com/users/{username}/events"

print(url)

try:
    response = urllib.request.urlopen(url)

    data = response.read()

    text = data.decode("utf-8")
    events = json.loads(text)

    for event in events:
            
        event_type = event["type"]
        details = event["repo"]["name"]

        if event_type == "PushEvent":
            print(f"Pushed to {details}")
        elif event_type == "CreateEvent":
            print(f"Created {details}")
        elif event_type == "DeleteEvent":
            print(f"Deleted {details}")
        elif event_type == "ForkEvent":
            print(f"Forked {details}")  
        elif event_type == "PublicEvent":
            print(f"Created a public event {details}")
        elif event_type == "PullRequestEvent":
            print(f"Created a pull request {details}")
        else:
            print(f"Other event {event_type} on {details}")
                
except urllib.error.HTTPError as e:
    if e.code == 404:
        print("User not found.")
    else:
        print(f"HTTP Error: {e.code}")
    sys.exit(1)
    

except urllib.error.URLError:
    print("Unable to connect to GitHub.")
    sys.exit(1)

except Exception as e:
    print(f"Unexpected error: {e}")
    sys.exit(1)