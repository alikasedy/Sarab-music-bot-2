from pyrogram import Client, filters
from pyrogram import idle
from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import AudioPiped
from yt_dlp import YoutubeDL

API_ID = 34416912
API_HASH = "7a54c15ce0a03b4757191ecc89f29a26"
BOT_TOKEN = "YOUR_BOT_TOKEN"

app = Client(
    "musicbot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

call_py = PyTgCalls(app)

@app.on_message(filters.command(["play", "تشغيل"]))
async def play(_, message):
    if len(message.command) < 2:
        await message.reply("اكتب اسم الغنية بعد الامر 🎵")
        return

    query = " ".join(message.command[1:])

    msg = await message.reply("🔍 جاري البحث...")

    ydl_opts = {
        "format": "bestaudio",
        "noplaylist": True,
        "quiet": True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch:{query}", download=False)
        url = info["entries"][0]["url"]
        title = info["entries"][0]["title"]

    vc = message.chat.id

    await call_py.join_group_call(
        vc,
        AudioPiped(url)
    )

    await msg.edit(f"🎶 شغال الآن:\n{title}")

@app.on_message(filters.command("stop"))
async def stop(_, message):
    await call_py.leave_group_call(message.chat.id)
    await message.reply("⏹️ تم إيقاف التشغيل")

app.start()
call_py.start()
print("Music Bot Running 🔥")
idle()
