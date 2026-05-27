import streamlit as st
import datetime
import os

# --- PAGE SETUP ---
st.set_page_config(
    page_title="One Drop Radio Live",
    page_icon="📻",
    layout="centered"
)

# --- THEME DESIGN ---
st.markdown("""
    <style>
    .main {
        background-color: #0b0b0b;
        color: #ffffff;
    }
    .stButton>button {
        background-color: #e50914;
        color: white;
        border-radius: 8px;
        width: 100%;
    }
    .main-title {
        text-align: center;
        font-family: 'Helvetica Neue', sans-serif;
        color: #FFD700;
        font-size: 3.5rem;
        font-weight: bold;
        margin-bottom: 0px;
    }
    .sub-title {
        text-align: center;
        color: #4CAF50;
        font-size: 1.3rem;
        margin-bottom: 40px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (MONETIZATION & DETAILS) ---
st.sidebar.title("📻 Studio Deck")
st.sidebar.markdown("---")
st.sidebar.success("🟢 STREAMING STATUS: LIVE")
st.sidebar.markdown("""
**Show:** The Reggae Junction  
**Selector:** DJ Victor  
""")

st.sidebar.markdown("---")
st.sidebar.subheader("📢 Direct Advertising")
st.sidebar.info(
    "Targeting the diaspora or local listeners? "
    "Secure this banner slot via ads@onedropradio.com"
)

# --- MAIN PAGE DISPLAY ---
st.markdown('<p class="main-title">ONE DROP RADIO</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Culture, Riddims & One Drop Vibrations</p>', unsafe_allow_html=True)

st.write("### 🔊 Listen Live Now")
# Input your unique public Zeno listening stream link below
STREAM_URL = "https://stream.zeno.fm/your_unique_stream_id" 
st.audio(STREAM_URL, format="audio/mp3")

st.markdown("---")

# --- LISTENER INTERACTION FORM ---
st.write("### 📥 Studio Request Box")
with st.form(key="request_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Name / Handle")
    with col2:
        location = st.text_input("Location (City/Country)")
        
    message = st.text_area("Your Shout-out or Song Request")
    submit = st.form_submit_button(label="Send Message to Booth")
    
    if submit:
        if name and message:
            with open("listener_requests.txt", "a", encoding="utf-8") as f:
                time_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{time_stamp}] {name} ({location}): {message}\n")
            st.success("Sent! Keep locked, the DJ is processing your request.")
        else:
            st.error("Please provide both your name/handle and a message.")