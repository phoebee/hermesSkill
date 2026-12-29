---
name: telegram-bot-setup
description: Create and configure Telegram bots for Hermes Agent integration using BotFather and gateway setup.
tags: [telegram, bot, messaging, gateway, setup]
triggers:
  - "create telegram bot"
  - "setup telegram bot"
  - "configure telegram bot"
  - "hermes telegram integration"
  - "botfather"
---

# Telegram Bot Setup for Hermes Agent

## Creating the Bot (BotFather)

1. Open Telegram and search for `@BotFather`
2. Send `/newbot`
3. Follow prompts to set bot name and username (must end with `bot`)
4. Copy the API token from the response (format: `7123456789:AAFxyzABC...`)

## Configuring in Hermes Agent

### Option 1: CLI Command
```bash
hermes config set gateways.telegram.token "YOUR_BOT_TOKEN"
hermes gateway restart
```

### Option 2: Multi-Gateway YAML (config.yaml)
```yaml
gateways:
  telegram:
    enabled: true
    token: "YOUR_BOT_TOKEN"
```

## Verification

Check status after configuration:
```bash
hermes gateway status
hermes config show | grep -A3 telegram
```

Expected output shows Telegram as configured with active PID.

## Troubleshooting

### Token Not Working
- Verify token hasn't been revoked (`/revoke` in BotFather)
- Check for typos — tokens are case-sensitive and long

### Gateway Won't Start
- Ensure `hermes gateway stop` completes before restart
- Check logs: `journalctl -u hermes-gateway` or process output

### No Messages Received
- Confirm bot is added to target chat/group
- For groups, ensure bot has appropriate permissions
- Test with direct message first

## BotFather Commands Reference

| Command | Purpose |
|---------|---------|
| `/newbot` | Create new bot |
| `/revoke` | Revoke/regenerate token |
| `/mybots` | List your bots |
| `/setdescription` | Set bot description |
| `/setuserpic` | Upload bot profile picture |
