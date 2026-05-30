# GitHub-User-Activity

This small CLI tool fetches the recent public events for a GitHub user and prints a concise, human-readable summary of activity types (Push, Create, Delete, Fork, Pull Request, etc.). It's implemented in plain Python using the standard library (`urllib.request` and `json`) so it runs without extra dependencies.

**What the script does**

- Accepts a single command-line argument: a GitHub username.
- Builds the GitHub Events API URL: `https://api.github.com/users/<username>/events`.
- Sends a GET request with a `User-Agent` header to comply with GitHub API expectations.
- If the request succeeds, reads the response body (JSON), decodes it to text, and parses it with `json.loads()` into Python objects.
- Iterates the returned events and prints a short message for each recognized event type (for example: `Pushed to owner/repo`, `Created owner/repo`, `Forked owner/repo`).

**Error handling**

- Validates that a username argument is provided and exits with an explanatory message if not.
- Wraps the network request in `try/except` blocks:
	- `HTTPError` is caught first — a `404` prints `User not found.` while other HTTP codes print the response body for diagnosis.
	- `URLError` covers network/SSL/name resolution issues and prints the underlying reason.
	- A final generic `Exception` handler prints unexpected errors and exits non-zero.

**Notes about SSL on macOS**

If you installed Python from python.org on macOS you may need to run the bundled `Install Certificates.command` once to populate the system cert store used by Python's SSL. If you see `ssl.SSLCertVerificationError`, run the following (adjust the Python version path if different):

```bash
/Applications/Python 3.14/Install Certificates.command
```

Alternatively, installing `certifi` and pointing `SSL_CERT_FILE` at its bundle is another option for environments where the macOS installer isn't available.

**How to run**

```bash
python3 app.py <github-username>
# example
python3 app.py gamiduwelikanna
```
Thank You!
