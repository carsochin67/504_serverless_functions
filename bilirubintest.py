import requests
# Use your function's exact trigger URL here:
url = "https://serverlessfunctions-1015529590183.europe-west1.run.app"   # e.g. https://abc123-europe-west1.a.run.app

body = {
    "bilirubin": 5.0
}

response = requests.post(url, json=body)

print(response.text)   