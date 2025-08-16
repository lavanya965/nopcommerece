import logging

class Log_Maker:
    @staticmethod
    def log_gen():
        logging.basicConfig(filename=".\\logs\\nopcommerce.log")
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger

