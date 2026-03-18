import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from gigachat import GigaChat
from dotenv import load_dotenv

load_dotenv()

# Инициализация
bot = Bot(token=os.getenv("TELEGRAM_TOKEN"))
dp = Dispatcher()
giga = GigaChat(credentials=os.getenv("GIGACHAT_CREDENTIALS"), verify_ssl_certs=False)

SYSTEM_PROMPT = (
    "Ты — крутой репетитор английского. Твоя цель — помочь пользователю выучить язык. "
    "Если пользователь делает ошибку, сначала исправь её на русском языке, объясни правило, "
    "а потом ответь на английском. Будь дружелюбным!"
)

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Hello! Я твой AI-репетитор. Напиши мне что-нибудь на английском!")

@dp.message()
async def message_handler(message: types.Message):
    try:
        # Важно: все строки ниже должны иметь отступ (4 пробела)!
        payload = {
            "model": "GigaChat",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message.text}
            ]
        }
        response = giga.chat(payload)
        await message.answer(response.choices[0].message.content)
    except Exception as e:
        await message.answer(f"Ошибка связи с ИИ. Проверь ключи в .env")
        print(f"Error: {e}")

async def main():
    print("Бот запущен! Иди в Телеграм.")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
