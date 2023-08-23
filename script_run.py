import time
from scripts.update_order import update_order


if __name__ == '__main__':
    while True:
        update_order()
        time.sleep(28800)  # 等待8小时
