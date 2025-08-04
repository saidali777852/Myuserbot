import asyncio
from pyrogram import Client

# O'z ma'lumotlaringizni shu yerga yozing
api_id = 608760
api_hash = '870051cbce46cbe562cd85c6ae295323'

# Bot username
bot_username = "mine_evo_gold_bot"
# Tugma matnini to'liq yozing, emojilarbilan birga
button_text = "⛏ Копать"

# Sessiya nomini o'zgartirmaslik tavsiya etiladi
app = Client("my_account", api_id=api_id, api_hash=api_hash)

async def main():
    async with app:
        while True:
            await app.send_message(bot_username, button_text)
            print(f"✅ '{button_text}' yuborildi.")
            await asyncio.sleep(2.5)

asyncio.run(main())

