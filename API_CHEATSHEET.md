# API call cheat sheet

## 1. What to find in the docs
| Look for | Example (AbuseIPDB) | Goes in |
|---|---|---|
| **Base URL + endpoint** | `https://api.abuseipdb.com/api/v2/check` | `url` |
| **Method** | GET = read data, POST = send/create data | `requests.get` / `requests.post` |
| **Auth** | header `Key: <your key>` (not Bearer) | `headers` |
| **Parameters** | `ipAddress`, `maxAgeInDays` | `params` (GET) or `json` (POST) |
| **Response shape** | everything sits inside `"data"` | `response.json()["data"]` |
| **Rate limit** | 1,000 checks/day on the free plan [verify] | be polite, `time.sleep(1)` |

Tip: the docs' **cURL** example has it all. Each `-H` is a header, `-d` / `--data-urlencode` is a param.

## 2. The template
```python
import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("NAME_IN_ENV")      # quotes = the NAME in .env

url = "https://api.example.com/v1/thing"
headers = {"Key": API_KEY, "Accept": "application/json"}   # no quotes = the VALUE
params = {"param1": "value"}

response = requests.get(url, headers=headers, params=params, timeout=10)
print(response.status_code)             # check this first
response.raise_for_status()             # stop loudly on errors
data = response.json()                  # JSON -> Python dictionary
```

## 3. Read the payload before using it
```python
import json
print(json.dumps(data, indent=4))       # pretty-print to see the shape
```
- `{ }` = dictionary -> `data["key"]`
- `[ ]` = list -> `data[0]`, or loop: `for item in data:`
- nested -> chain them: `data["data"]["isp"]`
- might be missing -> `data.get("key")` returns `None` instead of crashing

## 4. Status codes
| Code | Means | Usual fix |
|---|---|---|
| 200 | Worked | - |
| 400 | Bad request | wrong/missing param name |
| 401 | Unauthorized | key missing, wrong, or `.env` not saved |
| 403 | Forbidden | key lacks permission |
| 404 | Not found | wrong URL / endpoint |
| 429 | Too many requests | rate limit, slow down or wait |
| 500+ | Server's problem | try again later |

## 5. Auth styles
| Style | Header |
|---|---|
| API key header | `"Key": API_KEY` or `"x-apikey": API_KEY` (VirusTotal) |
| Bearer token | `"Authorization": f"Bearer {TOKEN}"` |
| No auth | nothing (GitHub public, Shodan InternetDB) |

## 6. Before you run
- [ ] key in `.env`, `.env` saved, `.env` in `.gitignore`
- [ ] venv on: `(.venv)` showing
- [ ] file saved (Cmd + S)
- [ ] `timeout=` set
