from sqlalchemy import UniqueConstraint
from sqlalchemy import Column, Integer, BigInteger, String, Text, DECIMAL
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Order(Base):
    __tablename__ = 't_order'

    f_id = Column(BigInteger, primary_key=True, autoincrement=True, comment='订单ID')
    f_symbol = Column(String(50), nullable=False, comment='交易对')
    f_price = Column(DECIMAL(18, 8), nullable=False, comment='订单价格')
    f_orig_qty = Column(DECIMAL(18, 8), nullable=False, comment='原始订单数量')
    f_executed_qty = Column(DECIMAL(18, 8), nullable=True, comment='成交订单数量')
    f_cummulative_quote_qty = Column(DECIMAL(18, 8), nullable=False, comment='交易金额')
    f_type = Column(String(30), nullable=False, comment='订单类型')
    f_side = Column(String(20), nullable=False, comment='订单方向')
    f_fee = Column(DECIMAL(18, 8), nullable=True, comment='手续费')
    f_fee_currency = Column(String(30), nullable=True, comment='手续费币种')
    f_ex_order_id = Column(BigInteger, nullable=True, comment='交易所订单ID')
    f_exchange = Column(String(10), nullable=True, comment='交易所')
    f_status = Column(String(30), nullable=False, comment='订单状态')
    f_transact_time = Column(BigInteger, nullable=False, default=0, comment='交易时间')
    f_strategy_id = Column(Integer, nullable=False, default=1, comment='策略ID')
    f_created_at = Column(BigInteger, nullable=False, default=0, comment='创建时间')
    f_updated_at = Column(BigInteger, nullable=False, default=0, comment='更新时间')

