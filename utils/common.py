import os
import time
import logging
from binance.spot import Spot
from configparser import ConfigParser

PWD = os.path.dirname(os.path.realpath(__file__))
CFG = ConfigParser()
CFG.read(PWD + '/../config/config.ini')

log_dir = os.path.join(PWD, '../logs')
logging.basicConfig(filename=f"{log_dir}/activity.log",
                    filemode="a",
                    level=logging.INFO,
                    format='%(asctime)s %(levelname)s %(message)s',
                    datefmt='%a, %d %b %Y %H:%M:%S')

# proxies = {'https': 'http://127.0.0.1:7890'}
# base_url = 'https://testnet.binance.vision'

api_key = CFG.get('exchange', 'api_key')
api_secret = CFG.get('exchange', 'api_secret')

# client = Spot(api_key=api_key, api_secret=api_secret, proxies=proxies, base_url=base_url)
client = Spot(api_key=api_key, api_secret=api_secret)


def get_now_time():
    """
    获取当前整数时间戳
    """
    return int(round(time.time() * 1000))

