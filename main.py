import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import asyncio
from telegram import Bot
from datetime import datetime

# === TELEGRAM БОТ ===
BOT_TOKEN = "ВАШ_ТОКЕН_ЗДЕСЬ" # Мұнда дұрыс токеніңізді қойыңыз
CHAT_ID = 1384677771  # Сіздің Chat ID

bot = Bot(token=BOT_TOKEN)

# === ПСЕВДО ДЕРЕКТЕР ===
# IP, әрекет саны және әр әрекет ұзақтығы
data = pd.DataFrame({
    'ip': ['192.168.1.10']*5 + ['212.154.2.55']*5,
    'attempts': [1,1,1,1,1, 300,301,299,305,310],
    'duration': [2.1,2.0,2.2,2.1,2.0, 0.1,0.1,0.12,0.1,0.09],
    'timestamp': pd.date_range('2025-11-01 09:12', periods=10, freq='T')
})

# === ANOMALY DETECTOR ===
clf = IsolationForest(contamination=0.2, random_state=42)
clf.fit(data[['attempts','duration']])
data['anomaly'] = clf.predict(data[['attempts','duration']])
# anomaly = -1 → аномалия

async def notify_anomalies():
    for idx, row in data.iterrows():
        if row['anomaly'] == -1:
            msg = (
                f"⚠️ Аномалия анықталды!\n"
                f"IP: {row['ip']}\n"
                f"Уақыты: {row['timestamp']}\n"
                f"Ауытқу: attempts={row['attempts']}, duration={row['duration']}"
            )
            try:
                await bot.send_message(chat_id=CHAT_ID, text=msg)
                print("Хабарлама жіберілді:", row['ip'], row['timestamp'])
            except Exception as e:
                print("Қате:", e)

asyncio.run(notify_anomalies())

