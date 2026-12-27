# Telegram Daily Reminder Bot

A lightweight Telegram bot that sends automated reminders for recurring monthly payments and household tasks.

The bot runs on a daily schedule using **GitHub Actions**, checks the current day of the month, and sends configured reminders to a Telegram chat when a matching date is found.

## Features

- Automated daily execution via GitHub Actions
- Configurable monthly reminders
- Multiple reminders per day
- Telegram notifications
- Manual workflow execution for testing
- Secure configuration using GitHub Actions Secrets
- No dedicated server or persistent hosting required

## Tech Stack

- Python 3.12
- Requests
- Telegram Bot API
- GitHub Actions

## How It Works

1. GitHub Actions triggers the workflow every day at 08:00 UTC.
2. The Python script checks the current day of the month.
3. It loads the configured reminders.
4. If any reminders match the current date, the bot sends them to the configured Telegram chat.
5. If no reminders match, the script exits without sending a message.

## Configuration

The bot uses GitHub Actions Secrets to store sensitive configuration.

Configure the following repository secrets:

| Secret | Description |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Telegram bot API token |
| `TELEGRAM_CHAT_ID` | Telegram chat ID where reminders are delivered |
| `REMINDERS_JSON` | JSON array containing reminder dates and message texts |

Example `REMINDERS_JSON`:

```json
[
  [5, "Pay mobile bill"],
  [5, "Pay home internet bill"],
  [16, "Submit utility meter readings"],
  [20, "Pay monthly service bill"]
]
```

Each reminder consists of a day of the month and a message.

## Setup

1. Create a Telegram bot using [BotFather](https://t.me/BotFather).
2. Obtain the bot token and the target chat ID.
3. Fork or clone this repository.
4. Add the required secrets in the repository settings under **Settings → Secrets and variables → Actions**.
5. Enable GitHub Actions if necessary.

The workflow installs the required Python dependency and executes the reminder script automatically.

## Schedule

The workflow is configured to run daily at **08:00 UTC (11:00 Moscow time)**.

It can also be triggered manually from the GitHub Actions tab using the `workflow_dispatch` event.

## Security

- API credentials are stored in GitHub Actions Secrets.
- Personal reminder configuration is kept separate from the source code.
- The workflow uses read-only repository permissions.
- No credentials should be committed to the repository.

## License

MIT
