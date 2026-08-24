import logging
import asyncio
from aiogram import Bot, Dispatcher, types, F

TELEGRAM_BOT_TOKEN = "8955149808:AAELjwn3SG429XCEJtn_lcwTvS1Ms-Dk970"
MAXFIY_KOD = "maktab60"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

@dp.message(F.text == "/start")
async def send_welcome(message: types.Message):
    await message.reply(f"🛡️ Qalqon bot tayyor! Guruhda .apk fayl yuborilganda tagiga '{MAXFIY_KOD}' deb yozilmasa, fayl darhol o'chiriladi!")

@dp.message(F.document)
async def handle_docs(message: types.Message):
    file_name = message.document.file_name.lower()
    if file_name.endswith('.apk') or ".apk" in file_name:
        chat_id = message.chat.id
        user_tag = f"@{message.from_user.username}" if message.from_user.username else message.from_user.first_name
        fayl_matni = message.caption if message.caption else ""
        if MAXFIY_KOD in fayl_matni:
            logging.info(f"{user_tag} to'g'ri kod bilan fayl tashladi.")
            return
        try:
            await bot.delete_message(chat_id=chat_id, message_id=message.message_id)
            await message.answer(
                f"🚨 **DIQQAT! TAQIQLANGAN YOKI VIRUSLI FAYL BLOKLANDI!**\n\n"
                f"👤 Kim tashladi: {user_tag}\n"
                f"📂 Fayl nomi: `{message.document.file_name}`\n"
                f"❌ **Xavfsizlik qoidasi:** Akkauntlar buzib kirilishidan va viruslardan himoyalanish uchun, guruhga .apk fayl tashlaganda tagiga maxfiy kodni yozish shart! Kod yozilmagani uchun fayl o'chirildi."
            )
        except Exception:
            pass

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
