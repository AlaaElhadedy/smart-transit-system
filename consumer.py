import json
from kafka import KafkaConsumer
from pymongo import MongoClient

# الاتصال بقاعدة بيانات MongoDB اللي في الدوكر
try:
    mongo_client = MongoClient('mongodb://localhost:27017/')
    db = mongo_client['smart_transit']
    collection = db['bus_logs']
    print("💾 تم الاتصال بقاعدة بيانات MongoDB بنجاح.")
except Exception as e:
    print(f"❌ خطأ في الاتصال بـ MongoDB: {e}")

# الاتصال بكافكا لقراءة البيانات من توبيك 'transit_data'
consumer = KafkaConsumer(
    'transit_data',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("📥 مستعد لاستقبال البيانات وتخزينها (Consumer)...")

# قراءة كل رسالة بتوصل فوراً وتخزينها
for message in consumer:
    data = message.value
    print(f"📥 استلمت من كافكا: {data}")
    
    # حفظ في MongoDB
    collection.insert_one(data)
    print("✅ تم الحفظ في قاعدة البيانات بنجاح.")