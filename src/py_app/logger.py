import logging
import sys

logger = logging.getLogger("py_app")
logger.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(formatter)

if not logger.hasHandlers():
    logger.addHandler(handler)
