from utils.common import client,get_now_time
from utils.databases import Mysql
from utils.db_model import Order


session = Mysql().orm_session()


def get_fee_info(symbol, order_id):
    trade_result = client.rest_api.my_trades(symbol=symbol, order_id=order_id)
    fee = 0
    fee_currency = 'USDT'
    for trade in trade_result.data():
        # 当开启平台币抵扣时，会存在手续费币种不同的情况
        fee = fee + float(trade.commission)
        fee_currency = trade.commission_asset

    return fee, fee_currency


def get_ex_order(symbol, order_id):
    order_info = client.rest_api.get_order(symbol=symbol, order_id=order_id)

    fee, fee_currency = get_fee_info(symbol, order_id)
    order_data = order_info.data()
    order_data.additional_properties = {"fee": fee, "fee_currency": fee_currency}

    return order_data


def update_order_status(db_order, ex_order_data):
    db_order.f_status = ex_order_data.status
    db_order.f_executed_qty = ex_order_data.executed_qty
    db_order.f_fee = ex_order_data.additional_properties.get("fee", 0)
    db_order.f_fee_currency = ex_order_data.additional_properties.get("fee_currency", 'USDT')
    db_order.f_updated_at = get_now_time()


def update_order():
    order_result = session.query(Order).filter(Order.f_status != 'FILLED', Order.f_exchange == 'binance').all()
    for order in order_result:
        symbol = order.f_symbol
        order_id = order.f_ex_order_id
        ex_order_data = get_ex_order(symbol, order_id)
        update_order_status(order, ex_order_data)

    session.commit()




