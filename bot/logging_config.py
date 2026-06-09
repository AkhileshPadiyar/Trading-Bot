import logging
import os

def setup_logging():
    log_file = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "trading_bot.log"
    )

    logging.basicConfig(
        level = logging.INFO,
        format = "%(asctime)s [%(levelname)s] %(message)s" ,
        handlers = [logging.FileHandler(log_file),
        logging.StreamHandler()]
    )