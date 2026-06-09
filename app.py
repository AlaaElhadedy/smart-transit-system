import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import time
import random
from datetime import datetime

st.set_page_config(page_title="Smart Transit Live Demo", layout="wide")
st.title("🚌 لوحة التحكم الذكية لنظام النقل اللحظي (Live Demo)")

st.info("💡 هذه نسخة معاينة حية للمشروع. النظام الكامل يعمل في الخلفية باستخدام Apache Kafka و MongoDB.")

placeholder = st.empty()

# محاكاة لخط سير الأتوبيس (القاهرة - الإسكندرية مثلاً)
base_lat, base_lng = 30.0444, 31.2357 # القاهرة

if 'history' not in st.session_state:
    st.session_state.history = []

while True:
    # توليد بيانات وهمية ذكية في غياب كافكا ومونجو
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    speed = random.randint(60, 95) # سرعات متغيرة
    
    # تحريك الأتوبيس تكة صغيرة لفوق وللشمال (باتجاه الإسكندرية)
    base_lat += random.uniform(0.001, 0.005)
    base_lng -= random.uniform(0.001, 0.005)
    
    log_entry = {
        "bus_id": "BUS-101",
        "route_id": "CAI-ALX",
        "timestamp": current_time,
        "speed_kmh": speed,
        "latitude": base_lat,
        "longitude": base_lng
    }
    
    # حفظ في السجل (أحدث 10 نقط)
    st.session_state.history.insert(0, log_entry)
    if len(st.session_state.history) > 10:
        st.session_state.history.pop()
        
    df = pd.DataFrame(st.session_state.history)
    
    with placeholder.container():
        kpi1, kpi2, kpi3 = st.columns(3)
        kpi1.metric(label="رقم الأتوبيس 🚌", value="BUS-101")
        
        # لو السرعة فوق 80 نطلع إنذار
        if speed > 80:
            kpi2.metric(label="السرعة الحالية 💨", value=f"{speed} كم/ساعة", delta="🚨 تجاوز السرعة!", delta_color="inverse")
        else:
            kpi2.metric(label="السرعة الحالية 💨", value=f"{speed} كم/ساعة")
            
        kpi3.metric(label="آخر تحديث لقطة النت ⏱️", value=current_time)
        
        st.subheader("📍 الموقع الحالي على الخريطة (Live GPS)")
        m = folium.Map(location=[base_lat, base_lng], zoom_start=12)
        color = "red" if speed > 80 else "green"
        folium.Marker(
            [base_lat, base_lng],
            popup=f"Bus: BUS-101 - Speed: {speed} km/h",
            icon=folium.Icon(color=color, icon="info-sign")
        ).add_to(m)
        st_folium(m, width=1200, height=400, key=f"map_{time.time()}")
        
        st.subheader("📋 سجل التحركات اللحظي")
        st.dataframe(df[['bus_id', 'route_id', 'timestamp', 'speed_kmh', 'latitude', 'longitude']])
        
    time.sleep(5) # تحديث كل 5 ثواني على النت