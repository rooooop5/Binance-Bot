import logging
from rich.logging import RichHandler

FORMAT="[%(asctime)s] [%(levelname)s] | %(message)s"



def get_logger():
    log=logging.getLogger("trading_bot")
    log.setLevel(logging.INFO)
    if not log.handlers:
        formatter=logging.Formatter(FORMAT)
        file_handler=logging.FileHandler("trading_log.log")
        file_handler.setFormatter(formatter)
        log.addHandler(file_handler)
        log.propagate=False
    return log
