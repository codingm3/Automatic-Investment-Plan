import time
from utils.common import logging
from utils.common import CFG, client, get_now_time
from utils.databases import Mysql
from utils.db_model import Order
from utils.notification import tg_send_message

# 定投策略参数
total_investment = 100000
investment_day = 365
drop_investment_rate = 0.03
daily_investment = total_investment / investment_day  # 每天定投金额
hourly_investment = daily_investment / 24  # 每小时定投金额
highest_price = 4800  # ETH的历史最高价
exchange = CFG.get('exchange', 'exchange')
session = Mysql().orm_session()


# 获取当前交易对价格
def get_symbol_price(symbol):
    # 在此处编写获取ETH价格的代码
    # 返回当前ETH价格
    result = client.ticker_price(symbol)

    return float(result['price'])  # 示例值，假设当前ETH价格为2500 USDT


# 计算定投倍率
def calculate_investment_rate(current_price):
    rate = 1  # 默认倍率为1

    # 计算跌幅
    drop = (highest_price - current_price) / highest_price

    # 根据跌幅计算倍率
    if 0 <= drop < 0.5:
        rate = drop * 0.5 + 1
    elif 0.5 <= drop < 0.7:
        rate = drop * 1 + 1
    elif 0.7 <= drop < 0.8:
        rate = drop * 1.5 + 1
    elif 0.8 <= drop < 0.9:
        rate = drop * 2 + 1
    elif drop >= 0.9:
        rate = 100

    return rate


def get_account_balance(currency):
    result = client.account()
    balance = 0
    for event in result['balances']:
        if currency == event['asset']:
            balance = event['free']
            break

    return float(balance)


# 获取24小时均线跌幅
def get_3d_and_24_ma_drop(symbol):
    # 在此处编写获取24小时、3日均线跌幅的代码
    # 返回24小时均线跌幅
    result = client.klines(symbol, "1d", limit=3)

    d3_open_price = float(result[0][1])
    d1_open_price = float(result[2][1])
    current_price = float(result[2][4])
    # current_price = 1900

    d3_drop = (d3_open_price - current_price) / d3_open_price
    d1_drop = (d1_open_price - current_price) / d1_open_price

    return d3_drop, d1_drop  # 示例值，假设24小时均线跌幅为5%


def update_order(result, order_info):
    order_info.f_transact_time = result['transactTime']
    order_info.f_executed_qty = result['executedQty']
    order_info.f_status = result['status']
    order_info.f_ex_order_id = result['orderId']
    fee = 0
    fee_currency = 'USDT'
    for event in result['fills']:
        fee = fee + float(event['commission'])
        fee_currency = event['commissionAsset']

    order_info.f_fee = fee
    order_info.f_fee_currency = fee_currency
    order_info.f_updated_at = get_now_time()

    session.commit()


# 执行定投策略
def execute_investment_strategy(symbol):
    while True:
        balance = get_account_balance('USDT')
        if balance < 10:
            break
        current_price = get_symbol_price(symbol)
        investment_rate = calculate_investment_rate(current_price)
        d3_drop, d1_drop = get_3d_and_24_ma_drop(symbol)
        investment_amount = hourly_investment
        if investment_rate == 100:
            investment_amount = balance
        elif d1_drop > 0.05 and d3_drop > 0.08:
            if balance > (total_investment * drop_investment_rate):
                investment_amount = total_investment * drop_investment_rate
            else:
                investment_amount = balance
        else:
            # 计算每小时定投金额
            hourly_investment_amount = hourly_investment * investment_rate
            if hourly_investment_amount > balance:
                investment_amount = balance
            else:
                investment_amount = hourly_investment_amount

        # 根据价格计算定投的数量，并进行格式化
        investment_quantity = investment_amount / current_price
        investment_quantity = float(format(investment_quantity, '.4f'))

        logging.info(f"当前账户余额: {balance}")
        logging.info(f"当前ETH价格: {current_price}")
        logging.info(f"定投倍率: {investment_rate}")
        logging.info(f"定投金额: {investment_amount}")
        logging.info(f"投资数量: {investment_quantity}")
        message = f"> 当前账户余额: {balance}\n > 当前ETH价格: {current_price}\n > 定投倍率: {investment_rate}\n" \
                  f"> 定投金额: {investment_amount}\n > 投资数量: {investment_quantity}"
        tg_send_message(message)

        order_info = Order(
            f_symbol=symbol,
            f_price=current_price,
            f_orig_qty=investment_quantity,
            f_cummulative_quote_qty=investment_amount,
            f_type="LIMIT",
            f_side="BUY",
            f_exchange=exchange,
            f_status="CREATE",
            f_strategy_id="1",
            f_created_at=get_now_time()
        )
        session.add(order_info)
        session.commit()

        # 在此处编写执行定投操作的代码
        # 例如，调用Binance API进行ETH买入操作
        params = {
            'symbol': symbol,
            'side': 'BUY',
            'type': 'LIMIT',
            'timeInForce': 'GTC',
            'quantity': investment_quantity,
            'price': current_price,
            'newClientOrderId': order_info.f_id
        }

        result = client.new_order(**params)
        logging.info(result)

        update_order(result, order_info)

        message = f"> 当前账户余额: {balance}\n > 当前ETH价格: {current_price}\n > 定投倍率: {investment_rate}\n" \
                  f"> 定投金额: {investment_amount}\n > 投资数量: {investment_quantity}"
        tg_send_message(message)

        time.sleep(3600)  # 等待1小时



