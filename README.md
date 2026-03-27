# Discord Bot

Простой Discord-бот на `discord.py` с слэш-командами и автоприветствием.

## Функции
- Приветствие новых участников с embed-сообщением
- `/ping` — задержка бота
- `/info` — информация о боте
- `/help` — список команд

## Установка

```bash
pip install -r requirements.txt
```

Скопируй `.env.example` → `.env` и заполни:
```
DISCORD_TOKEN=токен_бота
GUILD_ID=id_сервера (для мгновенной синхронизации команд)
```

## Запуск

```bash
python bot.py
```

## Как получить токен
1. Зайди на https://discord.com/developers/applications
2. Создай приложение → Bot → Reset Token
3. Включи Privileged Intents: Server Members Intent, Message Content Intent
4. Пригласи бота на сервер с правами Administrator
