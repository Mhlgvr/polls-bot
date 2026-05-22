from datetime import datetime, timedelta

from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger


POLL_OPTIONS = ['+', '-']


def next_weekday(base: datetime, weekday: int) -> datetime:
    days_ahead = (weekday - base.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    return base + timedelta(days=days_ahead)


async def send_training_polls(bot: Bot, chat_id: int, thread_id: int):
    now = datetime.now()
    friday = next_weekday(now, 4)
    saturday = next_weekday(now, 5)

    await bot.send_poll(
        chat_id=chat_id,
        message_thread_id=thread_id,
        question=f'Тренировка {friday.strftime("%d.%m")} 20:00',
        options=POLL_OPTIONS,
        is_anonymous=False,
    )
    await bot.send_poll(
        chat_id=chat_id,
        message_thread_id=thread_id,
        question=f'Тренировка {saturday.strftime("%d.%m")} 20:30',
        options=POLL_OPTIONS,
        is_anonymous=False,
    )


def setup_scheduler(bot: Bot, chat_id: int, thread_id: int) -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler(timezone='Europe/Moscow')
    scheduler.add_job(
        send_training_polls,
        trigger=CronTrigger(day_of_week='wed', hour=20, minute=0),
        kwargs={'bot': bot, 'chat_id': chat_id, 'thread_id': thread_id},
    )
    return scheduler
