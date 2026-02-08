import telegram
from telegram.request import HTTPXRequest
from utils.common import CFG

bot_token = CFG.get('telegram', 'token')
chat_id = CFG.get('telegram', 'chat_id')

# proxy = HTTPXRequest(proxy='http://127.0.0.1:7890')
# bot = telegram.Bot(token=bot_token, request=proxy)
bot = telegram.Bot(token=bot_token)


async def tg_send_message(text):
    async with bot:
        await bot.send_message(chat_id=chat_id, text=text, parse_mode='HTML')

