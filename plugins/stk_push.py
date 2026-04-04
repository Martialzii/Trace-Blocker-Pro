import requests
from datetime import datetime
import base64
from plugins.daraja_auth import get_mpesa_access_token

def send_stk_push(phone_number, amount=1):
    access_token = get_mpesa_access_token()
    url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
    headers = {"Authorization": f"Bearer {access_token}"}
    
    # Standard Sandbox Credentials
    business_short_code = "174379"
    passkey = "bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919"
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
        "CallBackURL": "https://mydomain.com/path", 
        "AccountReference": "TraceBlockerPro",
        "TransactionDesc": "System Access Fee"
    }

    response = requests.post(url, json=payload, headers=headers)
    return response.json()

if __name__ == "__main__":
    # Target number: 254720976986
    test_number = "254720976986" 
    print(f"🚀 Sending STK Push to {test_number}...")
    result = send_stk_push(test_number)
    print(result)