import logging
import os
from logging.handlers import RotatingFileHandler

def configure_logging():
    LOG_DIR = "logs"
    LOG_MAX_BYTES = 5 * 1024 * 1024
    LOG_BACKUP_COUNT = 5

    os.makedirs(LOG_DIR, exist_ok=True)

    # Format log message
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # File handler
    file_handler = RotatingFileHandler(
        os.path.join(LOG_DIR, "app.log"),
        maxBytes=LOG_MAX_BYTES,
        backupCount=LOG_BACKUP_COUNT,
    )
    file_handler.setFormatter(formatter)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # Set up logging
    logging.basicConfig(
        level=logging.INFO,
        handlers=[file_handler, console_handler],
    )
