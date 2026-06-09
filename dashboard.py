import streamlit as st
import pandas as pd
from pymongo import MongoClient
import folium
from streamlit_folium import st_folium
import time

st.set_page_config(page_title="Smart Transit Dashboard", layout="wide")
st.title("🚌 لوحة التحكم الذكية لنظام النقل اللحظي (النسخة الهادئة)")

# الاتصال بـ MongoDB
mongo_client = MongoClient('mongodb://localhost:27017/')
db = mongo_client['smart_transit']
collection = db['bus_logs']

placeholder = st.empty()

# 🧠 هنا الحيلة: بنحتفظ بآخر وقت إشارة عرضناها عشان ميرسمش نفس الحاجة تاني
last_displayed_timestamp = None

while True:
    # جلب آخر إشارة واحدة فقط وصلت حالا من قاعدة البيانات
    latest_record = list(collection.find().sort("timestamp", -1).limit(1))
    
    if latest_record:
        latest_data = latest_record[0]
        current_timestamp = latest_data['timestamp']
        
        # مش هيرسم ولا يحدث الشاشة غير لو فيه إشارة جديدة فعلاً وصلت بالوقت الجديد!
        if current_timestamp != last_displayed_timestamp:
            last_displayed_timestamp = current_timestamp
            
            # جلب آخر 10 سجلات للجدول
            all_data = list(collection.find().sort("timestamp", -1).limit(10))
            df = pd.DataFrame(all_data)
            
            with placeholder.container():
                kpi1, kpi2, kpi3 = st.columns(3)
                kpi1.metric(label="رقم الأتوبيس 🚌", value=latest_data['bus_id'])
                kpi2.metric(label="السرعة الحالية 💨", value=f"{latest_data['speed_kmh']} كم/ساعة")
                kpi3.metric(label="آخر تحديث من الأتوبيس ⏱️", value=latest_data['timestamp'])
                
                st.subheader("📍 الموقع الحالي على الخريطة (Live GPS)")
                m = folium.Map(location=[latest_data['latitude'], latest_data['longitude']], zoom_start=12)
                
                color = "red" if latest_data['speed_kmh'] > 80 else "green"
                folium.Marker(
                    [latest_data['latitude'], latest_data['longitude']],
                    popup=f"Bus: {latest_data['bus_id']} - Speed: {latest_data['speed_kmh']} km/h",
                    icon=folium.Icon(color=color, icon="info-sign")
                ).add_to(m)
                st_folium(m, width=1200, height=400)
                
                st.subheader("📋 سجل التحركات الأخير")
                st.dataframe(df[['bus_id', 'route_id', 'timestamp', 'speed_kmh', 'latitude', 'longitude']])
                
    # الـ Dashboard هتعمل تشيك خفيف كل ثانيتين في صمت من غير ما ترعش الشاشة
    time.sleep(2)