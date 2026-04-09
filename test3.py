import streamlit as st

st.set_page_config(page_title="AI + File Upload", layout="centered")

# ---------- SESSION ----------
if "open_chat" not in st.session_state:
    st.session_state.open_chat = False

if "open_upload" not in st.session_state:
    st.session_state.open_upload = False

# ---------- CSS ----------
st.markdown("""
<style>

/* 🌌 Background */
.stApp {
    background: linear-gradient(135deg, #1e3a8a, #0ea5e9);
}

/* Center container */
.container {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    margin-top: 150px;
}

/* 💬 Floating bubble */
div.stButton > button {
    background: linear-gradient(90deg, #22c1c3, #3a7bd5);
    color: white;
    padding: 18px 30px;
    border-radius: 50px;
    font-size: 20px;
    font-weight: 600;
    border: none;
    box-shadow: 0 10px 30px rgba(0,0,0,0.25);
    transition: 0.3s;
}

/* Hover */
div.stButton > button:hover {
    transform: scale(1.05);
}

/* 🌊 Floating animation (only for first button) */
@keyframes floatUpDown {
    0%   { transform: translateY(0px); }
    50%  { transform: translateY(-20px); }
    100% { transform: translateY(0px); }
}

/* Apply only to first button */
div.stButton:nth-of-type(1) {
    animation: floatUpDown 5s ease-in-out infinite;
}

/* 🤖 Chatbox & Upload box */
.box {
    background: rgba(255,255,255,0.1);
    padding: 20px;
    border-radius: 15px;
    margin-top: 30px;
    backdrop-filter: blur(10px);
    color: white;
    width: 300px;
}

</style>
""", unsafe_allow_html=True)

# ---------- UI ----------
st.markdown('<div class="container">', unsafe_allow_html=True)

# 💬 Floating AI
if st.button("💬 Hey! I am your AI 😎"):
    st.session_state.open_chat = True

# 📁 Normal button
if st.button("📁 Browse Files"):
    st.session_state.open_upload = True

st.markdown('</div>', unsafe_allow_html=True)

# ---------- CHAT ----------
if st.session_state.open_chat:
    st.markdown('<div class="box">', unsafe_allow_html=True)

    st.write("🤖 AI: Hello! Ask me anything 👇")

    user_input = st.text_input("Type here:")

    if user_input:
        st.write("🧠 AI:", "You said →", user_input)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- FILE UPLOAD ----------
if st.session_state.open_upload:
    st.markdown('<div class="box">', unsafe_allow_html=True)

    st.write("📁 Upload your file")

    file = st.file_uploader("Choose a file")

    if file:
        st.success(f"Uploaded: {file.name}")

    st.markdown('</div>', unsafe_allow_html=True)