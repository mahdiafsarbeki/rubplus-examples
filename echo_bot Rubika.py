"""
ربات اکو - RubPlus
هر پیامی بفرستی، همونو برمیگردونه
"""

from rubplus import RubPlus

TOKEN = "توکن_ربات_اینجا"

bot = RubPlus(TOKEN)

@bot.on("message")
async def echo(message):
    # فقط به پیوی پاسخ بده
    if message.get("chat_id", "").startswith("b0"):
        text = message.get("text", "")
        if text:
            await message["reply"](f"📢 شما گفتید: {text}")
        else:
            await message["reply"]("سلام! یه متن برام بفرست.")

if __name__ == "__main__":
    print("🤖 ربات اکو روشن شد...")
    bot.run()
# نسخه 1.0 - اولین انتشار
