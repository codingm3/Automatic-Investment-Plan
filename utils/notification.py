import telegram
from telegram.constants import ParseMode
from utils.common import CFG

bot_token = CFG.get('telegram', 'token')
chat_id = CFG.get('telegram', 'chat_id')

bot = telegram.Bot(token=bot_token)


def tg_send_message(text):
    bot.send_message(chat_id=chat_id, text=text, parse_mode=ParseMode.MARKDOWN_V2)

