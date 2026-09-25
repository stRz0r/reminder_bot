"""
Telegram-бот для напоминаний об оплате регулярных платежей.

Как это работает:
- Скрипт запускается раз в день (через GitHub Actions по расписанию).
- Проверяет сегодняшнее число месяца.
- Если для этого числа есть напоминание(я) в списке REMINDERS — отправляет их в Telegram.

Как редактировать напоминания:
- Просто меняйте список REMINDERS ниже. Формат:
    (число_месяца, "текст сообщения")
- Можно добавить несколько напоминаний на одно число — придут отдельными сообщениями.
"""

import os
import datetime
import requests

# =========================================================
# СПИСОК НАПОМИНАНИЙ — редактируйте здесь
# =========================================================
REMINDERS = [
    (5, "💡 Оплатить мобильный МТС"),
    (5, "📱 Оплатить домашний интернет МГТС"),
    (16, "🚰 Внести показания за свет и воду"),
    (20, "🏠 Оплатить mtel")
    # Добавляй новые строки по образцу выше:
    # (25, "🏠 Оплатить аренду"),
]

# =========================================================
# Настройки Telegram (берутся из переменных окружения / GitHub Secrets)
# =========================================================
BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]


def send_telegram_message(text: str) -> None:
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    resp = requests.post(url, data={"chat_id": CHAT_ID, "text": text}, timeout=15)
    resp.raise_for_status()


def main() -> None:
    today = datetime.date.today().day

    matched = [text for day, text in REMINDERS if day == today]

    if not matched:
        print(f"Сегодня {today} число — напоминаний нет.")
        return

    for text in matched:
        send_telegram_message(text)
        print(f"Отправлено: {text}")


if __name__ == "__main__":
    main()
