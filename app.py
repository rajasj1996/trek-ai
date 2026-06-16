import os
import streamlit as st
from groq import Groq
from prompts import SYSTEM_PROMPT
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
MODEL = "llama-3.3-70b-versatile"

st.set_page_config(
    page_title="TrekMate AI",
    page_icon="🏔️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Inter:wght@300;400;500&display=swap');

    /* Base */
    html, body, [data-testid="stAppViewContainer"] {
        background: #0a0f1e;
        color: #e8e8e8;
        font-family: 'Inter', sans-serif;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1b2a 0%, #0a1628 60%, #0d1f0d 100%);
        border-right: 1px solid rgba(255,255,255,0.06);
    }

    /* Hide default header */
    [data-testid="stHeader"] { display: none; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }

    /* Main content area */
    [data-testid="stMainBlockContainer"] {
        padding: 0 2rem;
        max-width: 860px;
        margin: 0 auto;
    }

    /* Hero header */
    .hero {
        text-align: center;
        padding: 2.5rem 0 1.5rem 0;
        border-bottom: 1px solid rgba(255,255,255,0.06);
        margin-bottom: 1.5rem;
    }
    .hero h1 {
        font-family: 'Playfair Display', serif;
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #a8edea, #fed6e3, #c3cfe2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .hero p {
        color: rgba(255,255,255,0.45);
        font-size: 0.95rem;
        margin-top: 0.4rem;
        letter-spacing: 0.5px;
        font-weight: 300;
    }

    /* Chat messages */
    [data-testid="stChatMessage"] {
        background: transparent !important;
        padding: 0.4rem 0 !important;
    }

    /* User bubble */
    [data-testid="stChatMessage"][data-testid*="user"],
    div[class*="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        flex-direction: row-reverse;
    }

    .stChatMessage [data-testid="chatAvatarIcon-user"] ~ div,
    [data-testid="stChatMessageContent"]:has(+ [data-testid="chatAvatarIcon-user"]) {
        background: linear-gradient(135deg, #1a3a2a, #1e4d2b) !important;
        border: 1px solid rgba(100, 200, 120, 0.2) !important;
        border-radius: 18px 4px 18px 18px !important;
    }

    /* Message content styling */
    [data-testid="stChatMessageContent"] {
        border-radius: 4px 18px 18px 18px;
        padding: 1rem 1.2rem !important;
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(255,255,255,0.07) !important;
        font-size: 0.95rem;
        line-height: 1.7;
        color: #dde !important;
    }

    /* Chat input */
    [data-testid="stChatInput"] {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(255,255,255,0.12) !important;
        border-radius: 14px !important;
        color: white !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: rgba(168, 237, 234, 0.4) !important;
        box-shadow: 0 0 0 3px rgba(168, 237, 234, 0.06) !important;
    }
    [data-testid="stChatInput"] textarea {
        color: #e8e8e8 !important;
        font-family: 'Inter', sans-serif !important;
    }

    /* Sidebar content */
    .sidebar-section {
        padding: 1rem;
        margin-bottom: 1rem;
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 12px;
    }
    .sidebar-section h3 {
        font-family: 'Playfair Display', serif;
        font-size: 1rem;
        color: #a8edea;
        margin: 0 0 0.8rem 0;
        font-weight: 600;
    }
    .sidebar-item {
        font-size: 0.82rem;
        color: rgba(255,255,255,0.55);
        padding: 0.35rem 0;
        border-bottom: 1px solid rgba(255,255,255,0.04);
        cursor: pointer;
        transition: color 0.2s;
    }
    .sidebar-item:last-child { border-bottom: none; }
    .sidebar-item:hover { color: #a8edea; }

    /* Stat cards */
    .stat-row {
        display: flex;
        gap: 0.5rem;
        margin-bottom: 1rem;
    }
    .stat-card {
        flex: 1;
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 10px;
        padding: 0.7rem;
        text-align: center;
    }
    .stat-card .value {
        font-size: 1.4rem;
        font-weight: 600;
        color: #a8edea;
    }
    .stat-card .label {
        font-size: 0.7rem;
        color: rgba(255,255,255,0.35);
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* Quick prompt buttons */
    .stButton > button {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        color: rgba(255,255,255,0.65) !important;
        border-radius: 10px !important;
        font-size: 0.78rem !important;
        padding: 0.4rem 0.6rem !important;
        width: 100% !important;
        text-align: left !important;
        font-family: 'Inter', sans-serif !important;
        transition: all 0.2s !important;
    }
    .stButton > button:hover {
        background: rgba(168, 237, 234, 0.08) !important;
        border-color: rgba(168, 237, 234, 0.25) !important;
        color: #a8edea !important;
    }

    /* Divider */
    hr { border-color: rgba(255,255,255,0.06) !important; }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 4px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 4px; }
</style>
""", unsafe_allow_html=True)


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 1.2rem 0 1.5rem 0;">
        <div style="font-size:2.8rem;">🏔️</div>
        <div style="font-family:'Playfair Display',serif; font-size:1.3rem; color:#a8edea; font-weight:600;">TrekMate</div>
        <div style="font-size:0.75rem; color:rgba(255,255,255,0.3); margin-top:0.2rem;">AI Trekking Companion</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section"><h3>🌍 Popular Treks</h3>', unsafe_allow_html=True)
    treks = [
        "🇳🇵  Everest Base Camp, Nepal",
        "🇵🇪  Inca Trail, Peru",
        "🇹🇿  Kilimanjaro, Tanzania",
        "🇮🇳  Chadar Trek, Ladakh",
        "🇨🇱  Torres del Paine, Patagonia",
        "🇮🇹  Cinque Terre, Italy",
    ]
    for t in treks:
        st.markdown(f'<div class="sidebar-item">{t}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-section">
        <h3>⚡ Quick Topics</h3>
    </div>
    """, unsafe_allow_html=True)

    quick_prompts = {
        "📋 Gear checklist": "Give me a complete trekking gear checklist for a high-altitude trek.",
        "🗓️ Plan itinerary": "Plan a 7-day trek itinerary for a moderate difficulty trail.",
        "🏥 Altitude safety": "What are the signs of altitude sickness and how do I prevent it?",
        "💰 Budget estimate": "What's a realistic budget for a 10-day Himalayan trek?",
        "💪 Fitness prep": "What training plan should I follow for a high-altitude trek?",
    }

    for label, prompt in quick_prompts.items():
        if st.button(label, key=label):
            st.session_state["quick_prompt"] = prompt

    st.markdown("---")
    if st.button("🗑️ Clear Chat", key="clear"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("""
    <div style="padding: 1rem 0 0 0; text-align:center; font-size:0.72rem; color:rgba(255,255,255,0.2);">
        Powered by Llama 3.3 · Groq
    </div>
    """, unsafe_allow_html=True)


# ── Main chat area ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>Your AI Trekking Companion</h1>
    <p>Routes · Gear · Safety · Fitness · Budgets · Itineraries</p>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Welcome to **TrekMate** 🏔️\n\nI'm your AI trekking companion — ask me anything about planning your next adventure. I can help with:\n\n- 🗺️ **Routes & Itineraries** — day-by-day trek plans\n- 🎒 **Gear Lists** — personalized packing checklists\n- 🏥 **Safety & Health** — altitude, weather, emergencies\n- 💪 **Fitness Prep** — training plans for any level\n- 💰 **Budgeting** — permits, gear, food, transport costs\n\nSo — what trek are you dreaming about?"
    })

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Handle quick prompt button clicks
if "quick_prompt" in st.session_state:
    user_input = st.session_state.pop("quick_prompt")
else:
    user_input = st.chat_input("Ask about any trek, gear, route, or safety tip...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        stream = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages,
            max_tokens=2048,
            stream=True,
        )

        for chunk in stream:
            token = chunk.choices[0].delta.content or ""
            full_response += token
            placeholder.markdown(full_response + "▌")

        placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
