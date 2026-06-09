def validate_inputs(symbol, side, order_type, quantity, price = None):
    valid_sides = ["BUY", "SELL"]
    valid_types = ["MARKET", "LIMIT"]

    if side not in valid_sides:
        raise ValueError(f"Invalid side : '{side}'. Must by BUY or SELL")
    
    if order_type not in valid_types:
        raise ValueError(f"Invalid order type : '{order_type}'. Must be MARKET or LIMIT.")
    
    if float(quantity) <= 0:
        raise ValueError("Quantity must be greater than 0.")
    
    if order_type == "LIMIT" and (price is None or float(price) <= 0):
        raise ValueError("A valid price greater than 0 is required for LIMIT orders")