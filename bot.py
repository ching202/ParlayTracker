"""ParlayTracker starter Discord bot. Python 3.11+."""
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
GUILD_ID = os.getenv('GUILD_ID')
CHANNEL_ID = os.getenv('CHANNEL_ID')
DB_PATH = os.getenv('DATABASE_PATH', 'parlays.db')

if not TOKEN:
    raise RuntimeError('Set DISCORD_TOKEN in your private environment variables.')

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def init_db():
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    with db() as conn:
        conn.executescript('''
        CREATE TABLE IF NOT EXISTS tickets (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          author_id INTEGER NOT NULL,
          picks TEXT NOT NULL,
          sportsbook TEXT NOT NULL,
          planned_stake REAL NOT NULL CHECK(planned_stake > 0),
          image_url TEXT,
          created_at TEXT NOT NULL,
          locked_at TEXT,
          event_start TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'draft',
          message_id INTEGER
        );
        CREATE TABLE IF NOT EXISTS tails (
          ticket_id INTEGER NOT NULL REFERENCES tickets(id),
          user_id INTEGER NOT NULL,
          planned_stake REAL NOT NULL CHECK(planned_stake > 0),
          created_at TEXT NOT NULL,
          PRIMARY KEY(ticket_id, user_id)
        );
        ''')


def utcnow():
    return datetime.now(timezone.utc)


def parse_utc(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(timezone.utc)


def allowed_channel(interaction):
    return not CHANNEL_ID or interaction.channel_id == int(CHANNEL_ID)


@bot.event
async def on_ready():
    if not getattr(bot, '_synced', False):
        if GUILD_ID:
            guild = discord.Object(id=int(GUILD_ID))
            bot.tree.copy_global_to(guild=guild)
            await bot.tree.sync(guild=guild)
        else:
            await bot.tree.sync()
        bot._synced = True
    print(f'Connected as {bot.user}')


@bot.tree.command(name='parlay', description='Submit a parlay draft with a screenshot and confirmed picks.')
@app_commands.describe(screenshot='Your sportsbook screenshot', picks='Selections separated by semicolons', sportsbook='Sportsbook name', stake='Hypothetical stake, greater than zero', event_start_utc='Earliest event start, UTC: YYYY-MM-DD HH:MM')
async def parlay(interaction: discord.Interaction, screenshot: discord.Attachment, picks: str, sportsbook: str, stake: float, event_start_utc: str):
    if not allowed_channel(interaction):
        return await interaction.response.send_message('Use this command in #parlay-me💰.', ephemeral=True)
    if stake <= 0 or not picks.strip() or len(picks) > 1800:
        return await interaction.response.send_message('Enter valid picks and a positive hypothetical stake.', ephemeral=True)
    if not (screenshot.content_type or '').startswith('image/'):
        return await interaction.response.send_message('Attach an image screenshot.', ephemeral=True)
    try:
        start = datetime.strptime(event_start_utc, '%Y-%m-%d %H:%M').replace(tzinfo=timezone.utc)
    except ValueError:
        return await interaction.response.send_message('Use UTC format YYYY-MM-DD HH:MM.', ephemeral=True)
    if start <= utcnow():
        return await interaction.response.send_message('Event start must be in the future.', ephemeral=True)
    with db() as conn:
        cur = conn.execute('INSERT INTO tickets(author_id,picks,sportsbook,planned_stake,image_url,created_at,event_start) VALUES(?,?,?,?,?,?,?)',
            (interaction.user.id, picks.strip(), sportsbook.strip()[:100], stake, screenshot.url, utcnow().isoformat(), start.isoformat()))
        ticket_id = cur.lastrowid
    await interaction.response.send_message(f'📝 Draft **PT-{ticket_id}** created. Check your picks and then run `/lock ticket_id:{ticket_id}` before the event starts.\n**Picks:** {discord.utils.escape_mentions(picks)}\n**Hypothetical stake:** ${stake:,.2f}\n**Screenshot:** {screenshot.url}', ephemeral=True)


@bot.tree.command(name='lock', description='Lock your confirmed parlay and publish it to the channel.')
async def lock(interaction: discord.Interaction, ticket_id: int):
    if not allowed_channel(interaction):
        return await interaction.response.send_message('Use this in #parlay-me💰.', ephemeral=True)
    with db() as conn:
        row = conn.execute('SELECT * FROM tickets WHERE id=?', (ticket_id,)).fetchone()
        if not row or row['author_id'] != interaction.user.id:
            return await interaction.response.send_message('That is not your ticket.', ephemeral=True)
        if row['status'] != 'draft' or utcnow() >= parse_utc(row['event_start']):
            return await interaction.response.send_message('This ticket cannot be locked now.', ephemeral=True)
        conn.execute('UPDATE tickets SET status=?,locked_at=? WHERE id=?', ('locked', utcnow().isoformat(), ticket_id))
    embed = discord.Embed(title=f'🔒 Parlay PT-{ticket_id} — LOCKED', description=discord.utils.escape_mentions(row['picks']), color=discord.Color.green())
    embed.add_field(name='Original capper', value=interaction.user.mention)
    embed.add_field(name='Sportsbook', value=row['sportsbook'])
    embed.add_field(name='Hypothetical stake', value=f"${row['planned_stake']:,.2f}")
    embed.add_field(name='Earliest event (UTC)', value=row['event_start'][:16])
    embed.add_field(name='Gambly link', value='Pending — ask a member to mention @GamblyBot with the screenshot; automatic matching is not yet implemented.', inline=False)
    if row['image_url']:
        embed.set_image(url=row['image_url'])
    await interaction.response.send_message(embed=embed)
    message = await interaction.original_response()
    with db() as conn:
        conn.execute('UPDATE tickets SET message_id=? WHERE id=?', (message.id, ticket_id))


@bot.tree.command(name='tail', description='Record a hypothetical tail before the event starts.')
async def tail(interaction: discord.Interaction, ticket_id: int, stake: float):
    if not allowed_channel(interaction):
        return await interaction.response.send_message('Use this in #parlay-me💰.', ephemeral=True)
    if stake <= 0:
        return await interaction.response.send_message('Stake must be positive.', ephemeral=True)
    with db() as conn:
        row = conn.execute('SELECT * FROM tickets WHERE id=?', (ticket_id,)).fetchone()
        if not row or row['status'] != 'locked' or utcnow() >= parse_utc(row['event_start']):
            return await interaction.response.send_message('Ticket is unavailable for tailing.', ephemeral=True)
        if row['author_id'] == interaction.user.id:
            return await interaction.response.send_message('You cannot tail your own ticket.', ephemeral=True)
        if conn.execute('SELECT 1 FROM tails WHERE ticket_id=? AND user_id=?', (ticket_id, interaction.user.id)).fetchone():
            return await interaction.response.send_message('You already tailed this ticket.', ephemeral=True)
        conn.execute('INSERT INTO tails VALUES(?,?,?,?)', (ticket_id, interaction.user.id, stake, utcnow().isoformat()))
    await interaction.response.send_message(f'✅ {interaction.user.mention} tailed **PT-{ticket_id}** with a **${stake:,.2f} hypothetical stake**. This does not place a real bet.')


@bot.tree.command(name='ticket', description='See a ticket and its tailing totals.')
async def ticket(interaction: discord.Interaction, ticket_id: int):
    with db() as conn:
        row = conn.execute('SELECT * FROM tickets WHERE id=?', (ticket_id,)).fetchone()
        tails = conn.execute('SELECT COUNT(*) n, COALESCE(SUM(planned_stake),0) total FROM tails WHERE ticket_id=?', (ticket_id,)).fetchone()
    if not row:
        return await interaction.response.send_message('Ticket not found.', ephemeral=True)
    await interaction.response.send_message(f"**PT-{ticket_id}** • {row['status'].upper()}\nCapper: <@{row['author_id']}>\nPicks: {discord.utils.escape_mentions(row['picks'])}\nTailers: **{tails['n']}**\nTotal hypothetical stakes: **${row['planned_stake'] + tails['total']:,.2f}**")


@bot.tree.command(name='leaderboard', description='See the most-tailed original cappers (starter metric).')
async def leaderboard(interaction: discord.Interaction):
    with db() as conn:
        rows = conn.execute('''SELECT t.author_id, COUNT(x.user_id) AS tails
          FROM tickets t LEFT JOIN tails x ON x.ticket_id=t.id
          WHERE t.status='locked' GROUP BY t.author_id ORDER BY tails DESC LIMIT 10''').fetchall()
    lines = [f"{i}. <@{r['author_id']}> — {r['tails']} tails" for i,r in enumerate(rows,1)]
    await interaction.response.send_message('**📊 Most-Tailed Cappers (starter leaderboard)**\n' + ('\n'.join(lines) if lines else 'No locked tickets yet.'))


init_db()
bot.run(TOKEN)
