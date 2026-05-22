from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from app.scheduler import send_training_polls


router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        'Привет! Я бот, который каждую среду в 20:00 присылает опросы '
        'на тренировки в пятницу и субботу.'
    )


@router.message(Command('send_now'))
async def send_now(message: Message, chat_id: int, thread_id: int):
    await send_training_polls(message.bot, chat_id, thread_id)


@router.message(Command('ids'))
async def show_ids(message: Message):
    await message.reply(
        f'chat_id: <code>{message.chat.id}</code>\n'
        f'thread_id: <code>{message.message_thread_id}</code>',
        parse_mode='HTML',
    )
