import asyncio
from os import getenv

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from app.handlers import router
from app.scheduler import setup_scheduler


load_dotenv()
TOKEN = getenv('TOKEN', '')
CHAT_ID = int(getenv('CHAT_ID', '0'))
THREAD_ID = int(getenv('THREAD_ID', '0'))

bot = Bot(token=TOKEN)
dp = Dispatcher()


async def main():
    dp.include_router(router)
    scheduler = setup_scheduler(bot, CHAT_ID, THREAD_ID)
    scheduler.start()
    print('started')
    await dp.start_polling(bot, chat_id=CHAT_ID, thread_id=THREAD_ID)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('exit')
