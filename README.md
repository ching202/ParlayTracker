# ParlayTracker — Starter MVP

Discord bot starter for `#parlay-me💰`. Supports screenshot attachment and **manual pick transcription**, ticket drafts, lock-in, hypothetical tailing, ticket lookup, and a most-tailed leaderboard.

## Setup

1. Install Python 3.11+ and `pip install -r requirements.txt` on a personal device or permitted cloud environment.
2. Copy `.env.example` to `.env` and set `DISCORD_TOKEN`, `GUILD_ID`, and `CHANNEL_ID`. **Never commit `.env`.**
3. Run `python bot.py`.
4. In Discord use `/parlay` (upload screenshot and type picks), `/lock`, `/tail`, `/ticket`, `/leaderboard`.

## Important limits

- **No OCR yet**: screenshots are attached, but selections must be entered and confirmed manually.
- **No real outcome grading or win-rate scoring yet**: `/leaderboard` shows tail counts, not betting performance.
- **No automatic Gambly integration yet**: users can mention GamblyBot manually. Never assume bots can command other bots.
- **No actual bets are placed.** All stakes are hypothetical.
- Event time is manually entered in UTC and not validated against an official sports schedule. User confirmation is required; this is not reliable anti-gatekeeping enforcement until schedule validation is implemented.
- SQLite requires persistent storage; ephemeral cloud containers can erase data on restart. Use persistent volume or hosted database before production deployment.
- The starter has no reviewer roles, screenshot verification, fraud review, settlement, or group parlays. Do not treat it as a finished betting-record system.
- Set channel permissions in Discord so the bot can view/send/embed in the intended channel.

## Roadmap

OCR confirmation flow; reviewer audit trails; official post-game grading; points and win streaks; Gambly link matching; group parlays; monthly/lifetime rankings; scheduled weekly report; durable hosted database.
