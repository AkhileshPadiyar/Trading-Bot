# CODE_WALKTHROUGH.md

## Initial Setup

* Get the binance API key
* Create a virtual python environment

---

# loggin_config.py file

> This file stores the message into two places simultaneously: a permanent text file on your computer and your visible terminal screen.

## logging library

It provides functions to categorize events by importance (like standard information vs. critical errors).

## __file__

A special hidden variable in Python that points to the exact path of this current file (logging_config.py).

## os.path.dirname(__file__)

Looks one folder up, finding the bot/ directory.

## level=logging.INFO

Sets a filter threshold. It tells the logger to capture standard tracking information (INFO), warning signs (WARNING), and system crashes (ERROR), but ignore ultra-deep developer debugging noise (DEBUG).

## format="..."

Dictates exactly what every line in your diary text will look like.

| Component       | Description                                               |
| --------------- | --------------------------------------------------------- |
| `%(asctime)s`   | injects the exact timestamp of the event.                 |
| `%(levelname)s` | tags it with its severity (e.g., [INFO] or [ERROR]).      |
| `%(message)s`   | drops the actual text description you wrote in your code. |

Resulting text line looks like:

```text
2026-06-09 10:26:00 [INFO] Sending request to Binance...
```

## handlers

Handlers determine where the log entries are physically sent.

By providing a list of two separate handlers, you are instructing Python to do a split-stream broadcast:

### logging.FileHandler(log_file)

Takes every log message and writes it down into the permanent `trading_bot.log`

### logging.StreamHandler()

Takes those exact same messages and streams them directly onto your command prompt/terminal screen in real-time, saving you from having to use generic `print()` statements everywhere.

---

# bots/validators.py file

> Validates the request, to check it's valid or not.

---

# bots/client.py

> In programming, a Client is a specialized coordinator whose sole job is to talk to an outside computer (in this case, Binance's servers). Because trading platforms deal with money, they require you to cryptographically "sign" your messages so nobody can alter them in transit. This file acts as your bot's secure post office.

## imports

### time

Used to get the current exact time down to the millisecond (Binance rejects requests that are out of sync).

### hmac and hashlib

Digital security tools used to create a unique cryptographic signature (like a wax seal on a letter) using your secret key.

### requests

The standard Python library used to send messages over the internet to a web address.

### logging

Connects this file to the tracking diary system you built in the previous step.

---

## _generate_signature(self, query_string)

### _(underscore)

Represents a private variable or function.

It takes your message string (`query_string`), mixes it together with your `api_secret` using the SHA256 mathematical security algorithm, and outputs a long, unforgeable string of letters and numbers (`hexdigest`).

---

## send_signed_request

### parameters

| Parameter  | Description                                             |
| ---------- | ------------------------------------------------------- |
| `method`   | like POST to send data or GET to read data              |
| `endpoint` | the specific sub-page on Binance, like `/fapi/v1/order` |
| `params`   | a dictionary of order parameters                        |

### params['timestamp']

Calculates the current time in milliseconds and adds it to the order data.

Binance requires this to ensure an old, intercepted order cannot be replayed hours later.

### query_string

Converts your clean Python dictionary format into a single URL-compatible string.

Example:

```python
{"symbol": "BTC", "side": "BUY"}
```

becomes

```text
symbol=BTC&side=BUY
```

### logging.info

Automatically writes a timestamped record into your `trading_bot.log` file saying:

```text
Hey, I'm about to send a request to Binance now!
```

### raise Exception

The code deliberately crashes with Binance's exact error message so your bot doesn't keep running blindly.

### requests.exceptions.RequestException

This handles a total internet failure.

If your Wi-Fi drops out completely during Line 33, the requests library will freak out.

This catch block stops the program from throwing an ugly system crash screen; instead, it cleanly logs that a network failure happened, explains why, and halts the bot gracefully.

---

# bots/orders.py

> In software design, this file represents the Business Logic Layer. While your client.py file is a generic tool that knows how to send any signed message to Binance, it doesn't actually know what a "Market Buy" or a "Limit Sell" is.

> This orders.py file bridges that gap. It takes simple human concepts (like “I want to buy 0.01 Bitcoin right now”) and packages them into the specific data structures Binance expects before handing them off to the client.

## def place_order

### parameters

| Parameter    | Description                                                                                                                                                                                        |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `symbol`     | The trading pair (e.g., 'BTCUSDT').                                                                                                                                                                |
| `side`       | Direction ('BUY' or 'SELL').                                                                                                                                                                       |
| `order_type` | Execution style ('MARKET' or 'LIMIT').                                                                                                                                                             |
| `quantity`   | How much of the asset you want to trade.                                                                                                                                                           |
| `price`      | The target execution price. It defaults to None because a standard MARKET order executes instantly at whatever price the market is currently offering, making an explicit price input unnecessary. |

### params["price"]

Injects the custom target price.

### params["timeInForce"] = "GTC"

"GTC" stands for Good 'Til Cancelled.

This tells the exchange that if the market price isn't at your target right now, keep your order sitting open in the order book indefinitely until it hits that price or until you manually delete it.

---

# cli.py file

## libraries

### argparse

A built-in Python module that automatically parses terminal text options into clean variables (e.g., extracting BTCUSDT out of `--symbol BTCUSDT`).

### sys

Short for "System".

It provides deep control over the Python runtime environment, specifically allowing us to forcefully halt execution if an error occurs.

---

## parser

This block sets up the layout of your command line options.

### ArgumentParser()

Initializes a text collector interface configuration.

### add_argument(...)

Explicitly registers the exact input fields the terminal must support.

### required=True

Configures the option as mandatory.

If the user forgets to supply `--symbol`, the program halts automatically and lists instructions on how to use it.

### choices=[...]

Acts as a rigid hardware filter directly inside the CLI layer, instantly blocking inputs like:

```bash
--side HODL
```

before the script even executes.

---

## args = parser.parse_args()

This is the execution step for the parser.

It takes all the raw text parameters typed out in your command terminal, runs them through the definitions above, and groups them cleanly into an object variable named `args`.

You can now easily read inputs using:

```python
args.symbol
args.side
```
