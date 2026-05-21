import telebot
import requests
import json
import yt_dlp
import os

BOT_TOKEN = "8963348856:AAENxAsN8RVAOasGpLGDMDIl8QeS0AFgLek"
GROQ_API_KEY = "GROQ_API_KEY"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda message: True)
def reply(message):

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "user",
                "content": message.text
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)

        result = response.json()

        text = result["choices"][0]["message"]["content"]

        bot.reply_to(message, text)

    except Exception as e:
        bot.reply_to(message, f"في مشكلة 😭\n{e}")

print("Groq Bot Running 🔥")

@bot.message_handler(func=lambda message: message.text.startswith("/play"))
def play_song(message):

    query = message.text.replace("/play", "").strip()

    if not query:
        bot.reply_to(message, "اكتب اسم الأغنية بعد /play 😭")
        return

    bot.reply_to(message, f"جاري تشغيل {query} 🎶🔥")

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'song.%(ext)s',
        'quiet': True,
        'noplaylist': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            info = ydl.extract_info(f"ytsearch:{query}", download=True)

            file_name = ydl.prepare_filename(info['entries'][0])

            bot.send_audio(message.chat.id, audio=open(file_name, 'rb'))

            os.remove(file_name)

    except Exception as e:
        bot.reply_to(message, f"في مشكلة 😭\n{e}")

bot.infinity_polling()
