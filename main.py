import os
import re
import asyncio
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from telegram import Bot


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")


import re
from datetime import datetime
import requests


def get_word_of_the_day():
    url = "https://objectwriting.com/"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    html = response.text

    # Extract the words array
    match = re.search(
        r'const words = \[(.*?)\];',
        html,
        re.DOTALL
    )

    if not match:
        raise ValueError("Could not find words array.")

    array_content = match.group(1)

    # Extract all quoted words
    words = re.findall(r'"(.*?)"', array_content)

    if not words:
        raise ValueError("No words found in array.")

    print(words)

    # Match the site's logic
    start_date = datetime(datetime.now().year, datetime.now().month, 1)
    now = datetime.now()

    day_diff = (now.date() - start_date.date()).days

    if 0 <= day_diff < len(words):
        return words[day_diff]

    return "✨"


def make_message(word):
    return (
        f"Word of the day: *{word}*\n\n"
    )


async def send_to_channel():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN is missing.")

    if not CHANNEL_ID:
        raise ValueError("CHANNEL_ID is missing.")

    word = get_word_of_the_day()
    message = make_message(word)

    bot = Bot(token=BOT_TOKEN)

    await bot.send_message(
        chat_id=CHANNEL_ID,
        text=message,
        parse_mode="Markdown"
    )


if __name__ == "__main__":
    asyncio.run(send_to_channel())