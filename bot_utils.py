from telegram import Bot
import asyncio

BOT_TOKEN = "8341748213:AAE7d54BB96byY8WrS8ZHkj65JW7YtUV5DY"
bot = Bot(token=BOT_TOKEN)
CHAT_ID = 7175685018

async def main():
    updates = await bot.get_updates()
    for update in updates:
        print("Chat ID:", update.message.chat.id)

asyncio.run(main())
