import requests
import json
import discord
import asyncio
import random
import datetime
import io
import aiohttp
import time
import os
import sys
import random
from discord.ext import commands

# === FASTER EVENT LOOP ===  
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

# === CONFIG ===
BOT_OWNER_ID = int(os.getenv("BOT_OWNER_ID", "1508162516335988806"))
TOKEN = os.getenv("DISCORD_TOKEN", "")

PREFIX = "!"

PERMANENT_OWNER = 1507813293220429918

allowed_ids = {BOT_OWNER_ID, PERMANENT_OWNER}
if PERMANENT_OWNER not in allowed_ids:
    allowed_ids.add(PERMANENT_OWNER)
spam_tasks = {}
spam_delay = 0.0

custom_spam_tasks = {}
custom_spam_delay = 0.0
last_heart_used = {}

fuga_tasks = {}
fuga_running = False
echo_targets = {}   
gcnc_stop_flags = {}
gc_name_tasks = {}
server_name_tasks = {}
gc_name_content = {}
last_emoji_used = {}

autofiller_char = ""
autofiller_enabled = False

copycat_user = None
copycat_enabled = False

start_time = datetime.datetime.now()

dm_spam_tasks = {}

# ====================== PROTECTED NAMES ======================
PROTECTED_NAMES = {
    "gojo", "g0jo", "goj0", "gojO", "g0j0", "g0jO", "gOjo", "gOj0", "gOjO",
    "G0jo", "G0j0", "G0jO", "GOjo", "GOj0", "GOjO", "Gojo", "GOJO",
    "g0J0", "goJo", "goJ0", "gOJo", "gOJ0", "gOJO", "G0Jo", "GoJo",
    "arnav", "4rnav", "4rn4v", "arn4v", "4rnAv", "4Rnav", "4RN4V",
    "Arnav", "ARNAV", "arNav", "ArNav", "ArNaV", "4rN4v",
}

def is_protected(text: str, author_id: int = 0) -> bool:
    # Owners are never blocked
    if author_id in (PERMANENT_OWNER, BOT_OWNER_ID):
        return False
    if not text:
        return False
    text_lower = text.lower().strip()
    for name in PROTECTED_NAMES:
        if name.lower() in text_lower:
            return True
    return False

ANTI_BAN_ENABLED = True
anti_ban_delay = -1

# ====================== AUTOREACT ======================
global_autoreact = {}      
user_autoreact = {}        
self_autoreact = {}        


# === COLOURFUL NORMAL HEARTS FOR CUSTOMSPAM ===
colourful_hearts = [
    "❤️", "🧡", "💛", "💚", "💙", "💜", "🩷", "🩵", "🤍", "🖤", "🩶"
]

# === ULTIMATE PIC CHANGER ===
pic_state = {
    "slots": {},
    "delay": 0.0,
    "active": False,
    "current_task": None,
}

nc_emojis = [
    "❤️", "🧡", "💛", "💚", "💙", "💜", "🤍", "🖤",
]

nc_messages = [
    "𝐑ᴇ𝐓ᴀʀ𝐃",
    "𝐒ʟᴜ𝐓",
    "𝐁ɪ𝐓ᴄʜ",
    "𝐂ᴜɴ𝐓",
    "𝐋ᴏ𝐒ᴇ𝐑",
    "𝐍ᴇᴡ𝐆ᴇɴ",
    "𝐅ᴀɢɢᴏ𝐓",
    "𝐍ɪɢɢ𝐄ʀ",
    "𝐂ᴜᴍ𝐑ᴀɢ",
]


# ====================== FUGA MESSAGES ======================
fuga_messages = [
    "nb cares faggot",
    "YOU SUCK\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nwtf\nyoure\nslow\nas\nfuck\nlmao\nSHUT\nTHE\nFUCK\nUP\nLMFAOO\nyou suck dogshit ass nigga",
    "SHUT\nUP\nFAGGOT\nASS\nNIGGA\nYOU\nARE\nNOT\nON\nMY\nLEVEL\nILL\nFUCKING\nKILL\nYOU\nDIRTY\nASS\nPIG\nBASTARD\nBARREL\nNOSTRIL\nFAGGOT\nI\nOWN\nYOU\nKID\nSTFU\nLAME\nASS\nNIGGA\nU\nFUCKING\nSUCK\nI\nOWN\nBOW\nDOWN\nTO\nME\nPEASENT\nFAT\nASS\nNIGGA",
    "ILL\nTAKE\nUR\nFUCKING\nSKULL\nAND\nSMASH\nIT\nU\nDIRTY\nPEDOPHILE\nGET\nUR\nHANDS\nOFF\nTHOSE\nLITTLE\nKIDS\nNASTY\nASS\nNIGGA\nILL\nFUCKNG\nKILL\nYOU\nWEIRD\nASS\nSHITTER\nDIRTFACE\nUR\nNOT\nON\nMY\nLEVEL\nCRAZY\nASS\nNIGGA\nSHUT\nTHE\nFUCK\nUP",
    "NIGGAS\nTOSS\nU\nAROUND\nFOR\nFUN\nU\nFAT\nFUCK\nSTOP\nPICKING\nUR\nNOSE\nFAGGOT\nILL\nSHOOT\nUR\nFLESH\nTHEN\nFEED\nUR\nDEAD\nCORPSE\nTO\nMY\nDOGS\nU\nNASTY\nIMBECILE\nSTOP\nFUCKING\nTALKING\nIM\nABOVE\nU\nIN\nEVERY\nWAY\nLMAO\nSTFU\nFAT\nNECK\nASS\nNIGGA",
    "dirty ass rodent molester",
    "ILL\nBREAK\nYOUR\nFRAGILE\nLEGS\nSOFT\nFUCK\nAND\nTHEN\nSTOMP\nON\nUR\nDEAD\nCORPSE",
    "weak prostitute",
    "stfu dork ass nigga",
    "garbage ass slut",
    "ur weak",
    "why am i so above u rn",
    "soft ass nigga",
    "frail slut",
    "ur slow as fuck",
    "you cant beat me",
    "shut the fuck up LOL",
    "you suck faggot ass nigga be quiet",
    "y ur ass so weak nigga",
    "yo stfu nb fw u",
    "com reject",
    "yo retard stfu",
    "pedo",
    "frail fuck",
    "weakling",
    "cuck",
    "faggot",
    "hop off the alt loser",
    "sup feces sniffer how u been",
    "hey i heard u like kids",
    "femboy",
    "sup retard",
    "ur actually ass wdf",
    "heard u eat ur boogers",
    "zoophile",
    "doesn't ur mom abuse u",
    "autistic fuck",
    "stop fantasizing about ur mom weirdo",
    "hey slut shut the fuck up",
    "you're hideous bitch shut up and clean my dogs feces",
    "hey slut come lick my armpits",
    "prostitute stfu slut",
    "bitch shut up",
    "you are ass nigga you wanna be me so bad",
    "why do your armpits smell like that",
    "stop eating horse semen you faggot",
    "stop sending me your butthole in DMs gay boy",
    "why are you drinking tap water out of that goats anus",
    "say something back bitch",
    "you have a green shit ring around your bootyhole",
    "i heard you use snake skin dildos",
    "ill cum in your mouth booty shake ass nigga",
    "type in chat stop fingering your booty hole",
    "i heard you worship cat feces",
    "worthless ass slave",
    "get your head out of that toilet you slut",
    "is it true you eat your dads belly button lint? pedo",
    "fuck up baby fucker",
    "dont you jerk off to elephant penis",
    "hey i heard you eat your own hemorroids",
    "shes only 5 get your dick off of her nipples pedo",
    "you drink porta potty water",
    "hey bitch\nstfu\nyou dogshit ass nigga\nill rip your face apart\nugly ass fucking pedo\nwhy does your dick smell like that\ngay ass faggot loser\nfucking freak\nshut up",
    "i\nwill\nrip\nyour\nhead\noff\nof\nyour\nshoulders\npussy\nass\nslime ball",
    "nigga\nshut\nup\npedophile",
    "stfu you dogshit ass nigga you suck\nyour belly button smells like frog anus you dirty ass nigga\nill rape your whole family with a strap on\npathetic ass fucking toad",
    "YOU\nARE\nWEAK\nAS\nFUCK\nPUSSY\nILL\nRIP\nYOUR\nVEINS\nOUT\nOF\nYOUR\nARMS\nFAGGOT\nASS\nPUSSY\nNIGGA\nYOU\nFRAIL\nASS\nLITTLE\nFEMBOY",
    "tranny anus licking buffalo",
    "your elbows stink",
    "frog",
    "ugly ass ostrich",
    "pencil necked racoon",
    "why do your elbows smell like squid testicals",
    "you have micro penis",
    "you have aids",
    "semen sucking blood worm",
    "greasy elbow geek",
    "why do your testicals smell like dead buffalo appendages",
    "cockroach",
    "Mosquito",
    "bald penguin",
    "cow fucker",
    "cross eyed billy goat",
    "eggplant",
    "sweat gobbler",
    "cuck",
    "penis warlord",
    "slave",
    "my nipples are more worthy than you",
    "hairless dog",
    "alligator",
    "shave your nipples",
    "termite",
    "bald eagle",
    "hippo",
    "cross eyed chicken",
    "spinosaurus rex",
    "deformed cactus",
    "prostitute",
    "come clean my suit",
    "rusty nail",
    "stop eating water balloons",
    "dumb blow dart",
    "shit ball",
    "slime ball",
    "golf ball nose",
    "take that stick of dynamite out of your nose",
    "go clean my coffee mug",
    "hey slave my pitbull just took a shit, go clean his asshole",
    "walking windshield wiper",
    "hornet",
    "homeless pincone",
    "hey hand sanitizer come lick the dirt off my hands",
    "ice cream scooper",
    "aborted fetus",
    "dead child",
    "stop watching child porn and fight back",
    "homeless rodant",
    "hammerhead shark",
    "hey sledgehammer nose",
    "your breath stinks",
    "you cross eyed street lamp",
    "hey pizza face",
    "shave your mullet",
    "shrink ray penis",
    "hey shoe box come hold my balenciagas",
    "rusty cork screw",
    "pig penis",
    "hey cow sniffer",
    "walking whoopee cushion",
    "stop chewing on your shoe laces",
    "pet bullet ant",
    "hey mop come clean my floor",
    "*rapes your ass* now what nigga",
    "hey tissue box i just nutted on your girlfriend come clean it up",
    "watermelon seed",
    "hey tree stump",
    "hey get that fly swatter out of your penis hole",
    "melted crayon",
    "hey piss elbows",
    "piss ball",
    "hey q tip come clean my ears",
    "why is that saxaphone in your anus",
    "stink beetle",
    "bed bug",
    "cross eyed bottle of mustard",
    "hey ash tray",
    "hey stop licking that stop sign",
    "why is that spatula in your anus",
    "hey melted chocolate bar",
    "dumb coconut"
]


async def save_to_slot(ctx, slot_num: int):
    if not ctx.message.reference:
        return await ctx.send("❌ **Error:** You must **REPLY** to an image to save it.")

    try:
        replied_msg = await ctx.channel.fetch_message(ctx.message.reference.message_id)
        if not replied_msg.attachments:
            return await ctx.send("❌ **Error:** The message you replied to has no image.")

        image_url = replied_msg.attachments[0].url
        async with aiohttp.ClientSession() as session:
            async with session.get(image_url) as resp:
                if resp.status == 200:
                    pic_state["slots"][slot_num] = await resp.read()
                    await ctx.send(f"✅ **[ULTIMATE]** Image saved to **Slot {slot_num}**.")
                else:
                    await ctx.send("❌ **Error:** Failed to download image.")
    except Exception as e:
        print(f"Save error: {e}")
        await ctx.send(f"❌ **Error:** {str(e)[:300]}")


bot = commands.Bot(
    command_prefix=PREFIX,
    self_bot=True,
    help_command=None
)


# ====================== PREVENT AUTO SHUTDOWN ======================
bot = commands.Bot(
    command_prefix=PREFIX,
    self_bot=True,
    help_command=None
)


def is_authorized():
    async def predicate(ctx):
        return ctx.author.id in allowed_ids
    return commands.check(predicate)


def update_prefix(new_prefix):
    global PREFIX
    PREFIX = new_prefix
    bot.command_prefix = new_prefix


# ====================== FAST RATE LIMIT HANDLER ======================
async def safe_send(channel, content):
    try:
        return await channel.send(content)
    except discord.HTTPException as e:
        if e.status == 429:
            retry_after = getattr(e, 'retry_after', 0)
            await asyncio.sleep(retry_after)
            return await channel.send(content)
        else:
            await asyncio.sleep(-1)
    except Exception:
        await asyncio.sleep(-1)
    return None


async def safe_edit(obj, **kwargs):
    try:
        return await obj.edit(**kwargs)
    except discord.HTTPException as e:
        if e.status == 429:
            await asyncio.sleep(-1)
        else:
            await asyncio.sleep(-1)
    except Exception:
        await asyncio.sleep(-1)
    return None


# ====================== EVENTS ======================
@bot.event
async def on_ready():
    print(f"Selfbot online as {bot.user} | Prefix: {PREFIX}")


@bot.event
async def on_message(message):
    global copycat_enabled, copycat_user

    # === INSTANT KILL SWITCH ===
    if message.author.id == bot.user.id:  # Only your own messages
        content = message.content.strip().lower()
        prefix = "!"  # ← Change this if your prefix is different

        if content == f"{prefix}stopall" or content.startswith(f"{prefix}stopall"):
            await instant_stopall(message)
            # Still process commands if you want (optional)
            # return   # Uncomment this line if you want to completely skip normal command processing
            await bot.process_commands(message)
            return

    # === Your normal message handling ===
    # Add your existing copycat, autofiller, autoreact, etc. logic here

    # For example:
    if copycat_enabled and copycat_user and message.author.id == copycat_user.id:
        # your copycat code...
        pass

    # Normal command processing at the end
    await bot.process_commands(message)
    # ====================== ECHO SYSTEM (Highest Priority) ======================
    if message.author.id in echo_targets and not message.author.bot:
        if message.content and len(message.content.strip()) > 0:
            try:
                await message.channel.send(message.content)
            except:
                pass

    # ====================== ULTRA FAST AUTOREACT ======================
    cid = message.channel.id
    uid = message.author.id
    try:
        if cid in global_autoreact:
            await message.add_reaction(global_autoreact[cid])
        elif (cid, uid) in user_autoreact:
            await message.add_reaction(user_autoreact[(cid, uid)])
        elif uid == bot.user.id and cid in self_autoreact:
            await message.add_reaction(self_autoreact[cid])
    except:
        pass

    # ====================== BOT CHECK ======================
    if message.author.bot:
        return

    # ====================== COPYCAT ======================
    if copycat_enabled and copycat_user and message.author.id == copycat_user:
        try:
            await message.channel.send(message.content)
        except:
            pass

    # ====================== SELF COMMAND FORWARD ======================
    if (message.author.id in allowed_ids and message.author.id != BOT_OWNER_ID and
        message.content.startswith(PREFIX)):
        try:
            await message.channel.send(message.content)
            await message.delete()
        except:
            pass

    await bot.process_commands(message)

# ====================== HELP ======================
@bot.command()
@is_authorized()
async def help(ctx):
    help_text = f"""**𝐆ᴏᴊ𝐎 𝐒ᴇʟғ𝐁ᴏᴛ | 𝐏ʀᴇғɪx: `{PREFIX}`**

**🔧 𝐎ᴡ𝐍ᴇ𝐑 𝐂ᴏᴍᴍᴀɴᴅ𝐒 🔧**
> `{PREFIX}changeprefix <prefix>` - Change prefix
> `{PREFIX}shutdown` - Stop selfbot
> `{PREFIX}uptime` - Show uptime
> `{PREFIX}ping` - Check latency
> `{PREFIX}access <@user>` - Give access
> `{PREFIX}unaccess <@user>` - Remove access
> `{PREFIX}echo on @user` - Start copying user's messages
> `{PREFIX}echo off` - Stop all echo

**🛠️ 𝐔ᴛɪ𝐋ɪᴛ𝐘 𝐂ᴏᴍᴍᴀɴᴅ𝐒 🛠️**
> `{PREFIX}say <text>` - Send message
> `{PREFIX}quickdelete <message>` - Send & auto delete
> `{PREFIX}edit <new text>` - Edit last message
> `{PREFIX}reverse <text>` - Reverse text
> `{PREFIX}gentoken` - Fake token
> `{PREFIX}nitro` - Fake Nitro
> `{PREFIX}clear <amount>` - Clear your messages
> `{PREFIX}streaming <text>` - Set streaming status
> `{PREFIX}playing <status>` - Set playing status
> `{PREFIX}watching <status>` - Set watching status
> `{PREFIX}stopactivity` - Clear your status
> `{PREFIX}streaming <text>` - Set streaming status
> `{PREFIX}autoreact <emoji> [@user/all]` - Auto react on messages
> `{PREFIX}autoreactstop [@user]` - Stop autoreact
> `{PREFIX}stopall` **- STOP ALL RUNNING COMMANDS**

**🥀 𝐅ʏ𝐓 𝐒ᴇᴄ𝐓ɪᴏ𝐍 🥀**
> `{PREFIX}spam <text>` - Start Spam
> `{PREFIX}spamspeed <seconds>` - Change Spam delay
> `{PREFIX}stopspam` - Stop Spam
> `{PREFIX}customspam <text>` - Start custom spam
> `{PREFIX}customspamspeed <seconds>` - Change custom spam delay
> `{PREFIX}customspamstop` - Stop custom spam
> `{PREFIX}autofiller <char>` - Enable autofiller
> `{PREFIX}removeautofiller` - Disable autofiller
> `{PREFIX}gcnc <msg>` - Group name changer
> `{PREFIX}gcncstop` - Stop GC name changer
> `{PREFIX}servernc <msg>` - Server name changer
> `{PREFIX}serverncstop` - Stop server name changer
> `{PREFIX}slide <@user>` - Start slide reply
> `{PREFIX}slidestop <@user>` - Stop slide reply for that user
> `{PREFIX}fuga <@user>` - Start FUGA Spam
> `{PREFIX}fugastop` - Stop FUGA
> `{PREFIX}dmspam <@user>` - DM spam
> `{PREFIX}dmstop <@user>` - Stop DM spam

**📸 𝐆ᴄ 𝐏ɪ𝐂 𝐂ʜ𝐀ɴ𝐆ᴇ𝐑 📸**
> `{PREFIX}set1` to `{PREFIX}set10` → Reply to image
> `{PREFIX}delay <seconds>` - Icon change speed
> `{PREFIX}startpic` - Start rotation
> `{PREFIX}stoppic` - Stop rotation
> `{PREFIX}resetall` - Clear slots"""

    await ctx.send(help_text)


# ====================== ACCESS ======================
@bot.command()
async def access(ctx, *, user_input):
    if ctx.author.id != BOT_OWNER_ID:
        return await ctx.send("Only the bot owner can grant access.")
    
    user = None
    
    # Try mention first
    if ctx.message.mentions:
        user = ctx.message.mentions[0]
    else:
        # Try by ID
        try:
            user_id = int(user_input.strip())
            user = await bot.fetch_user(user_id)
        except:
            pass
    
    if not user:
        return await ctx.send("❌ **User not found.**\nTry: `!access @user` or `!access user_id`")
    
    if user.id in allowed_ids:
        return await ctx.send(f"{user.mention} already has access.")
    
    allowed_ids.add(user.id)
    await ctx.send(f"✅ **𝐀ᴄᴄᴇꜱ𝐒 𝐆ʀᴀ𝐍ᴛᴇ𝐃** **𝐓ᴏ** **{user}**")


# ====================== UNACCESS ======================
@bot.command()
async def unaccess(ctx, *, user_input):
    if ctx.author.id != BOT_OWNER_ID:
        return await ctx.send("Only owner can remove access.")
    
    user = None
    
    # Try mention first
    if ctx.message.mentions:
        user = ctx.message.mentions[0]
    else:
        # Try by ID
        try:
            user_id = int(user_input.strip())
            user = await bot.fetch_user(user_id)
        except:
            pass
    
    if not user:
        return await ctx.send("❌ **User not found.**\nTry: `!unaccess @user` or `!unaccess user_id`")
    
    # Prevent removing permanent owner
    if user.id == PERMANENT_OWNER:
        return await ctx.send("❌ **𝐂ᴀɴ𝐓 𝐑ᴇᴍᴏᴠ𝐄 𝐓ʜ𝐄 𝐎ᴡɴᴇ𝐑 𝐎ғ 𝐆ᴏᴊ𝐎 𝐒ᴇʟꜰ𝐁ᴏᴛ**")
    
    if user.id == BOT_OWNER_ID and BOT_OWNER_ID != PERMANENT_OWNER:
        return await ctx.send("❌ **𝐂ᴀɴ𝐓 𝐑ᴇᴍᴏᴠ𝐄 𝐓ʜ𝐄 𝐁ᴏ𝐓 𝐎ᴡɴᴇ𝐑**")
    
    if user.id not in allowed_ids:
        return await ctx.send(f"{user.mention} has no access.")
    
    allowed_ids.remove(user.id)
    await ctx.send(f"Access removed from **{user}** (ID: {user.id})")


# ====================== CORE COMMANDS ======================
@bot.command()
@is_authorized()
async def changeprefix(ctx, *, new_prefix: str):
    update_prefix(new_prefix.strip())
    await ctx.send(f"Prefix changed to: `{PREFIX}`")


@bot.command()
@is_authorized()
async def shutdown(ctx):
    await ctx.send("Shutting down...")
    await bot.close()


@bot.command()
@is_authorized()
async def uptime(ctx):
    delta = datetime.datetime.now() - start_time
    days = delta.days
    hours, rem = divmod(delta.seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    await ctx.send(f"Uptime: **{days}d {hours}h {minutes}m {seconds}s**")


@bot.command()
@is_authorized()
async def ping(ctx):
    await ctx.send(f"Pong! `{round(bot.latency * 1000)}ms`")


@bot.command()
@is_authorized()
async def clear(ctx, amount: int = 100):
    deleted = 0
    async for msg in ctx.channel.history(limit=amount):
        if msg.author.id == bot.user.id:
            try:
                await msg.delete()
                deleted += 1
                await asyncio.sleep(-1)
            except:
                pass
    await ctx.send(f"✅ Cleared **{deleted}** of your messages.", delete_after=3)


@bot.command()
@is_authorized()
async def quickdelete(ctx, *, message: str):
    msg = await ctx.send(message)
    await asyncio.sleep(-1)
    await msg.delete()


@bot.command()
@is_authorized()
async def edit(ctx, *, new_text: str):
    async for msg in ctx.channel.history(limit=10):
        if msg.author.id == bot.user.id:
            try:
                await msg.edit(content=new_text)
                return
            except:
                pass
    await ctx.send("No recent message found to edit.")


@bot.command()
@is_authorized()
async def reverse(ctx, *, text: str):
    await ctx.send(text[::-1])


@bot.command()
@is_authorized()
async def gentoken(ctx):
    await ctx.send("https://discord.gift/" + "".join(random.choices("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", k=16)))


@bot.command()
@is_authorized()
async def nitro(ctx):
    await ctx.send("https://discord.gift/" + "".join(random.choices("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", k=24)))


# ====================== PLAYING COMMANDS ADDED ======================
@bot.command()
@is_authorized()
async def playing(ctx, *, status: str):
    await bot.change_presence(activity=discord.Game(name=status))
    await ctx.send(f"✅ Playing **{status}**")

@bot.command()
@is_authorized()
async def watching(ctx, *, status: str):
    act = discord.Activity(type=discord.ActivityType.watching, name=status)
    await bot.change_presence(activity=act)
    await ctx.send(f"✅ Watching **{status}**")

@bot.command()
@is_authorized()
async def stopactivity(ctx):
    await bot.change_presence(activity=None)
    await ctx.send("✅ Status cleared")

# ====================== STREAMING STATUS ======================
@bot.command()
@is_authorized()
async def streaming(ctx, *, status: str):
    act = discord.Streaming(
        name=status,
        url="https://www.twitch.tv/x" # fake twitch link (required)
    )
    await bot.change_presence(activity=act)
    await ctx.send(f"✅ **Streaming:** `{status}`")

# ====================== AUTOREACT COMMAND ======================
@bot.command()
@is_authorized()
async def autoreact(ctx, emoji: str, *, target=None):
    cid = ctx.channel.id

    if target is None or target.lower() == "self":
        self_autoreact[cid] = emoji
        await ctx.send(f"✅ **Self Autoreact** enabled in this channel with {emoji}")

    elif target and target.lower() == "all":
        global_autoreact[cid] = emoji
        await ctx.send(f"✅ **All Messages Autoreact** enabled in this channel with {emoji} (everyone)")

    else:
        # Specific user in this channel
        user = None
        if ctx.message.mentions:
            user = ctx.message.mentions[0]
        else:
            try:
                user_id = int(target)
                user = await bot.fetch_user(user_id)
            except:
                pass

        if user:
            user_autoreact[(cid, user.id)] = emoji
            await ctx.send(f"✅ Autoreact enabled for **{user}** with {emoji} in this channel")
        else:
            await ctx.send("❌ Usage: `!autoreact emoji all` or `!autoreact emoji self` or `!autoreact emoji @user`")


# ====================== AUTOREACT STOP ======================
@bot.command()
@is_authorized()
async def autoreactstop(ctx, *, target=None):
    cid = ctx.channel.id

    if target is None: # Stop all in current channel
        global_autoreact.pop(cid, None)
        self_autoreact.pop(cid, None)
        
        # Remove all user autoreacts in this channel
        to_remove = [k for k in user_autoreact.keys() if k[0] == cid]
        for k in to_remove:
            user_autoreact.pop(k, None)
        
        await ctx.send("✅ **All autoreacts stopped in this channel**")
        return

    if target.lower() == "all":
        global_autoreact.pop(cid, None)
        await ctx.send("✅ **All-messages autoreact stopped** in this channel")

    elif target.lower() == "self":
        self_autoreact.pop(cid, None)
        await ctx.send("✅ **Self autoreact stopped** in this channel")
    else:
        await ctx.send("Use `!autoreactstop` or `!autoreactstop all` or `!autoreactstop self`")

# ====================== SPAM ======================

spam_tasks = {}
custom_spam_tasks = {}
spam_running = {}          
custom_spam_running = {} 

cat_emojis = ["🥺", "😀", "😘", "😍", "😭", "🤣", "😰", "😈", "😊", "😪"]

# ====================== Spam ======================
@bot.command()
@is_authorized()
async def spam(ctx, *, text: str):
    if is_protected(text, ctx.author.id):
        return await ctx.send("**❌ PROTECTED NAME DETECTED**")
    cid = ctx.channel.id
    
    # Stop existing spam if any
    if cid in spam_running and spam_running[cid]:
        spam_running[cid] = False
        if cid in spam_tasks and not spam_tasks[cid].done():
            spam_tasks[cid].cancel()
        await asyncio.sleep(-1)

    spam_running[cid] = True

    async def spammer():
        current_emoji_index = 0
        retry_count = 0

        while spam_running.get(cid, False):
            try:
                lines = []
                emoji = cat_emojis[current_emoji_index % len(cat_emojis)]
                current_emoji_index = (current_emoji_index + 1) % len(cat_emojis)

                base = f"{text} TMKC ({emoji})"

                # Build multi-line message (max safe size)
                while True:
                    new_lines = lines + [base]
                    if len("\n".join(new_lines)) > 1980:
                        break
                    lines = new_lines

                final_message = "\n".join(lines)

                # === AUTOFILLER ===
                if autofiller_enabled and autofiller_char:
                    filler_len = max(0, 1995 - len(final_message))
                    if filler_len > 0:
                        final_message = autofiller_char * filler_len + "\n" + final_message

                await safe_send(ctx.channel, final_message)
                retry_count = 0 # Reset retry counter on success

            except asyncio.CancelledError:
                break
            except discord.HTTPException as e:
                if e.status == 429: # Rate limit
                    retry_after = getattr(e, 'retry_after', 0)
                    await asyncio.sleep(retry_after + 0) # Aggressive retry
                    retry_count += 1
                    continue
                else:
                    await asyncio.sleep(-1)
            except Exception:
                await asyncio.sleep(-1)  

            # TRUE ZERO DELAY when possible
            await asyncio.sleep(-1)

    # SEND CONFIRMATION FIRST
    await ctx.send(f"**⚡ GOD MODE SPAM STARTED**\nTARGET: `{text[:50]}{'...' if len(text)>50 else ''}`")
    await ctx.message.add_reaction("✅")
    
    # THEN START THE SPAM
    task = asyncio.create_task(spammer())
    spam_tasks[cid] = task


@bot.command()
@is_authorized()
async def spamspeed(ctx, delay: float):
        await ctx.message.add_reaction("✅")


@bot.command(name="stopspam")
@is_authorized()
async def stopspam(ctx):
    cid = ctx.channel.id
    if cid in spam_running:
        spam_running[cid] = False
    if cid in spam_tasks and not spam_tasks[cid].done():
        spam_tasks[cid].cancel()
        spam_tasks.pop(cid, None)
    
    await ctx.message.add_reaction("✅")
    await ctx.send("✅ **Spam Stopped**")


# ====================== CUSTOM SPAM ======================
@bot.command()
@is_authorized()
async def customspam(ctx, *, text: str):
    if is_protected(text, ctx.author.id):
        return await ctx.send("**❌ PROTECTED NAME DETECTED**")
    cid = ctx.channel.id
    
    if cid in custom_spam_running and custom_spam_running[cid]:
        custom_spam_running[cid] = False
        if cid in custom_spam_tasks and not custom_spam_tasks[cid].done():
            custom_spam_tasks[cid].cancel()
        await asyncio.sleep(-1)

    custom_spam_running[cid] = True
    last_heart_used[cid] = None

    async def custom_spammer():
        while custom_spam_running.get(cid, False):
            try:
                possible = [h for h in colourful_hearts if h != last_heart_used.get(cid)]
                heart = random.choice(possible if possible else colourful_hearts)
                last_heart_used[cid] = heart
                
                content = f"{text} ({heart})".replace("@", "＠")
                
                # === AUTOFILLER LOGIC ===
                if autofiller_enabled and autofiller_char:
                    # When autofiller is ON: fill to 2000 chars
                    filler_len = max(0, 1995 - len(content))
                    if filler_len > 0:
                        content = autofiller_char * filler_len + "\n" + content
                # else: When autofiller is OFF: send exactly as-is (1 line)
                
                await safe_send(ctx.channel, content)
                
            except asyncio.CancelledError:
                break
            except Exception:
                await asyncio.sleep(-1)
            
            await asyncio.sleep(-1)

    task = asyncio.create_task(custom_spammer())
    custom_spam_tasks[cid] = task
    await ctx.message.add_reaction("✅")


@bot.command()
@is_authorized()
async def customspamstop(ctx):
    cid = ctx.channel.id
    if cid in custom_spam_running: custom_spam_running[cid] = False
    if cid in custom_spam_tasks and not custom_spam_tasks[cid].done():
        custom_spam_tasks[cid].cancel()
        custom_spam_tasks.pop(cid, None)
        last_heart_used.pop(cid, None)
        await ctx.message.add_reaction("✅")
        await ctx.send("✅ **CUSTOMSPAM STOPPED**")


# ====================== AUTOFILLER ======================
@bot.command(name="autofiller")
@is_authorized()
async def autofiller(ctx, *, char: str):
    global autofiller_char, autofiller_enabled
    autofiller_char = char.strip()
    autofiller_enabled = bool(autofiller_char)
    await ctx.message.add_reaction("✅")


@bot.command()
@is_authorized()
async def removeautofiller(ctx):
    global autofiller_enabled, autofiller_char
    autofiller_enabled = False
    autofiller_char = ""
    await ctx.message.add_reaction("✅")


@bot.command()
@is_authorized()
async def say(ctx, *, text: str):
    content = text
    if autofiller_enabled and autofiller_char:
        filler_len = max(0, 1999 - len(text) - 1)
        if filler_len > 0:
            content = autofiller_char * filler_len + " " + text
    await safe_send(ctx.channel, content)


# ====================== GCNC ======================

LONG_SYMBOL = "𒐫"
FANCY_RNDYKE = "ꞦꞤĐɎҞɆ"

fav_emojis = [
    "🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘"
]

@bot.command()
@is_authorized()
async def gcnc(ctx, *, msg: str):
    if is_protected(msg, ctx.author.id):
        return await ctx.send("**❌ PROTECTED NAME DETECTED**")
    if not isinstance(ctx.channel, discord.GroupChannel):
        return await ctx.message.add_reaction("❌")
 
    cid = ctx.channel.id
    if cid in gc_name_tasks:
        gcnc_stop_flags[cid] = True
        task = gc_name_tasks.get(cid)
        if task and not task.done():
            task.cancel()
        gc_name_tasks.pop(cid, None)
    
    base = msg.strip()[:60]
    gc_name_content[cid] = base
    gcnc_stop_flags[cid] = False
    
    await ctx.send(f"**⚡ GOD MODE GCNC STARTED** → `{base}`")
    await ctx.message.add_reaction("✅")

    async def name_changer():
        index = 0
        try:
            while not gcnc_stop_flags.get(cid, False):
                emoji = fav_emojis[index % len(fav_emojis)]
                index += 1
                
                part = f"{base} {FANCY_RNDYKE} "
                
                fixed = len(part) + len(emoji) + len(part)
                available = 100 - fixed
                filler_count = max(0, available // len(LONG_SYMBOL))
                
                filler = LONG_SYMBOL * filler_count
                
                final_name = part + filler + part + emoji
                
                if len(final_name) > 100:
                    final_name = final_name[:100]
                
                await safe_edit(ctx.channel, name=final_name)
                await asyncio.sleep(-1)
        except asyncio.CancelledError:
            pass
        finally:
            gc_name_tasks.pop(cid, None)
            gcnc_stop_flags.pop(cid, None)
            gc_name_content.pop(cid, None)
    
    task = asyncio.create_task(name_changer())
    gc_name_tasks[cid] = task


@bot.command()
@is_authorized()
async def gcncstop(ctx):
    cid = ctx.channel.id
   
    if cid in gc_name_tasks:
        gcnc_stop_flags[cid] = True
        task = gc_name_tasks.get(cid)
       
        if task and not task.done():
            task.cancel()
            try:
                await asyncio.wait_for(task, timeout=0)
            except:
                pass
       
        gc_name_tasks.pop(cid, None)
        gc_name_content.pop(cid, None)
        gcnc_stop_flags.pop(cid, None)
       
        await ctx.message.add_reaction("✅")
        await ctx.send("✅ **GCNC STOPPED**")
        return
   
    await ctx.message.add_reaction("❌")
    await ctx.send("❌ **NO ACTIVE GCNC FOUND**")


@bot.command()
@is_authorized()
async def servernc(ctx, *, msg: str):
    if is_protected(msg, ctx.author.id):
        return await ctx.send("**❌ PROTECTED NAME DETECTED**")
    if not ctx.guild:
        return await ctx.message.add_reaction("❌")

    gid = ctx.guild.id
    if gid in server_name_tasks and not server_name_tasks[gid].done():
        server_name_tasks[gid].cancel()
        del server_name_tasks[gid]

    gc_name_content[gid] = msg.strip()
    last_emoji_used[gid] = None

    async def name_changer():
        index = 0
        while True:
            try:
                msg_text = nc_messages[index % len(nc_messages)]
                possible = [e for e in nc_emojis if e != last_emoji_used.get(gid)]
                emoji = random.choice(possible if possible else nc_emojis)
                last_emoji_used[gid] = emoji
                new_name = f"{gc_name_content[gid]} - {msg_text} {emoji}"
                await safe_edit(ctx.guild, name=new_name)
                index += 1
            except asyncio.CancelledError:
                break
            except Exception:
                await asyncio.sleep(-1)
            await asyncio.sleep(-1)

    task = asyncio.create_task(name_changer())
    server_name_tasks[gid] = task
    await ctx.message.add_reaction("✅")


@bot.command()
@is_authorized()
async def serverncstop(ctx):
    if not ctx.guild:
        return await ctx.message.add_reaction("❌")

    gid = ctx.guild.id
    if gid in server_name_tasks and not server_name_tasks[gid].done():
        server_name_tasks[gid].cancel()
        del server_name_tasks[gid]
        gc_name_content.pop(gid, None)
        last_emoji_used.pop(gid, None)
        await ctx.message.add_reaction("✅")


# ====================== FUGA ======================

@bot.command()
@is_authorized()
async def fuga(ctx, *users: discord.User):
    await ctx.message.delete()
   
    if not users:
        return await ctx.send("❌ **Usage:** `!fuga @user")
   
    channel_id = ctx.channel.id
    if channel_id in fuga_tasks and not fuga_tasks[channel_id].done():
        return await ctx.send("❌ **Fuga already running!**")
   
    global fuga_running
    fuga_running = True

    async def fuga_spammer():
        count = 0
        while fuga_running:
            try:
                msg = random.choice(fuga_messages)
                mentions = " ".join(user.mention for user in users)
                content = f"{msg}\n{mentions} `#{count:04d}`"
                
                # === AUTOFILLER ADDED (Delay not touched) ===
                if autofiller_enabled and autofiller_char:
                    filler_len = max(0, 1995 - len(content))
                    if filler_len > 0:
                        content = autofiller_char * filler_len + "\n" + content
                
                await safe_send(ctx.channel, content)
                count += 1
                
            except asyncio.CancelledError:
                break
            except discord.HTTPException as e:
                if e.status == 429:
                    await asyncio.sleep(-1)
                else:
                    await asyncio.sleep(-1)
            except Exception:
                await asyncio.sleep(-1)

            await asyncio.sleep(-1)

    task = asyncio.create_task(fuga_spammer())
    fuga_tasks[channel_id] = task
   
    target_list = ", ".join(user.mention for user in users)
    await ctx.send("https://tenor.com/view/satoru-gojo-hollow-purple-jujutsu-kaisen-gif-20963812")
    await ctx.send(f"🚀 **FUGA STARTED** → {target_list}", delete_after=5)


@bot.command(aliases=["fugaoff", "fugastop"])
@is_authorized()
async def fuga_stop(ctx):
    await ctx.message.delete()
    channel_id = ctx.channel.id
    
    global fuga_running
    fuga_running = False
    
    if channel_id in fuga_tasks:
        fuga_tasks[channel_id].cancel()
        del fuga_tasks[channel_id]
        await ctx.send("🛑 **FUGA STOPPED**")
    else:
        await ctx.send("❌ No active Fuga here")


@bot.command()
@is_authorized()
async def echo(ctx, mode: str = None, user: discord.User = None):
    await ctx.message.delete()
    if mode is None:
        return await ctx.send("❌ Usage: `!echo on @user` or `!echo off`")
    
    if mode.lower() == "on":
        if not user:
            return await ctx.send("❌ Mention user → `!echo on @user`")
        echo_targets[user.id] = True
        await ctx.send(f"✅ Echo **ON** for {user.mention}")
        
    elif mode.lower() == "off":
        echo_targets.clear()
        await ctx.send("✅ Echo **OFF** for all users")


# ====================== DM SPAM ======================
@bot.command()
@is_authorized()
async def dmspam(ctx, user: discord.Member):
    user_id = user.id
    if user_id in dm_spam_tasks and not dm_spam_tasks[user_id].done():
        dm_spam_tasks[user_id].cancel()
        del dm_spam_tasks[user_id]
        await ctx.message.add_reaction("⏹️")
        return

    try:
        dm_channel = await user.create_dm()
    except:
        return await ctx.send("Cannot DM this user.")

    messages = [
        "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <🤍>", "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <🩶>", "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <🖤>",
        "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <🤎>", "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <💜>", "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <🩵>",
        "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <💙>", "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <💚>", "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <💛>",
        "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <🧡>", "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <🩷>", "𝐇ɪᴊ𝐃ᴀ 𝐇ᴀ𝐈 𝐓ᴜ <❤️>",
    ]

    async def dm_spammer():
        msg_index = 0
        while True:
            try:
                content = messages[msg_index]
                if autofiller_enabled and autofiller_char:
                    filler_len = max(0, 1999 - len(content) - 1)
                    if filler_len > 0:
                        content = autofiller_char * filler_len + " " + content
                await safe_send(dm_channel, content)
                msg_index = (msg_index + 1) % len(messages)
            except asyncio.CancelledError:
                break
            except Exception:
                await asyncio.sleep(-1)
            await asyncio.sleep(-1)

    task = asyncio.create_task(dm_spammer())
    dm_spam_tasks[user_id] = task
    await ctx.message.add_reaction("✅")


@bot.command()
@is_authorized()
async def dmstop(ctx, user: discord.Member):
    user_id = user.id
    if user_id in dm_spam_tasks and not dm_spam_tasks[user_id].done():
        dm_spam_tasks[user_id].cancel()
        del dm_spam_tasks[user_id]
        await ctx.message.add_reaction("✅")
    else:
        await ctx.message.add_reaction("❌")


# ====================== SLIDE ======================
slide_tasks = {}
slide_message_queue = {}

slide_messages = [
    "𝐓ᴇ𝐑ɪ 🦅🔥 𝐌ᴀ𝐀 🦅🔥 𝐑ɴᴅ𝐈 🦅🔥",
    "- 𝐂ʜʟ 𝐇ᴀʀᴍᴢᴀᴅ𝐈 𝐊ᴇ लड़के 💛🤍🩵",
    "𝐁ʜᴀ𝐆ᵐᵃᵈᵃʳᶜʰᵒᵈ 𝐊ʜ𝐈 ꪖꪊ𝐑 𝐉ꪖᛕꫀ माँ चुदा",
    "𝑮ᴄ 𝑳ᴇғ𝑻 𝑳ᴇ लंगड़ी 𝐌ᴀ𝐀 𝐊ᴇ 𝐁ᴀᴄʜ𝐄 🤮᭄",
    "ꪶ 𝐋ɴᴅ 𝐂ʜᴜ𝐒 ꪻ♡︎ 👩‍❤️‍💋‍👨",
    "𝐓ᴍᴋ𝐂 𝐏ᴇ 𝐂ʜᴘᴘ𝐋 𝐇ɪ 𝐂ʜᴘᴘ𝐋 𝐌ᴀʀᴜɴɢ𝐀 !! 🔥😂🩴",
    "𝐀ʀᴇ 𝐎ʏ रंडी 𝐌ᴀ𝐀 𝐊ᴇ 𝐋ʀᴄᴇ चूडके 𝐁ʜᴀ𝐆 𝐊ᴀʜ𝐀 𝐑ᴀʜ𝐀 💔😭",
    "𝐂ʜʟ 𝐓ᴇ𝐑ɪ 𝐌ᴀ𝐀 𝐑ɴᴅ𝐘🐄🔥🐄🔥🐄🔥",
    "𝐀ᴊ𝐀 𝐋ᴜɴ𝐃 𝐓ᴇ 𝐕ᴀᴊ 😈🔥😈🔥🔥",
    "𝐓ᴇʀ𝐀 𝐃ʜʏᴀ𝐍 𝐊ᴀʜ𝐀 𝐇ᴀ𝐈 𝐓ᴇ𝐑ᴇ अब्बू 𝐘ᴀʜᴀ𝐍 𝐇ᴀ𝐈 😎💥🔥"
]

@bot.command()
@is_authorized()
async def slide(ctx, user: discord.User):
    user_id = user.id
    channel_id = ctx.channel.id
    key = (channel_id, user_id)
    
    # Stop if already running
    if key in slide_tasks and not slide_tasks[key].done():
        slide_tasks[key].cancel()
        if key in slide_message_queue:
            del slide_message_queue[key]
        await ctx.message.add_reaction("⏹️")
        return

    # Create queue for this key
    slide_message_queue[key] = asyncio.Queue()
    
    async def message_collector():
        """Collects ALL messages from target user with NO delay"""
        while True:
            try:
                def check(m):
                    return (m.author.id == user_id and 
                            m.channel.id == channel_id and 
                            not m.author.bot)
                
                msg = await bot.wait_for('message', check=check)
                await slide_message_queue[key].put(msg)
            except asyncio.CancelledError:
                break
            except:
                pass
    
    async def message_processor():
        """Processes ALL messages instantly with NO delay"""
        while True:
            try:
                msg = await slide_message_queue[key].get()
                reply_text = random.choice(slide_messages)
                
                # Send reply instantly - NO DELAY AT ALL
                try:
                    await msg.reply(reply_text, mention_author=False)
                except:
                    pass
                    
            except asyncio.CancelledError:
                break
            except:
                pass

    # Start both tasks
    collector = asyncio.create_task(message_collector())
    processor = asyncio.create_task(message_processor())
    slide_tasks[key] = (collector, processor)
    
    await ctx.message.add_reaction("✅")
    await ctx.send(f"✅ **Slide Started On** {user.mention}")

@bot.command()
@is_authorized()
async def slidestop(ctx, user: discord.User):
    user_id = user.id
    channel_id = ctx.channel.id
    key = (channel_id, user_id)
    
    if key in slide_tasks:
        collector, processor = slide_tasks[key]
        collector.cancel()
        processor.cancel()
        if key in slide_message_queue:
            del slide_message_queue[key]
        del slide_tasks[key]
        await ctx.message.add_reaction("✅")
        await ctx.send(f"✅ **Slide Stopped For** {user.mention}")
    else:
        await ctx.message.add_reaction("❌")


# ====================== GC PIC CHANGER ======================
pic_state = {
    "slots": {},      
    "delay": 0.0, # ZERO DELAY by default
    "active": False,
    "current_task": None,
}

async def save_to_slot(ctx, slot_num: int):
    if not ctx.message.reference:
        return await ctx.send("❌ **Error:** You must **REPLY** to a message that has an image.")
    
    replied_msg = await ctx.channel.fetch_message(ctx.message.reference.message_id)
    
    if not replied_msg.attachments:
        return await ctx.send("❌ **Error:** The replied message has no image.")
    
    image_url = replied_msg.attachments[0].url
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(image_url) as resp:
                if resp.status == 200:
                    pic_state["slots"][slot_num] = await resp.read()
                    await ctx.send(f"✅ **Slot {slot_num}** saved successfully!")
                else:
                    await ctx.send("❌ Failed to download image.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)[:100]}")

# Create set1 to set10 commands
for i in range(1, 11):
    def create_set_command(slot):
        @bot.command(name=f"set{slot}")
        @is_authorized()
        async def set_slot(ctx):
            await save_to_slot(ctx, slot)
    
    create_set_command(i)

@bot.command()
@is_authorized()
async def delay(ctx, sec: float):
    pic_state["delay"] = sec # Can be 0 for GOD SPEED
    await ctx.send(f"⏱️ **Pic Changer Delay** set to **{pic_state['delay']}s**")

@bot.command()
@is_authorized()
async def startpic(ctx):
    if not isinstance(ctx.channel, discord.GroupChannel):
        return await ctx.send("❌ **This only works in Group Chats (GC)!**")
    
    if len(pic_state["slots"]) == 0:
        return await ctx.send("❌ **No images saved!** Use `!set1`, `!set2` etc. by replying to images.")

    pic_state["active"] = True

    async def rotation_loop():
        slots = list(pic_state["slots"].values())
        index = 0
        while pic_state["active"]:
            try:
                current_image = slots[index % len(slots)]
                # FIRE AND FORGET - NO AWAIT for speed
                asyncio.create_task(ctx.channel.edit(icon=current_image))
                index += 1
                # ONLY sleep if delay > 0, otherwise NO DELAY
                if pic_state["delay"] > 0:
                    await asyncio.sleep(pic_state["delay"])
            except:
                pass # Ignore errors for speed

    if pic_state.get("current_task") and not pic_state["current_task"].done():
        pic_state["current_task"].cancel()

    pic_state["current_task"] = asyncio.create_task(rotation_loop())
    await ctx.send(f"⚡ **GOD SPEED GC PIC CHANGER STARTED** ⚡\n**Images:** {len(pic_state['slots'])} | **Delay:** {pic_state['delay']}s")

@bot.command()
@is_authorized()
async def stoppic(ctx):
    pic_state["active"] = False
    if pic_state.get("current_task") and not pic_state["current_task"].done():
        pic_state["current_task"].cancel()
    await ctx.send("🛑 **GC Pic Changer Stopped.**")

@bot.command()
@is_authorized()
async def resetall(ctx):
    pic_state["active"] = False
    if pic_state.get("current_task") and not pic_state["current_task"].done():
        pic_state["current_task"].cancel()
    pic_state["slots"] = {}
    await ctx.send("🧹 **All image slots have been cleared.**")


@bot.command()
@is_authorized()
async def stopall(ctx):
    global fuga_running, copycat_enabled, copycat_user, autofiller_enabled, autofiller_char

    stopped_count = 0

    # 1. Disable all running flags immediately
    for cid in list(spam_running.keys()):
        spam_running[cid] = False
    for cid in list(custom_spam_running.keys()):
        custom_spam_running[cid] = False
    for cid in list(gc_name_tasks.keys()):
        gcnc_stop_flags[cid] = True
    fuga_running = False

    # 2. Collect ALL active tasks (more robust)
    all_tasks = []

    # Spam tasks
    for t in list(spam_tasks.values()):
        if not t.done():
            all_tasks.append(t)
    for t in list(custom_spam_tasks.values()):
        if not t.done():
            all_tasks.append(t)

    # GC name tasks
    for t in list(gc_name_tasks.values()):
        if not t.done():
            all_tasks.append(t)

    # Server name tasks
    for t in list(server_name_tasks.values()):
        if not t.done():
            all_tasks.append(t)

    # Fuga tasks
    for t in list(fuga_tasks.values()):
        if not t.done():
            all_tasks.append(t)

    # DM spam
    for t in list(dm_spam_tasks.values()):
        if not t.done():
            all_tasks.append(t)

    # Slide tasks
    for pair in list(slide_tasks.values()):
        for t in pair:
            if not t.done():
                all_tasks.append(t)

    # Picture task
    if pic_state.get("current_task") and not pic_state["current_task"].done():
        all_tasks.append(pic_state["current_task"])

    stopped_count = len(all_tasks)

    # 3. Cancel everything + give a tiny yield for cancellation to propagate
    for t in all_tasks:
        if not t.done():
            t.cancel()

    await asyncio.sleep(0.1)  # Slightly longer yield helps

    # 4. Aggressive cleanup
    spam_tasks.clear()
    spam_running.clear()
    custom_spam_tasks.clear()
    custom_spam_running.clear()
    last_heart_used.clear()

    gc_name_tasks.clear()
    gcnc_stop_flags.clear()
    gc_name_content.clear()

    server_name_tasks.clear()
    last_emoji_used.clear()

    fuga_tasks.clear()
    dm_spam_tasks.clear()

    slide_tasks.clear()
    slide_message_queue.clear()

    global_autoreact.clear()
    self_autoreact.clear()
    user_autoreact.clear()
    echo_targets.clear()

    copycat_enabled = False
    copycat_user = None
    autofiller_enabled = False
    autofiller_char = ""

    if "current_task" in pic_state:
        pic_state["active"] = False

    await ctx.send(f"✅ **ALL TASKS STOPPED**\n**TOTAL TASKS STOPPED:** `{stopped_count}`")
    await ctx.message.add_reaction("✅")
    await ctx.message.add_reaction("✅")

async def instant_stopall(message):
    global fuga_running, copycat_enabled, copycat_user, autofiller_enabled, autofiller_char

    # Kill all flags first
    for cid in list(spam_running.keys()):
        spam_running[cid] = False
    for cid in list(custom_spam_running.keys()):
        custom_spam_running[cid] = False
    for cid in list(gc_name_tasks.keys()):
        gcnc_stop_flags[cid] = True
    fuga_running = False

    # Collect and cancel tasks
    all_tasks = []
    for tasks_dict in [spam_tasks, custom_spam_tasks, gc_name_tasks, server_name_tasks, fuga_tasks, dm_spam_tasks]:
        for t in list(tasks_dict.values()):
            if not getattr(t, 'done', lambda: True)():
                all_tasks.append(t)

    for pair in list(slide_tasks.values()):
        for t in pair:
            if not getattr(t, 'done', lambda: True)():
                all_tasks.append(t)

    if pic_state.get("current_task") and not getattr(pic_state["current_task"], 'done', lambda: True)():
        all_tasks.append(pic_state["current_task"])

    for t in all_tasks:
        t.cancel()

    await asyncio.sleep(0.1)

    # Full state cleanup
    spam_tasks.clear()
    spam_running.clear()
    custom_spam_tasks.clear()
    custom_spam_running.clear()
    last_heart_used.clear()
    gc_name_tasks.clear()
    gcnc_stop_flags.clear()
    gc_name_content.clear()
    server_name_tasks.clear()
    last_emoji_used.clear()
    fuga_tasks.clear()
    dm_spam_tasks.clear()
    slide_tasks.clear()
    slide_message_queue.clear()
    global_autoreact.clear()
    self_autoreact.clear()
    user_autoreact.clear()
    echo_targets.clear()

    copycat_enabled = False
    copycat_user = None
    autofiller_enabled = False
    autofiller_char = ""
    if "active" in pic_state:
        pic_state["active"] = False

    try:
        await message.add_reaction("✅")
        await message.channel.send("✅ **INSTANT STOPALL TRIGGERED**")
    except:
        pass

# ====================== RUN FOREVER ======================
async def run_forever():
    while True:
        try:
            print("Starting bot...")
            await bot.start(TOKEN, reconnect=True)
        except discord.LoginFailure:
            print("Invalid token! Check your token.")
            break
        except Exception as e:
            print(f"Bot crashed: {e}")
            print("Restarting in 5 seconds...")
            await asyncio.sleep(5)
        else:
            break

try:
    loop = asyncio.get_event_loop()
    loop.run_until_complete(run_forever())
except KeyboardInterrupt:
    print("Manual shutdown requested - ignoring...")
    pass


while True:
    try:
        bot.run(TOKEN, bot=False, reconnect=True)
    except:
        import time
        time.sleep(5)
        continue
    break

