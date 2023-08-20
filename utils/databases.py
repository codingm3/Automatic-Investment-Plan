
from utils.common import CFG
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session


class Mysql(object):

    def __init__(self):
        username = CFG.get('mysql', 'user')
        password = CFG.get('mysql', 'password')
        host = CFG.get('mysql', 'host')
        port = int(CFG.get('mysql', 'port'))
        database = CFG.get('mysql', 'db')

        self.mysql_url = 'mysql+pymysql://{}:{}@{}:{}/{}'.format(username, password, host, int(port), database)

    def orm_session(self):
        """
        创建ORM数据库连接
        """
        engine = create_engine(self.mysql_url,
                               max_overflow=0,
                               pool_size=50,
                               pool_timeout=30,
                               pool_recycle=-1)

        session_factory = sessionmaker(bind=engine)
        o_session = scoped_session(session_factory)

        return o_session




