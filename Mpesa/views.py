from django.shortcuts import render
from Mpesa.generateaccesstoken import get_access_token
from Mpesa.stkPush import initiate_stk_push
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>M-Pesa API</h1><a href='/stkpush/'>Trigger STK Push</a> | <a href='/accesstoken/'>Get Token</a>")

