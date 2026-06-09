class OrderManger:
    
    def __init__(self, client):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price = None):

        params = {
            "symbol" : symbol.upper(),
            "side" : side.upper(),
            "type" : order_type.upper(),
            "quantity" : quantity
        }

        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        endpoint = "/fapi/v1/order"
        return self.client.send_signed_request("POST", endpoint, params)