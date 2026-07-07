# frontend/streamlit/app.py

import streamlit as st
import requests
import time

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="VoiceAI Agent",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Hide default streamlit elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.block-container {padding-top: 0rem; padding-bottom: 0rem;}

/* Background - Professional dark gradient */
.stApp {
    background: linear-gradient(135deg, #0a0e1a 0%, #1a1f36 50%, #0f1a2e 100%);
    min-height: 100vh;
}

/* Card - Clean glass morphism */
.auth-card {
    background: rgba(255, 255, 255, 0.03);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 24px;
    padding: 48px 40px;
    box-shadow: 0 25px 50px rgba(0,0,0,0.6);
    max-width: 440px;
    margin: 0 auto;
}

/* Logo */
.logo-area {
    text-align: center;
    margin-bottom: 32px;
}

.logo-icon {
    font-size: 56px;
    display: block;
    margin-bottom: 8px;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}

.logo-title {
    font-size: 28px;
    font-weight: 700;
    color: #e8edf5;
    letter-spacing: -0.5px;
}

.logo-subtitle {
    font-size: 14px;
    color: rgba(200, 210, 230, 0.4);
    margin-top: 4px;
}

/* Tab buttons */
.tab-row {
    display: flex;
    background: rgba(255,255,255,0.04);
    border-radius: 12px;
    padding: 4px;
    margin-bottom: 28px;
}

.tab-btn {
    flex: 1;
    text-align: center;
    padding: 10px;
    border-radius: 10px;
    font-weight: 600;
    font-size: 14px;
    cursor: pointer;
    transition: all 0.3s;
}

.tab-active {
    background: linear-gradient(135deg, #4a6cf7, #6366f1);
    color: white;
}

.tab-inactive {
    color: rgba(200, 210, 230, 0.4);
}

/* Input fields - Professional clean */
.stTextInput > div > div > input {
    background: rgba(20, 28, 45, 0.9) !important;
    border: 1px solid rgba(74, 108, 247, 0.25) !important;
    border-radius: 12px !important;
    color: #e8edf5 !important;
    padding: 12px 16px !important;
    font-size: 15px !important;
    transition: all 0.3s !important;
    caret-color: #6366f1 !important;
}

.stTextInput > div > div > input:focus {
    border-color: #4a6cf7 !important;
    box-shadow: 0 0 0 3px rgba(74, 108, 247, 0.15) !important;
    background: rgba(28, 38, 58, 0.95) !important;
}

.stTextInput > div > div > input::placeholder {
    color: rgba(180, 195, 220, 0.35) !important;
}

.stTextInput > div > div > input:disabled {
    background: rgba(15, 20, 35, 0.7) !important;
    color: rgba(180, 195, 220, 0.5) !important;
    border-color: rgba(74, 108, 247, 0.12) !important;
}

.stTextInput label {
    color: rgba(200, 215, 240, 0.8) !important;
    font-weight: 500 !important;
    font-size: 14px !important;
}

/* Fix webkit autofill background */
.stTextInput > div > div > input:-webkit-autofill,
.stTextInput > div > div > input:-webkit-autofill:hover,
.stTextInput > div > div > input:-webkit-autofill:focus {
    -webkit-box-shadow: 0 0 0px 1000px rgba(20, 28, 45, 0.95) inset !important;
    -webkit-text-fill-color: #e8edf5 !important;
    border-color: #4a6cf7 !important;
}

/* Primary button - Professional gradient */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #4a6cf7 0%, #6366f1 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px 24px !important;
    font-size: 16px !important;
    font-weight: 600 !important;
    letter-spacing: 0.3px !important;
    cursor: pointer !important;
    transition: all 0.3s !important;
    box-shadow: 0 4px 15px rgba(74, 108, 247, 0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(74, 108, 247, 0.4) !important;
    background: linear-gradient(135deg, #5a7cf7 0%, #7376f1 100%) !important;
}

.stButton > button:active {
    transform: translateY(0px) !important;
}

/* Dashboard */
.dash-header {
    background: rgba(255,255,255,0.03);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(255,255,255,0.06);
    padding: 16px 32px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: -1rem -1rem 0 -1rem;
}

.metric-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    transition: transform 0.3s;
}

.metric-card:hover {
    transform: translateY(-4px);
}

.metric-value {
    font-size: 36px;
    font-weight: 700;
    color: #4a6cf7;
}

.metric-label {
    font-size: 13px;
    color: rgba(200, 210, 230, 0.4);
    margin-top: 4px;
}

/* Chat area */
.chat-container {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 20px;
    padding: 24px;
    min-height: 400px;
    max-height: 500px;
    overflow-y: auto;
}

.msg-user {
    background: linear-gradient(135deg, #4a6cf7, #6366f1);
    color: white;
    padding: 12px 18px;
    border-radius: 18px 18px 4px 18px;
    margin: 8px 0;
    max-width: 80%;
    margin-left: auto;
    font-size: 14px;
}

.msg-bot {
    background: rgba(255,255,255,0.06);
    color: rgba(232, 237, 245, 0.9);
    padding: 12px 18px;
    border-radius: 18px 18px 18px 4px;
    margin: 8px 0;
    max-width: 80%;
    font-size: 14px;
}

.msg-label {
    font-size: 11px;
    color: rgba(200, 210, 230, 0.3);
    margin-bottom: 2px;
}

/* Feature badge */
.feature-badge {
    display: inline-block;
    background: rgba(74, 108, 247, 0.12);
    color: #818cf8;
    border: 1px solid rgba(74, 108, 247, 0.2);
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 12px;
    font-weight: 500;
    margin: 4px;
}

/* Divider */
.divider-text {
    text-align: center;
    color: rgba(200, 210, 230, 0.2);
    font-size: 13px;
    margin: 16px 0;
    position: relative;
}

.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #e8edf5;
    margin-bottom: 4px;
}

.section-sub {
    font-size: 14px;
    color: rgba(200, 210, 230, 0.35);
    margin-bottom: 20px;
}

/* Success/error alerts */
.stAlert {
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)


# ── Session State ───────────────────────────────────────────────────────────
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "auth_tab" not in st.session_state:
    st.session_state.auth_tab = "login"
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "active_page" not in st.session_state:
    st.session_state.active_page = "chat"

# Fake user store (in-memory for demo)
if "users" not in st.session_state:
    st.session_state.users = {"admin": "admin123", "demo": "demo123"}


# ── AUTH PAGE ───────────────────────────────────────────────────────────────
def auth_page():
    st.markdown("<br><br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        # Logo
        st.markdown("""
        <div class="logo-area">
            <span class="logo-icon">🎙️</span>
            <div class="logo-title">VoiceAI Agent</div>
            <div class="logo-subtitle">AI-Powered Customer Support Platform</div>
        </div>
        """, unsafe_allow_html=True)

        # Tab selector
        tab_col1, tab_col2 = st.columns(2)
        with tab_col1:
            if st.button("🔐  Login", key="tab_login", use_container_width=True):
                st.session_state.auth_tab = "login"
        with tab_col2:
            if st.button("✨  Sign Up", key="tab_signup", use_container_width=True):
                st.session_state.auth_tab = "signup"

        st.markdown("<br>", unsafe_allow_html=True)

        # ── LOGIN ──
        if st.session_state.auth_tab == "login":
            st.markdown('<div class="section-title">Welcome back</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-sub">Sign in to your account</div>', unsafe_allow_html=True)

            username = st.text_input("Username", placeholder="Enter your username", key="login_user")
            password = st.text_input("Password", placeholder="Enter your password", type="password", key="login_pass")

            st.markdown("<br>", unsafe_allow_html=True)

            if st.button("Sign In →", key="login_btn", use_container_width=True):
                if not username or not password:
                    st.error("Please fill in all fields.")
                elif username in st.session_state.users and st.session_state.users[username] == password:
                    with st.spinner("Signing you in..."):
                        time.sleep(0.8)
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.success(f"Welcome back, {username}!")
                    time.sleep(0.5)
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

            st.markdown('<div class="divider-text">— demo: admin / admin123 —</div>', unsafe_allow_html=True)

        # ── SIGNUP ──
        else:
            st.markdown('<div class="section-title">Create account</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-sub">Join VoiceAI Agent today</div>', unsafe_allow_html=True)

            new_user = st.text_input("Username", placeholder="Choose a username", key="signup_user")
            new_email = st.text_input("Email", placeholder="your@email.com", key="signup_email")
            new_pass = st.text_input("Password", placeholder="Create a strong password", type="password", key="signup_pass")
            confirm_pass = st.text_input("Confirm Password", placeholder="Repeat your password", type="password", key="signup_confirm")

            st.markdown("<br>", unsafe_allow_html=True)

            if st.button("Create Account →", key="signup_btn", use_container_width=True):
                if not all([new_user, new_email, new_pass, confirm_pass]):
                    st.error("Please fill in all fields.")
                elif new_pass != confirm_pass:
                    st.error("Passwords do not match.")
                elif len(new_pass) < 6:
                    st.error("Password must be at least 6 characters.")
                elif new_user in st.session_state.users:
                    st.error("Username already exists.")
                else:
                    with st.spinner("Creating your account..."):
                        time.sleep(0.8)
                    st.session_state.users[new_user] = new_pass
                    st.success(f"Account created! Welcome, {new_user}!")
                    st.session_state.auth_tab = "login"
                    time.sleep(0.8)
                    st.rerun()

        # Feature badges
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align:center">
            <span class="feature-badge">🤖 AI Powered</span>
            <span class="feature-badge">📞 Voice Calls</span>
            <span class="feature-badge">🔒 Secure</span>
            <span class="feature-badge">⚡ Real-time</span>
        </div>
        """, unsafe_allow_html=True)


# ── DASHBOARD PAGE ──────────────────────────────────────────────────────────
def dashboard_page():

    # Top navbar
    col_logo, col_nav, col_user = st.columns([1, 3, 1])
    with col_logo:
        st.markdown("### 🎙️ VoiceAI")
    with col_nav:
        nav_cols = st.columns(4)
        pages = [("💬 Chat", "chat"), ("📞 Calls", "calls"), ("📊 Stats", "stats"), ("⚙️ Settings", "settings")]
        for i, (label, page) in enumerate(pages):
            with nav_cols[i]:
                if st.button(label, key=f"nav_{page}", use_container_width=True):
                    st.session_state.active_page = page
    with col_user:
        st.markdown(f"<div style='text-align:right;color:rgba(255,255,255,0.7);padding-top:8px'>👤 {st.session_state.username}</div>", unsafe_allow_html=True)
        if st.button("Logout", key="logout_btn"):
            st.session_state.logged_in = False
            st.session_state.chat_history = []
            st.rerun()

    st.markdown("---")

    # ── CHAT PAGE ──
    if st.session_state.active_page == "chat":
        st.markdown("## 💬 Chat with AI Agent")
        st.markdown('<div class="section-sub">Ask anything — FAQs, orders, appointments</div>', unsafe_allow_html=True)

        # Chat history display
        chat_html = '<div class="chat-container">'
        if not st.session_state.chat_history:
            chat_html += '<div style="text-align:center;color:rgba(255,255,255,0.2);padding-top:80px;font-size:40px">🎙️<br><span style="font-size:16px;margin-top:8px;display:block">Start a conversation</span></div>'
        else:
            for msg in st.session_state.chat_history:
                if msg["role"] == "user":
                    chat_html += f'<div class="msg-label" style="text-align:right">You</div><div class="msg-user">{msg["content"]}</div>'
                else:
                    chat_html += f'<div class="msg-label">AI Agent</div><div class="msg-bot">{msg["content"]}</div>'
        chat_html += '</div>'
        st.markdown(chat_html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Input area
        input_col, btn_col = st.columns([5, 1])
        with input_col:
            question = st.text_input("", placeholder="Type your message here...", key="chat_input", label_visibility="collapsed")
        with btn_col:
            send = st.button("Send ➤", key="send_btn", use_container_width=True)

        if send and question.strip():
            st.session_state.chat_history.append({"role": "user", "content": question})
            with st.spinner("AI is thinking..."):
                try:
                    response = requests.post(f"{API_URL}/chat", json={"message": question}, timeout=60)
                    response.raise_for_status()
                    answer = response.json().get("response", "No response returned.")
                except requests.exceptions.ConnectionError:
                    answer = "Cannot reach the backend. Make sure it's running."
                except Exception as e:
                    answer = f"Error: {str(e)}"
            st.session_state.chat_history.append({"role": "assistant", "content": answer})
            st.rerun()

        # Quick prompts
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Quick prompts:**")
        q_cols = st.columns(4)
        quick_prompts = ["What is your refund policy?", "Check order ORD1001", "Book an appointment", "Shipping policy?"]
        for i, prompt in enumerate(quick_prompts):
            with q_cols[i]:
                if st.button(prompt, key=f"quick_{i}", use_container_width=True):
                    st.session_state.chat_history.append({"role": "user", "content": prompt})
                    with st.spinner("AI is thinking..."):
                        try:
                            response = requests.post(f"{API_URL}/chat", json={"message": prompt}, timeout=60)
                            answer = response.json().get("response", "No response.")
                        except:
                            answer = "Backend not reachable."
                    st.session_state.chat_history.append({"role": "assistant", "content": answer})
                    st.rerun()

    # ── CALLS PAGE ──
    elif st.session_state.active_page == "calls":
        st.markdown("## 📞 Outbound Calls")
        st.markdown('<div class="section-sub">Initiate AI voice calls to any number</div>', unsafe_allow_html=True)

        col1, col2 = st.columns([2, 1])
        with col1:
            phone = st.text_input("Phone Number", placeholder="+91xxxxxxxx", key="call_number")
            if st.button("📞 Start AI Call", key="call_btn", use_container_width=True):
                if not phone.strip():
                    st.error("Please enter a phone number.")
                else:
                    with st.spinner("Initiating call..."):
                        try:
                            r = requests.post(f"{API_URL}/api/vapi/calls", json={"phone_number": phone}, timeout=30)
                            if r.status_code == 200:
                                call_id = r.json().get("call", {}).get("id", "N/A")
                                st.success(f"Call initiated! ID: `{call_id}`")
                            else:
                                st.error(f"Error: {r.text}")
                        except:
                            st.error("Backend not reachable.")

        with col2:
            st.markdown("""
            <div class="metric-card">
                <div style="font-size:32px">📞</div>
                <div class="metric-label">Supported Regions</div>
                <br>
                <div style="color:white;font-size:13px">🇺🇸 United States<br>🇮🇳 India (+91)<br>🌍 + More</div>
            </div>
            """, unsafe_allow_html=True)

    # ── STATS PAGE ──
    elif st.session_state.active_page == "stats":
        st.markdown("## 📊 Dashboard Stats")

        m1, m2, m3, m4 = st.columns(4)
        metrics = [
            ("💬", str(len(st.session_state.chat_history) // 2), "Conversations"),
            ("📞", "3", "Calls Made"),
            ("🤖", "Active", "Agent Status"),
            ("⚡", "99.9%", "Uptime"),
        ]
        for col, (icon, val, label) in zip([m1, m2, m3, m4], metrics):
            with col:
                st.markdown(f"""
                <div class="metric-card">
                    <div style="font-size:28px">{icon}</div>
                    <div class="metric-value">{val}</div>
                    <div class="metric-label">{label}</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 🔌 System Status")
        s1, s2, s3 = st.columns(3)
        try:
            health = requests.get(f"{API_URL}/health", timeout=3).json()
            backend_ok = True
        except:
            health = {}
            backend_ok = False

        with s1:
            status = "🟢 Online" if backend_ok else "🔴 Offline"
            st.markdown(f"**Backend**: {status}")
        with s2:
            vapi = "🟢 Configured" if health.get("vapi_configured") else "🔴 Not configured"
            st.markdown(f"**Vapi**: {vapi}")
        with s3:
            asst = health.get("assistant_id", "Not set")
            st.markdown(f"**Assistant**: `{asst[:8]}...`" if asst and asst != "None" else "**Assistant**: Not set")

    # ── SETTINGS PAGE ──
    elif st.session_state.active_page == "settings":
        st.markdown("## ⚙️ Settings")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 👤 Profile")
            st.text_input("Username", value=st.session_state.username, disabled=True)
            st.text_input("New Password", type="password", placeholder="Leave blank to keep current")
            if st.button("Save Profile", use_container_width=True):
                st.success("Profile updated!")

        with col2:
            st.markdown("### 🤖 Agent Info")
            st.markdown(f"**Assistant ID:** `2edcec86-f735-481b-a4f5-8e35dbb914e7`")
            st.markdown(f"**Phone Number:** `+1 (775) 367-9964`")
            st.markdown(f"**LLM:** Llama 3.3 70B (Groq)")
            st.markdown(f"**STT:** Deepgram Nova-2")
            st.markdown(f"**TTS:** Vapi (Elliot)")

        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.chat_history = []
            st.success("Chat history cleared!")


# ── ROUTER ──────────────────────────────────────────────────────────────────
if st.session_state.logged_in:
    dashboard_page()
else:
    auth_page()
