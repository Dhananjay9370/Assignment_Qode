from loguru import logger

def get_logger():
    logger.add('logs/app.log', rotation='1 MB')
    return logger
