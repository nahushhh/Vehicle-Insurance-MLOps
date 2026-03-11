import logging
import os
from logging.handlers import RotatingFileHandler # A specialized tool that limits log file size and creates backup files when the limit is exceeded.
from datetime import datetime
from from_root import from_root # A utility function to get the root directory of the project, ensuring that log files are stored in a consistent location regardless of where the script is run from.

# defining constants for logging
LOG_DIR = 'logs'
LOG_FILE = f"{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"
MAX_LOG_SIZE = 5 * 1024 * 1024  # 10 MB
BACKUP_COUNT = 3

# constructing the path for the log file and creating the log directory if it doesn't exist
log_dir_path = os.path.join(from_root(), LOG_DIR)
os.makedirs(log_dir_path, exist_ok=True)
log_file_path = os.path.join(log_dir_path, LOG_FILE)

def configue_logger():
    """
    This function configures the logger to log messages to a file with rotation.
    It sets the logging level to INFO and specifies the format for log messages.
    """

    # creating a logger and setting the logging level to INFO
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

    # creating a rotating file handler
    file_handler = RotatingFileHandler(log_file_path, maxBytes=MAX_LOG_SIZE, backupCount=BACKUP_COUNT)
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.INFO)

    # creating a console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.INFO)

    # adding the handler to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

configue_logger()