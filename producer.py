import time
import json
import random
from datetime import datetime
from kafka import KafkaProducer

# الاتصال بسيرفر كافكا اللي شغال في الدوكر
producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

print("🚌 تم تشغيل مُرسل بيانات الأتوبيسات (Producer)...")

# محاكاة لرحلة أتوبيس بيبعت إحداثياته كل ثانيتين
bus_id = "BUS-101"
route_id = "Cairo-Alex"

while True:
    # عمل بيانات وهمية متغيرة (محاكاة للـ GPS والسرعة)
    geo_data = {
        "bus_id": bus_id,
        "route_id": route_id,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "latitude": round(random.uniform(30.0, 31.2), 6),
        "longitude": round(random.uniform(31.0, 32.5), 6),
        "speed_kmh": random.randint(40, 100)
    }
    
    # إرسال البيانات إلى توبيك في كافكا اسمه 'transit_data'
    producer.send('transit_data', value=geo_data)
    print(f"📡 تم إرسال إحداثيات الأتوبيس: {geo_data}")
    
    # انتظر ثانيتين وابعت الإشارة اللي بعدها
    time.sleep(25)