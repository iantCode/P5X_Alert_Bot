from bot.bot import p5xbot
from const.dicts import CHANNELS
from forums.feed.feed import BaseFeed
from utils.translate import deepl_translate_text

import discord

async def post_feed(feed: BaseFeed):
    
    channel = p5xbot.get_channel(CHANNELS[feed.server]["channel_id"])
    if channel is None:
        return

    content = f"<@&{CHANNELS[feed.server]['ping_role_id']}>\n"
    content += feed.comment
    if feed.description:
        embed = discord.Embed(color=0xff0000, title=feed.title, url=feed.url, description=feed.description)
    else:
        kr_title = deepl_translate_text(feed.title, target_lang="ko")
        en_title = deepl_translate_text(feed.title, target_lang="EN-US")
        description = f"KO: {kr_title}\n\nEN: {en_title}"
        embed = discord.Embed(color=0xff0000, title=feed.comment, url=feed.url, description=description)
    if feed.image_url:
        embed.set_image(url=feed.image_url)
    await channel.send(content=content, embed=embed)