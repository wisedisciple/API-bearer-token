import requests

JAMF_URL = "YOUR URL"
CLIENT_ID = "YOUR ID"
CLIENT_SECRET = "YOUR SECRET"


token_url = f"{JAMF_URL}/api/oauth/token"
headers = {"Content-Type": "application/x-www-form-urlencoded"}
data = {
    "grant_type": "client_credentials",
    "client_id": CLIENT_ID,
    "client_secret": CLIENT_SECRET
}

try:
    response = requests.post(token_url, headers=headers, data=data)
    response.raise_for_status()  # Raise an exception for HTTP errors
    token_data = response.json()
    access_token = token_data.get("access_token")
    print(f"Access Token: {access_token}")
except requests.exceptions.RequestException as e:
    print(f"Error obtaining token: {e}")
    access_token = None
  
