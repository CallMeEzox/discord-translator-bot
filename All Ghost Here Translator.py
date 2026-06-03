import discord
from discord.ext import commands
from deep_translator import GoogleTranslator

import os
TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

LANGUAGES_INFO = {
    "us": "English / English",
    "en": "English / English",
    "fr": "French / Français",
    "it": "Italian / Italiano",
    "pl": "Polish / Polski",
    "es": "Spanish / Español",
    "de": "German / Deutsch",
    "pt": "Portuguese / Português",
    "ru": "Russian / Русский",
    "ja": "Japanese / 日本語",
    "ko": "Korean / 한국어",
    "zh": "Chinese / 中文"
}

LANGUAGES = {
    "us": "en",
    "en": "en",
    "fr": "fr",
    "it": "it",
    "pl": "pl",
    "es": "es",
    "de": "de",
    "pt": "pt",
    "ru": "ru",
    "ja": "ja",
    "ko": "ko",
    "zh": "zh-CN"
}


@bot.command(name="translate")
async def translate(ctx, language: str):
    language = language.lower()

    if language not in LANGUAGES:
        await ctx.send(
            f"Unknown language code. (Tips: use '!language' to see available languages)."
        )
        return

    if ctx.message.reference is None:
        await ctx.send("No message found. Reply to a message and use `!translate <language>`.")
        return

    try:
        replied_message = await ctx.channel.fetch_message(
            ctx.message.reference.message_id
        )

        if not replied_message.content:
            await ctx.send("The replied message contains no text.")
            return

        translated = GoogleTranslator(
            source="auto",
            target=LANGUAGES[language]
        ).translate(replied_message.content)

        embed = discord.Embed(title="Translation")

        embed.add_field(
            name="Translated",
            value=translated[:1024],
            inline=False
        )

        await ctx.send(embed=embed)

    except Exception as e:
        await ctx.send(f"Translation error: {e}")

@bot.command(name="language")
async def language(ctx):
    text = "\n".join([f"{code} : {name}" for code, name in LANGUAGES_INFO.items()])
    await ctx.send(f"**Available languages:**\n```\n{text}\n```")

@bot.command(name="help")
async def help_cmd(ctx):
    msg = """
**Translator Bot Commands**

!translate <language>
Reply to a message and translate it into the selected language.

Example:
!translate us

---

!language
Shows all available language codes with names.

---

!help
Shows this help message.
"""
    await ctx.send(msg)

bot.run(TOKEN)