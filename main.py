import os
import re
import sys
import random
import asyncio
import logging

from pyromod import listen
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup

from vars import API_ID, API_HASH, BOT_TOKEN


# ===================== OWNER SETTINGS =====================

OWNER_ID = 8440950205
SUDO_USERS = [8440950205]

MAIN_CHANNEL_LINK = "https://t.me/+d_LtlklsNDkzOWU1"
BRAND_NAME = "Ńíń𝗷á_Ő𝗳𝗳íćíáĺ 🩶🖤🗯"


def is_authorized(user_id: int) -> bool:
    return user_id == OWNER_ID or user_id in SUDO_USERS


# ===================== BOT =====================

bot = Client(
    "bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

logging.basicConfig(level=logging.INFO)


# ===================== BUTTONS =====================

START_BUTTONS = InlineKeyboardMarkup(
    [
        [InlineKeyboardButton("🧑‍💻 𝗢𝗪𝗡𝗘𝗥 🧑‍💻", url=MAIN_CHANNEL_LINK)],
        [InlineKeyboardButton("🪄 𝗨𝗣𝗗𝗔𝗧𝗘 𝗖𝗛𝗔𝗡𝗡𝗘𝗟 🪄", url=MAIN_CHANNEL_LINK)],
        [InlineKeyboardButton("🛠️ 𝗛𝗘𝗟𝗣 🛠️", url=MAIN_CHANNEL_LINK)]
    ]
)

INFO_BUTTONS = InlineKeyboardMarkup([
    [InlineKeyboardButton("Owner", url=MAIN_CHANNEL_LINK)]
])


# ===================== START =====================

@bot.on_message(filters.command(["start"]))
async def start_command(_, message: Message):
    text = (
        f"🌟 Hello Boss 😎 {message.from_user.mention} 🌟\n\n"
        f"➽ **I am nom drm uploader bot 📥**\n\n"
        f"➽ **/help ⚔️ For Help Use Command**\n\n"
        f"➽ **/e2t - Edit txt file📝**\n\n"
        f"➽ **/t2t - Txt to Txt file📝**\n\n"
        f"➽ **/cookies - Upload cookies file🍪**\n\n"
        f"➽ **/y2t - Create txt of yt playlist**\n\n"
        f"➽ **/stop - Stop working process Command**\n\n\n"
        f"**🤖 𝐌𝐚𝐝𝐞 𝐁𝐲 ➤** `{BRAND_NAME}`"
    )

    await message.reply_text(
        text,
        reply_markup=START_BUTTONS,
        disable_web_page_preview=True
    )


# ===================== SUDO COMMAND =====================

@bot.on_message(filters.command("sudo"))
async def sudo_command(_, message: Message):

    if message.from_user.id != OWNER_ID:
        await message.reply_text("**🚫 You are not authorized to use this command.**")
        return

    try:
        args = message.text.split()

        if len(args) < 3:
            await message.reply_text("**Usage:** `/sudo add <user_id>` or `/sudo remove <user_id>`")
            return

        action = args[1].lower()
        target_user_id = int(args[2])

        if action == "add":
            if target_user_id not in SUDO_USERS:
                SUDO_USERS.append(target_user_id)
                await message.reply_text(f"**✅ User {target_user_id} added to sudo list.**")
            else:
                await message.reply_text(f"**⚠️ User {target_user_id} is already in sudo list.**")

        elif action == "remove":
            if target_user_id == OWNER_ID:
                await message.reply_text("**🚫 Owner cannot be removed.**")
            elif target_user_id in SUDO_USERS:
                SUDO_USERS.remove(target_user_id)
                await message.reply_text(f"**✅ User {target_user_id} removed from sudo list.**")
            else:
                await message.reply_text(f"**⚠️ User {target_user_id} not found in sudo list.**")

        else:
            await message.reply_text("**Usage:** `/sudo add <user_id>` or `/sudo remove <user_id>`")

    except Exception as e:
        await message.reply_text(f"**Error:** `{str(e)}`")


# ===================== INFO =====================

@bot.on_message(filters.private & filters.command("info"))
async def info_command(_, message: Message):

    user = message.from_user

    text = f"""--**✨ Information**--

**🙋🏻‍♂️ First Name :** {user.first_name}
**🧖‍♂️ Your Second Name :** {user.last_name if user.last_name else 'None'}
**🧑🏻‍🎓 Your Username :** @{user.username if user.username else 'None'}
**🆔 Your Telegram ID :** `{user.id}`
**🔗 Your Profile Link :** {user.mention}"""

    await message.reply_text(
        text,
        disable_web_page_preview=True,
        reply_markup=INFO_BUTTONS
    )


# ===================== ID =====================

@bot.on_message(filters.private & filters.command("id"))
async def id_command(_, message: Message):
    await message.reply_text(
        text=f"**Your Telegram ID :** `{message.from_user.id}`",
        disable_web_page_preview=True,
        reply_markup=INFO_BUTTONS
    )


# ===================== T2T =====================

@bot.on_message(filters.command('t2t'))
async def text_to_txt(_, message: Message):

    await message.reply_text(
        "🎉 **Welcome to the Text to .txt Converter!**\n\n"
        "Please send the **text** you want to convert into a `.txt` file."
    )

    try:
        input_message: Message = await bot.listen(message.chat.id)

        if not input_message.text:
            await message.reply_text("🚨 **Error**: Please send valid text data.")
            return

        text_data = input_message.text.strip()

        await message.reply_text(
            "🔤 **Now send file name (without extension)**\n\n"
            "Example: `output`"
        )

        file_name_input: Message = await bot.listen(message.chat.id)

        custom_file_name = "output"
        if file_name_input.text and file_name_input.text.strip():
            custom_file_name = file_name_input.text.strip()

        downloads_dir = "downloads"
        os.makedirs(downloads_dir, exist_ok=True)

        txt_file = os.path.join(downloads_dir, f"{custom_file_name}.txt")

        with open(txt_file, "w", encoding="utf-8") as f:
            f.write(text_data)

        await message.reply_document(
            document=txt_file,
            caption=f"🎉 **Here is your text file**: `{custom_file_name}.txt`"
        )

        if os.path.exists(txt_file):
            os.remove(txt_file)

    except Exception as e:
        await message.reply_text(f"🚨 **Error:** `{str(e)}`")


# ===================== E2T (TXT EDITOR) =====================

@bot.on_message(filters.command('e2t'))
async def edit_txt(_, message: Message):

    await message.reply_text(
        "🎉 **Welcome to the .txt File Editor!**\n\n"
        "Please upload your `.txt` file."
    )

    try:
        input_message: Message = await bot.listen(message.chat.id)

        if not input_message.document or not input_message.document.file_name.endswith(".txt"):
            await message.reply_text("🚨 **Error**: Please upload a valid `.txt` file.")
            return

        downloads_dir = "downloads"
        os.makedirs(downloads_dir, exist_ok=True)

        uploaded_path = await input_message.download(file_name=os.path.join(downloads_dir, input_message.document.file_name))

        await message.reply_text(
            "🔄 **Send output file name** (or type `d` for default)"
        )

        name_msg: Message = await bot.listen(message.chat.id)
        out_name = input_message.document.file_name

        if name_msg.text and name_msg.text.strip().lower() != "d":
            out_name = name_msg.text.strip() + ".txt"

        # Read file
        with open(uploaded_path, "r", encoding="utf-8") as f:
            content = f.readlines()

        subjects = {}
        current_subject = None

        for line in content:
            line = line.strip()

            if line and ":" in line and not line.startswith("-"):
                title, url = line.split(":", 1)
                title, url = title.strip(), url.strip()

                if title in subjects:
                    subjects[title]["links"].append(url)
                else:
                    subjects[title] = {"links": [url], "topics": []}

                current_subject = title

            elif line.startswith("-") and current_subject:
                subjects[current_subject]["topics"].append(line.strip("- ").strip())

        sorted_subjects = sorted(subjects.items(), key=lambda x: x[0].lower())
        for title, data in sorted_subjects:
            data["topics"].sort(key=lambda x: x.lower())

        final_path = os.path.join(downloads_dir, out_name)

        with open(final_path, "w", encoding="utf-8") as f:
            for title, data in sorted_subjects:
                for link in data["links"]:
                    f.write(f"{title}:{link}\n")
                for topic in data["topics"]:
                    f.write(f"- {topic}\n")

        await message.reply_document(
            document=final_path,
            caption=f"📥 **Edited By ➤ {BRAND_NAME}**"
        )

        # cleanup
        for p in [uploaded_path, final_path]:
            if os.path.exists(p):
                os.remove(p)

    except Exception as e:
        await message.reply_text(f"🚨 **Error:** `{str(e)}`")


# ===================== COOKIES =====================

COOKIES_FILE_PATH = "youtube_cookies.txt"

@bot.on_message(filters.command("cookies") & filters.private)
async def cookies_handler(_, message: Message):

    if not is_authorized(message.from_user.id):
        await message.reply_text("🚫 You are not authorized to use this command.")
        return

    await message.reply_text("🍪 **Please upload cookies file (.txt)**")

    try:
        input_message: Message = await bot.listen(message.chat.id)

        if not input_message.document or not input_message.document.file_name.endswith(".txt"):
            await message.reply_text("🚨 Invalid file type. Please upload a .txt file.")
            return

        downloaded_path = await input_message.download()

        with open(downloaded_path, "r", encoding="utf-8") as f:
            cookies_content = f.read()

        with open(COOKIES_FILE_PATH, "w", encoding="utf-8") as f:
            f.write(cookies_content)

        await message.reply_text("✅ Cookies Updated Successfully.")

        if os.path.exists(downloaded_path):
            os.remove(downloaded_path)

    except Exception as e:
        await message.reply_text(f"⚠️ Error: `{str(e)}`")


# ===================== STOP & RESTART =====================

@bot.on_message(filters.command("stop"))
async def stop_handler(_, message: Message):
    await message.reply_text("**𝗦𝘁𝗼𝗽𝗽𝗲𝗱**🚦")
    os.execl(sys.executable, sys.executable, *sys.argv)


@bot.on_message(filters.command("restart"))
async def restart_handler(_, message: Message):

    if not is_authorized(message.from_user.id):
        await message.reply_text("**🚫 You are not authorized to use this command.**")
        return

    await message.reply_text("🔮Restarted🔮")
    os.execl(sys.executable, sys.executable, *sys.argv)


# ===================== RUN =====================

print("Bot Started Successfully...")
bot.run()
