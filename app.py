import streamlit as st
import pandas as pd
from datetime import datetime

# --- ตั้งค่าหน้าเว็บ ---
st.set_page_config(
    page_title="Lost & Found Hub",
    page_icon="🔍",
    layout="centered"
)

# --- Data Management (ใช้ Session State สำหรับ Demo) ---
# หมายเหตุ: ในการใช้งานจริง ควรต่อ Database เช่น Google Sheets หรือ SQLite เพื่อให้ข้อมูลไม่หายเมื่อปิดเว็บ
if 'data' not in st.session_state:
    st.session_state['data'] = [
        {"type": "Lost", "item": "iPhone 15 Pro", "location": "ห้องสมุด ชั้น 2", "desc": "เคสสีดำ มีสติ๊กเกอร์แมว", "contact": "081-234-5678", "time": "12:30"},
        {"type": "Found", "item": "กุญแจรถ Honda", "location": "โรงอาหาร", "desc": "พวงกุญแจตุ๊กตาหมี", "contact": "Line: found_hub", "time": "10:15"},
    ]

# --- Custom CSS (หัวใจของธีม Neon Glowing) ---
st.markdown("""
<style>
    /* พื้นหลังหลัก */
    .stApp {
        background-color: #050510;
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(0, 242, 255, 0.15) 0%, transparent 20%),
            radial-gradient(circle at 90% 80%, rgba(255, 0, 85, 0.15) 0%, transparent 20%);
    }

    /* ปรับแต่ง Input Fields */
    .stTextInput > div > div > input, .stTextArea > div > div > textarea {
        background-color: rgba(255, 255, 255, 0.05);
        color: white;
        border: 1px solid rgba(0, 242, 255, 0.3);
        border-radius: 10px;
    }
    .stTextInput > div > div > input:focus {
        border-color: #00f2ff;
        box-shadow: 0 0 10px #00f2ff;
    }

    /* ปรับแต่งปุ่มกด */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #00f2ff, #00a8ff);
        color: black;
        font-weight: bold;
        border: none;
        border-radius: 20px;
        padding: 0.5rem 1rem;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        box-shadow: 0 0 20px #00f2ff;
        transform: scale(1.02);
        color: black;
    }

    /* การ์ดแสดงรายการ (Glassmorphism) */
    .neon-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: transform 0.3s;
        position: relative;
        overflow: hidden;
    }
    .neon-card:hover {
        transform: translateY(-5px);
        border-color: rgba(255, 255, 255, 0.3);
    }
    
    /* เส้นเรืองแสงด้านข้าง */
    .border-lost { border-left: 4px solid #ff0055; box-shadow: -5px 0 15px -5px rgba(255, 0, 85, 0.5); }
    .border-found { border-left: 4px solid #00f2ff; box-shadow: -5px 0 15px -5px rgba(0, 242, 255, 0.5); }

    /* Text Colors */
    h1, h2, h3 { color: white !important; text-shadow: 0 0 10px rgba(255,255,255,0.5); }
    .tag-lost { color: #ff0055; font-weight: bold; text-shadow: 0 0 10px #ff0055; text-transform: uppercase; letter-spacing: 1px;}
    .tag-found { color: #00f2ff; font-weight: bold; text-shadow: 0 0 10px #00f2ff; text-transform: uppercase; letter-spacing: 1px;}
    .item-title { font-size: 1.2rem; font-weight: bold; color: white; margin: 5px 0; }
    .item-desc { color: #ccc; font-size: 0.9rem; }
    .item-meta { color: #888; font-size: 0.8rem; margin-top: 10px; display: flex; justify-content: space-between; }
    
</style>
""", unsafe_allow_html=True)

# --- ส่วนหัวของเว็บ ---
col1, col2 = st.columns([1, 4])
with col1:
    st.image("https://cdn-icons-png.flaticon.com/512/6122/6122307.png", width=80) # Icon ตัวอย่าง
with col2:
    st.markdown("<h1>NEON <span style='color:#00f2ff'>L</span>OST & <span style='color:#ff0055'>F</span>OUND</h1>", unsafe_allow_html=True)
    st.caption("ศูนย์รวมแจ้งของหายและเก็บได้ (Demo System)")

st.divider()

# --- ส่วน Tab เปลี่ยนหน้า ---
tab1, tab2 = st.tabs(["📢 แจ้งเรื่องใหม่", "📡 รายการล่าสุด"])

# --- Tab 1: ฟอร์มแจ้งเรื่อง ---
with tab1:
    st.markdown("### 📝 บันทึกข้อมูล")
    
    with st.form("entry_form", clear_on_submit=True):
        type_choice = st.radio("ประเภทรายการ", ["ของหาย (Lost)", "เก็บได้ (Found)"], horizontal=True)
        
        c1, c2 = st.columns(2)
        item_name = c1.text_input("ชื่อสิ่งของ", placeholder="เช่น กระเป๋าตังค์, iPhone")
        location = c2.text_input("สถานที่", placeholder="เช่น โรงอาหาร, ตึก 5")
        
        description = st.text_area("รายละเอียดเพิ่มเติม", placeholder="สี, ตำหนิ, ยี่ห้อ")
        contact = st.text_input("ช่องทางติดต่อ", placeholder="Line ID หรือ เบอร์โทร")
        
        submitted = st.form_submit_button("🚀 ส่งข้อมูลเข้าระบบ")
        
        if submitted and item_name and contact:
            new_entry = {
                "type": "Lost" if "Lost" in type_choice else "Found",
                "item": item_name,
                "location": location,
                "desc": description,
                "contact": contact,
                "time": datetime.now().strftime("%H:%M")
            }
            # เพิ่มข้อมูลไว้ด้านบนสุด
            st.session_state['data'].insert(0, new_entry)
            st.success("บันทึกข้อมูลเรียบร้อย!")
            st.rerun() # รีโหลดหน้าเพื่ออัปเดตข้อมูลทันที

# --- Tab 2: แสดงรายการ (Feed) ---
with tab2:
    st.markdown("### 📡 Live Feed")
    
    # ตัวกรอง
    filter_option = st.selectbox("กรองข้อมูล", ["ทั้งหมด", "เฉพาะของหาย", "เฉพาะที่เก็บได้"])
    
    for item in st.session_state['data']:
        # Logic การกรอง
        if filter_option == "เฉพาะของหาย" and item['type'] != "Lost": continue
        if filter_option == "เฉพาะที่เก็บได้" and item['type'] != "Found": continue

        # กำหนด Style ตามประเภท
        border_class = "border-lost" if item['type'] == "Lost" else "border-found"
        tag_class = "tag-lost" if item['type'] == "Lost" else "tag-found"
        tag_text = "🚨 ตามหาของหาย" if item['type'] == "Lost" else "💎 เก็บได้ส่งคืน"
        icon = "fas fa-search" if item['type'] == "Lost" else "fas fa-hand-holding-heart"

        # สร้าง HTML Card
        st.markdown(f"""
        <div class="neon-card {border_class}">
            <div class="{tag_class}"><i class="{icon}"></i> {tag_text}</div>
            <div class="item-title">{item['item']}</div>
            <div class="item-desc">📍 <b>สถานที่:</b> {item['location']}</div>
            <div class="item-desc">📝 <b>รายละเอียด:</b> {item['desc']}</div>
            <div class="item-meta">
                <span>📞 {item['contact']}</span>
                <span>⏰ {item['time']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
