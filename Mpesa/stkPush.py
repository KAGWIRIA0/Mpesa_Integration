import requests
from datetime import datetime
import json
import base64
from django.http import JsonResponse
from .generateaccesstoken import get_access_token


def initiate_stk_push(request):
    access_token_response = get_access_token(request)

    if isinstance(access_token_response, JsonResponse):
        access_token = access_token_response.content.decode('utf-8')
        access_token_json = json.loads(access_token)
        access_token = access_token_json.get('access_token')

        if access_token:
            amount = "1"
            phone = "254790535016"
            passkey = "bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919"
            business_short_code = '174379'
            process_request_url = 'https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest'
            callback_url = "https://mydomain.com/mpesa-express-simulate/"
            timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
            password = base64.b64encode((business_short_code + passkey + timestamp).encode()).decode()
            party_a = phone
            party_b = '174379'
            account_reference = 'Test'
            transaction_desc = 'Test'

            stk_push_headers = {
                'Content-Type': 'application/json',
                'Authorization': 'Bearer ' + access_token
            }

            stk_push_payload = {
                'BusinessShortCode': business_short_code,
                'Password': password,
                'Timestamp': timestamp,
                'TransactionType': 'CustomerPayBillOnline',
                'Amount': amount,
                'PartyA': party_a,
                'PartyB': party_b,
                'PhoneNumber': phone,
                'CallBackURL': callback_url,
                'AccountReference': account_reference,
                'TransactionDesc': transaction_desc
            }

            try:
                response = requests.post(
                    process_request_url,
                    headers=stk_push_headers,
                    json=stk_push_payload
                )
                response.raise_for_status()
                return JsonResponse(response.json())

            except requests.exceptions.RequestException as e:
                return JsonResponse({'error': str(e)}, status=500)

        else:
            return JsonResponse({'error': 'Access token not found'}, status=400)

    else:
        return JsonResponse({'error': 'Failed to get access token'}, status=500)