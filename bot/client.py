import time
import hmac
import hashlib
import requests
import logging

class BinanceFuturesClient:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = "https://testnet.binancefuture.com"


    def _generate_signature(self, query_string):
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
    
    def send_signed_request(self, method, endpoint, params = {}):
        params['timestamp'] = int(time.time() * 1000)
        query_string = "&".join([f"{k}={v}" for k,v in params.items()])

        signature = self._generate_signature(query_string)
        url = f"{self.base_url}{endpoint}?{query_string}&signature={signature}"

        headers = {"X-MBX-APIKEY": self.api_key}

        logging.info(f"Sending {method} request to {endpoint} with params : {params}\n")

        try:
            response = requests.request(method, url, headers=headers)
            response_json = response.json()

            if response.status_code != 200:
                logging.error(f"API Error ({response.status_code}) : {response_json}")
                raise Exception(f"Binance API Error: {response_json.get('msg', 'Unknown Error')}")
            
            logging.info(f"API Response Successful : {response_json}")
            return response_json
        
        except requests.exceptions.RequestException as e:
            logging.error(f"Network Failure encountered: {str(e)}")
            raise Exception(f"Network Connection Failed: {str(e)}")
