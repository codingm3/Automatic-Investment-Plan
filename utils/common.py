import os
import time
import logging
from binance_sdk_spot.spot import Spot, ConfigurationRestAPI, SPOT_REST_API_PROD_URL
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

env = CFG.get('exchange', 'env')
if env == 'prd':
    base_url = SPOT_REST_API_PROD_URL

    api_key = CFG.get('exchange', 'prd_api_key')
    api_secret = CFG.get('exchange', 'prd_api_secret')
else:
    base_url = "https://testnet.binance.vision"

    api_key = CFG.get('exchange', 'dev_api_key')
    api_secret = CFG.get('exchange', 'dev_api_secret')

configuration_rest_api = ConfigurationRestAPI(
    api_key=api_key,
    api_secret=api_secret,
    base_path=base_url
)
# client = Spot(api_key=api_key, api_secret=api_secret, proxies=proxies, base_url=base_url)
client = Spot(config_rest_api=configuration_rest_api)


def get_now_time():
    """
    获取当前整数时间戳
    """
    return int(round(time.time() * 1000))

