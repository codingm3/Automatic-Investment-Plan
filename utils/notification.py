import telegram
from utils.common import CFG
# from telegram.utils.request import Request

bot_token = CFG.get('telegram', 'token')
chat_id = CFG.get('telegram', 'chat_id')

# proxy = Request(proxy_url='http://127.0.0.1:7890')
# bot = telegram.Bot(token=bot_token, request=proxy)
bot = telegram.Bot(token=bot_token)


def tg_send_message(text):
    bot.send_message(chat_id=chat_id, text=text, parse_mode=telegram.ParseMode.HTML)

