import ipaddress
import os
import sys
import json

import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("ABUSEIPDB_KEY")

def check_abuseipdb(ip):
#api endpoints
    url = 'https://api.abuseipdb.com/api/v2/check'

#send request for API DATA

    headers = {
    'Accept': 'application/json',
    'Key': API_KEY

    }
    
    params = {
    "ipAddress": ip, 

    "maxAgeInDays": 90

    }
    response= requests.get(url, headers=headers, params=params, timeout= 15)
    response.raise_for_status()
    return response.json()["data"]

print(check_abuseipdb("8.8.8.8"))


