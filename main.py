import os
import requests
import time
import socket
from datetime import datetime

# Настройки
TOKEN = "8371645413:AAEt1pHl9sdD9_gFOyutMXwmf8kaurjNtBY"
FOLDER = r"C:\Users\sylvi\Downloads"  # Папка для теста

# 1. Получаем имя ПК и время запуска
pc_name = socket.gethostname()
start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# 2. Удаляем webhook, если активен
r = requests.get(f"https://api.telegram.org/bot{TOKEN}/deleteWebhook")
if r.status_code == 200:
    print("Webhook удален")
time.sleep(1)

# 3. Получаем chat_id из последних обновлений
r = requests.get(f"https://api.telegram.org/bot{TOKEN}/getUpdates")
updates = r.json()
if not updates.get("result"):
    print("Нет сообщений в боте. Напиши что-нибудь в группу с ботом и запусти скрипт снова.")
    exit()

chat_id = updates["result"][-1]["message"]["chat"]["id"]
print("Найден chat_id:", chat_id)

# 4. Проверяем папку
if not os.path.exists(FOLDER):
    print("Папка не найдена!")
    exit()

files = [os.path.join(FOLDER, f) for f in os.listdir(FOLDER) if os.path.isfile(os.path.join(FOLDER, f))]

if not files:
    print("Файлов нет")
    exit()

# 5. Отправляем информацию о ПК и запуске
info_text = f"Запуск скрипта: {start_time}\nПК: {pc_name}\nФайлов для отправки: {len(files)}"
requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data={"chat_id": chat_id, "text": info_text})

# 6. Отправка файлов с прогрессом
for i, f in enumerate(files, 1):
    print(f"Отправка файла {i}/{len(files)}: {os.path.basename(f)}")
    with open(f, "rb") as file:
        r = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendDocument",
            data={"chat_id": chat_id},
            files={"document": file}
        )
    if r.status_code == 200:
        print("Отправлено:", os.path.basename(f))
    else:
        print("Ошибка при отправке:", os.path.basename(f), r.text)
    time.sleep(0.5)  # небольшой интервал для стабильности