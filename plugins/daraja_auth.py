import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

def get_mpesa_access_token():
    # Fetching from your .env file
    c_key = os.getenv("DARAJA_CONSUMER_KEY")
    c_secret = os.getenv("DARAJA_CONSUMER_SECRET")
    
    url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    
    try:
        r = requests.get(url, auth=HTTPBasicAuth(c_key, c_secret))
        r.raise_for_status()
        return r.json().get('access_token')
    except Exception as e:
        print(f"Connection Error: {e}")
        return None

# Adding this so we can test it directly
if __name__ == "__main__":
    token = get_mpesa_access_token()
    print(f"Token: {token[:15]}..." if token else "Failed")