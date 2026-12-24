import base64
import os
from datetime import datetime

import requests
from dotenv import load_dotenv

from plugins.daraja_auth import get_mpesa_access_token

load_dotenv()


def send_stk_push(phone_number, amount=1):
    access_token = get_mpesa_access_token()
    url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
    headers = {"Authorization": f"Bearer {access_token}"}

    business_short_code = os.getenv("DARAJA_SHORTCODE", "")
    passkey = os.getenv("DARAJA_PASSKEY", "")
    callback_url = os.getenv("DARAJA_CALLBACK_URL", "")
    if not business_short_code or not passkey or not callback_url:
        raise ValueError(
            "Set DARAJA_SHORTCODE, DARAJA_PASSKEY, and DARAJA_CALLBACK_URL in your environment."
        )
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    # Generate Password: Base64(ShortCode + Passkey + Timestamp)
    password_str = business_short_code + passkey + timestamp
    password = base64.b64encode(password_str.encode()).decode()

    payload = {
        "BusinessShortCode": business_short_code,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone_number,
        "PartyB": business_short_code,
        "PhoneNumber": phone_number,
        "CallBackURL": callback_url,
        "AccountReference": "TraceBlockerPro",
        "TransactionDesc": "System Access Fee"
    }

    response = requests.post(url, json=payload, headers=headers, timeout=20)
    return response.json()


if __name__ == "__main__":
    test_number = os.getenv("DARAJA_TEST_PHONE", "")
    if not test_number:
        raise SystemExit("Set DARAJA_TEST_PHONE in your environment to run a test STK push.")
    print(f"Sending STK Push to {test_number}...")
    result = send_stk_push(test_number)
    print(result)