import streamlit as st
import random
import time

# --- PAGE CONFIG (Spoiler-free title & icon for link previews and browser tabs) ---
st.set_page_config(
    page_title="My Kaju Katli ✨",
    page_icon="💜",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- CUSTOM CSS: DYNAMIC LIGHT/DARK PURPLE-PINK THEME & RUNNING ANIMATIONS ---
st.markdown("""
    <style>
    /* Hide Streamlit default header, footer, and anchor links */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    [data-testid="stHeaderActionElements"] {display: none;}

    /* Theme Variables: Light Mode Default */
    :root {
        --bg-grad-1: #F3E5FF;
        --bg-grad-2: #FFE6F0;
        --bg-grad-3: #F9F0FF;
        --card-bg: rgba(255, 255, 255, 0.88);
        --card-border: #DFB5FF;
        --text-main: #2A1238;
        --text-sub: #5A189A;
        --box-bg: rgba(248, 237, 255, 0.92);
        --input-bg: #FFFFFF;
        --input-border: #C77DFF;
        --placeholder-color: #8E6BA8;
        --pill-bg: #F3E5FF;
        --pill-text: #5A189A;
        --pill-border: #D09BFF;
        --divider-color: rgba(157, 78, 221, 0.25);
    }

    /* Theme Variables: Automatic Dark Mode Adaptation */
    @media (prefers-color-scheme: dark) {
        :root {
            --bg-grad-1: #160A24;
            --bg-grad-2: #29102E;
            --bg-grad-3: #1B0D2B;
            --card-bg: rgba(38, 19, 58, 0.85);
            --card-border: #7B2CBF;
            --text-main: #F8EDFF;
            --text-sub: #E0AAFF;
            --box-bg: rgba(49, 24, 74, 0.88);
            --input-bg: #26123B;
            --input-border: #9D4EDD;
            --placeholder-color: #B892D6;
            --pill-bg: rgba(157, 78, 221, 0.25);
            --pill-text: #F3D5FF;
            --pill-border: #9D4EDD;
            --divider-color: rgba(224, 170, 255, 0.25);
        }
    }

    /* Continuous Running Background Gradient Animation */
    @keyframes auroraShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Continuous Floating Particles Animation */
    @keyframes floatUp {
        0% {
            transform: translateY(105vh) rotate(0deg) scale(0.8);
            opacity: 0;
        }
        15% { opacity: 0.85; }
        85% { opacity: 0.85; }
        100% {
            transform: translateY(-15vh) rotate(360deg) scale(1.15);
            opacity: 0;
        }
    }

    @keyframes fadeInSlide {
        from { opacity: 0; transform: translateY(14px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes gentlePulse {
        0%, 100% { box-shadow: 0 6px 24px rgba(157, 78, 221, 0.22); }
        50% { box-shadow: 0 8px 34px rgba(255, 77, 109, 0.38); }
    }

    @keyframes heartbeatBtn {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.03); }
    }

    /* Main App Container with Running Animated Gradient */
    .stApp {
        background: linear-gradient(-45deg, var(--bg-grad-1), var(--bg-grad-2), var(--bg-grad-3), var(--bg-grad-2)) !important;
        background-size: 400% 400% !important;
        animation: auroraShift 12s ease infinite !important;
        color: var(--text-main) !important;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3.5rem;
        padding-left: 1rem;
        padding-right: 1rem;
        max-width: 500px;
        position: relative;
        z-index: 2;
    }

    /* Dynamic Text Coloring across all native Streamlit text */
    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp p, .stApp label, .stApp span, .stMarkdown,
    div[data-testid="stRadio"] label p, div[data-testid="stTextInput"] label p {
        color: var(--text-main) !important;
    }

    hr {
        border-color: var(--divider-color) !important;
    }

    /* Running Background Floating Layer */
    .floating-bg {
        position: fixed;
        top: 0; left: 0; width: 100vw; height: 100vh;
        pointer-events: none;
        overflow: hidden;
        z-index: 1;
    }

    .floater {
        position: absolute;
        bottom: -50px;
        animation: floatUp linear infinite;
        opacity: 0;
        user-select: none;
    }

    /* Landing Page Card */
    .landing-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        padding: 36px 24px;
        border-radius: 26px;
        border: 1.5px solid var(--card-border);
        margin-top: 12vh;
        margin-bottom: 22px;
        text-align: center;
        animation: fadeInSlide 0.9s ease-out, gentlePulse 3.5s infinite ease-in-out;
    }

    .landing-heart {
        font-size: 48px;
        margin-bottom: 10px;
        display: inline-block;
        animation: heartbeatBtn 2s infinite ease-in-out;
    }

    .landing-heading {
        background: linear-gradient(90deg, #9D4EDD, #FF4D6D);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 28px;
        font-weight: 800;
        margin-bottom: 12px;
        line-height: 1.3;
    }

    .landing-text {
        color: var(--text-main) !important;
        font-size: 16px;
        line-height: 1.65;
        margin-bottom: 8px;
    }

    .landing-sub {
        color: var(--text-sub) !important;
        font-size: 14px;
        font-weight: 600;
        margin-top: 14px;
        margin-bottom: 0px;
    }

    /* Main Birthday Header Card */
    .fizakif-card {
        background: var(--card-bg);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        padding: 24px 20px;
        border-radius: 22px;
        border: 1.5px solid var(--card-border);
        margin-bottom: 20px;
        text-align: center;
        animation: fadeInSlide 0.8s ease-out, gentlePulse 3.5s infinite ease-in-out;
    }

    .fizakif-title {
        background: linear-gradient(90deg, #9D4EDD, #FF4D6D);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 29px;
        font-weight: 800;
        margin-bottom: 6px;
    }

    .fizakif-subtitle {
        color: var(--text-sub) !important;
        font-size: 15px;
        font-weight: 500;
        margin-bottom: 0px;
    }

    /* Custom Dynamic Stat Cards */
    .stat-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
        margin-top: 14px;
        animation: fadeInSlide 0.5s ease-out;
    }

    .stat-card {
        background: var(--card-bg);
        border: 1.5px solid var(--card-border);
        border-radius: 18px;
        padding: 16px 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(157, 78, 221, 0.12);
    }

    .stat-label {
        font-size: 13px;
        font-weight: 600;
        color: var(--text-sub) !important;
        margin-bottom: 4px;
    }

    .stat-value {
        font-size: 26px;
        font-weight: 800;
        color: var(--text-main) !important;
        margin-bottom: 8px;
    }

    .stat-pill {
        display: inline-block;
        background: var(--pill-bg);
        color: var(--pill-text) !important;
        border: 1px solid var(--pill-border);
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
    }

    /* Reason Box Card */
    .reason-box {
        background: var(--box-bg);
        border-left: 5px solid #9D4EDD;
        border-top: 1px solid var(--card-border);
        border-right: 1px solid var(--card-border);
        border-bottom: 1px solid var(--card-border);
        padding: 16px;
        border-radius: 14px;
        font-size: 16px;
        color: var(--text-main) !important;
        font-weight: 500;
        margin: 12px 0;
        text-align: left;
        box-shadow: 0 3px 12px rgba(157, 78, 221, 0.12);
        animation: fadeInSlide 0.5s ease-out;
    }

    /* Voucher Ticket */
    .voucher-ticket {
        background: linear-gradient(135deg, #7B2CBF 0%, #D81B60 100%);
        color: #FFFFFF !important;
        padding: 22px;
        border-radius: 18px;
        border: 2px dashed #F3D5FF;
        margin: 15px 0;
        text-align: center;
        box-shadow: 0 8px 20px rgba(123, 44, 191, 0.28);
        animation: fadeInSlide 0.6s ease-out;
    }
    .voucher-ticket div {
        color: #FFFFFF !important;
    }

    /* Custom Result Badges */
    .magic-result {
        background: var(--box-bg);
        border: 1.5px solid #9D4EDD;
        color: var(--text-main) !important;
        padding: 14px 16px;
        border-radius: 14px;
        font-weight: 600;
        margin-top: 10px;
        animation: fadeInSlide 0.4s ease-out;
    }

    .love-alert {
        background: var(--box-bg);
        border: 1.5px solid #FF4D6D;
        color: var(--text-main) !important;
        padding: 14px 16px;
        border-radius: 14px;
        font-weight: 600;
        margin-top: 10px;
        animation: fadeInSlide 0.4s ease-out;
    }

    /* Buttons: Purple-to-Pink gradient */
    div.stButton > button {
        border-radius: 28px;
        height: 52px;
        font-weight: 600;
        font-size: 16px;
        background: linear-gradient(90deg, #9D4EDD 0%, #FF4D6D 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        box-shadow: 0 4px 14px rgba(157, 78, 221, 0.35);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    div.stButton > button p {
        color: #FFFFFF !important;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(157, 78, 221, 0.45);
    }

    /* Download button styling */
    div.stDownloadButton > button {
        border-radius: 28px;
        height: 48px;
        font-weight: 600;
        background: linear-gradient(90deg, #7B2CBF 0%, #9D4EDD 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
    }
    div.stDownloadButton > button p {
        color: #FFFFFF !important;
    }

    /* Radio button card styling */
    div[data-testid="stRadio"] > div {
        background-color: var(--card-bg);
        padding: 12px 16px;
        border-radius: 16px;
        border: 1.5px solid var(--card-border);
    }

    /* Secret Vault Input Box Border & Placeholder Contrast */
    div[data-testid="stTextInput"] div[data-baseweb="input"] {
        background-color: var(--input-bg) !important;
        border: 2px solid var(--input-border) !important;
        border-radius: 16px !important;
        box-shadow: 0 3px 10px rgba(157, 78, 221, 0.12) !important;
    }
    div[data-testid="stTextInput"] input {
        background-color: transparent !important;
        color: var(--text-main) !important;
        -webkit-text-fill-color: var(--text-main) !important;
        font-weight: 500 !important;
    }
    div[data-testid="stTextInput"] input::placeholder {
        color: var(--placeholder-color) !important;
        -webkit-text-fill-color: var(--placeholder-color) !important;
        opacity: 1 !important;
    }
    </style>

    <!-- Continuous Running Background Animation (Floating Hearts & Sparkles) -->
    <div class="floating-bg">
        <div class="floater" style="left: 5%; font-size: 18px; animation-duration: 9s; animation-delay: 0s;">💜</div>
        <div class="floater" style="left: 14%; font-size: 14px; animation-duration: 12s; animation-delay: 3s;">✨</div>
        <div class="floater" style="left: 24%; font-size: 20px; animation-duration: 10s; animation-delay: 1.5s;">💖</div>
        <div class="floater" style="left: 35%; font-size: 16px; animation-duration: 13s; animation-delay: 5s;">🌸</div>
        <div class="floater" style="left: 46%; font-size: 22px; animation-duration: 9.5s; animation-delay: 2s;">💜</div>
        <div class="floater" style="left: 57%; font-size: 15px; animation-duration: 11s; animation-delay: 6.5s;">✨</div>
        <div class="floater" style="left: 68%; font-size: 19px; animation-duration: 10.5s; animation-delay: 0.8s;">💕</div>
        <div class="floater" style="left: 79%; font-size: 16px; animation-duration: 12.5s; animation-delay: 4s;">💜</div>
        <div class="floater" style="left: 89%; font-size: 20px; animation-duration: 9.8s; animation-delay: 2.8s;">✨</div>
        <div class="floater" style="left: 94%; font-size: 15px; animation-duration: 11.5s; animation-delay: 7s;">💖</div>
    </div>
""", unsafe_allow_html=True)

# --- SESSION STATE INITIALIZATION ---
if "entered_app" not in st.session_state:
    st.session_state.entered_app = False
if "reason_index" not in st.session_state:
    st.session_state.reason_index = 0
if "won_voucher" not in st.session_state:
    st.session_state.won_voucher = None
if "magic_checked" not in st.session_state:
    st.session_state.magic_checked = False


# ==========================================
# PAGE 1: ROMANTIC LANDING PAGE
# ==========================================
if not st.session_state.entered_app:
    st.markdown("""
        <div class="landing-card">
            <div class="landing-heart">💜</div>
            <div class="landing-heading">To my sweetest kaju katli, Fizza 💜</div>
            <p class="landing-text">
                I put together a small surprise just for you today. It has a few cute things, 
                a little bit of fun, and everything that makes <b>Fizakif</b> so close to my heart.
            </p>
            <p class="landing-sub">Tap below whenever you're ready ✨</p>
        </div>
    """, unsafe_allow_html=True)

    if st.button("💜 Click Here, My Love ✨", use_container_width=True):
        st.session_state.entered_app = True
        st.session_state.just_unlocked = True
        st.rerun()


# ==========================================
# PAGE 2: FULL BIRTHDAY SURPRISE EXPERIENCE
# ==========================================
else:
    if st.session_state.get("just_unlocked", False):
        st.balloons()
        st.session_state.just_unlocked = False

    # --- HEADER CARD ---
    st.markdown("""
        <div class="fizakif-card">
            <div class="fizakif-title">Happy Birthday, Fizza! 🎂✨</div>
            <p class="fizakif-subtitle">For the heart of <b>Fizakif</b> • Dec 12</p>
        </div>
    """, unsafe_allow_html=True)

    # --- SECTION 1: CUTENESS CHECK ---
    st.markdown("### 1. Today's Fizza Cuteness Check ✨")
    st.write("Before we start, let's see how cute Fizza is looking today.")

    if st.button("💜 Tap to Check Fizza's Cuteness", use_container_width=True):
        with st.spinner("Checking that pretty smile, pure heart, and endless charm..."):
            time.sleep(1.4)
        st.session_state.magic_checked = True
        st.balloons()

    if st.session_state.magic_checked:
        st.markdown("""
            <div class="love-alert">
                💜 Off the charts! Honestly, nobody else even comes close to you today.
            </div>
            <div class="stat-grid">
                <div class="stat-card">
                    <div class="stat-label">Fizza's Cuteness</div>
                    <div class="stat-value">∞ / 10</div>
                    <div class="stat-pill">✨ Too cute to handle</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Fizakif Bond</div>
                    <div class="stat-value">100%</div>
                    <div class="stat-pill">💜 Made for each other</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.divider()

    # --- SECTION 2: THE PLAYFUL QUIZ ---
    st.markdown("### 2. Quick Fizakif Question 💜")
    answer = st.radio(
        "Be honest, who is ALWAYS right in Fizakif?",
        options=["Pick an answer...", "Fizza (Obviously)", "The other half of Fizakif", "50-50 Compromise"],
        index=0
    )

    if answer == "Fizza (Obviously)":
        st.markdown("""
            <div class="magic-result">
                🎉 Correct! You never lose an argument anyway.
            </div>
        """, unsafe_allow_html=True)
    elif answer in ["The other half of Fizakif", "50-50 Compromise"]:
        st.markdown("""
            <div class="love-alert">
                🙈 Nice try! That option doesn't exist in Fizakif. Go ahead and pick 'Fizza (Obviously)'!
            </div>
        """, unsafe_allow_html=True)

    st.divider()

    # --- SECTION 3: WHY FIZAKIF LOVES FIZZA ---
    st.markdown("### 3. Little Reasons I Adore You 💌")

    reasons = [
        "1. Because one smile from you makes my whole day better.",
        "2. Because being with you makes Fizakif feel like home.",
        "3. Because even when you're hungry and moody, you're still adorable.",
        "4. Because you actually listen to my random stories and laugh at my lame jokes.",
        "5. Because planning our future together is my favorite thing in the world.",
        "6. Because even simple, boring days feel special when I spend them with you."
    ]

    st.markdown(f"""
        <div class="reason-box">
            {reasons[st.session_state.reason_index]}
        </div>
    """, unsafe_allow_html=True)

    if st.button("✨ Tap for Another Reason", use_container_width=True):
        st.session_state.reason_index = (st.session_state.reason_index + 1) % len(reasons)
        st.rerun()

    st.divider()

    # --- SECTION 4: BIRTHDAY VOUCHER SPINNER ---
    st.markdown("### 4. Your Birthday Treat Spinner 🎁")
    st.write("Tap the button below to win a special birthday treat you can claim anytime:")

    vouchers = [
        "🍽️ Unlimited Favorite Food Date (You pick the place, zero complaints!)",
        "🛍️ Guilt-Free Shopping Spree Pass",
        "🍦 Late-Night Ice Cream or Dessert Run",
        "👑 'I Win This Argument' Instant Royal Pass",
        "🎬 Cozy Movie Night + Full Control of the Remote"
    ]

    if st.button("🎰 Spin for Your Birthday Treat", use_container_width=True):
        with st.spinner("Picking something sweet for Fizza..."):
            time.sleep(1)
        st.session_state.won_voucher = random.choice(vouchers)
        st.snow()

    if st.session_state.won_voucher:
        st.markdown(f"""
            <div class="voucher-ticket">
                <div style="font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase;">Fizakif Birthday Pass</div>
                <div style="font-size: 20px; font-weight: bold; margin: 10px 0;">{st.session_state.won_voucher}</div>
                <div style="font-size: 12px;">For Fizza • Valid Forever</div>
            </div>
        """, unsafe_allow_html=True)

        receipt_text = (
            f"====================================\n"
            f"       FIZAKIF BIRTHDAY PASS        \n"
            f"====================================\n"
            f"For    : Fizza\n"
            f"Date   : December 12\n"
            f"Treat  : {st.session_state.won_voucher}\n"
            f"Valid  : Forever (Claim anytime!)\n"
            f"====================================\n"
        )
        st.download_button(
            label="📥 Save Your Birthday Pass",
            data=receipt_text,
            file_name="Fizakif_Birthday_Pass.txt",
            mime="text/plain",
            use_container_width=True
        )

    st.divider()

    # --- SECTION 5: SECRET BIRTHDAY LETTER ---
    st.markdown("### 5. A Little Note Just For You 🔐")
    passcode = st.text_input("Type our special name to open your letter:", placeholder="Hint: Fizakif")

    if passcode.strip().lower() == "fizakif":
        st.markdown("""
            <div class="fizakif-card" style="text-align: left;">
                <h4 style="color: var(--text-sub) !important; margin-top: 0;">My dearest Fizza,</h4>
                <p style="color: var(--text-main) !important; line-height: 1.7;">
                    Happy Birthday to my favorite person and my wife-to-be! 💜✨<br><br>
                    Having you in my life makes everything happier, calmer, and so much brighter. 
                    Thank you for always being my peace, my biggest supporter, and my best friend. 
                    I cannot wait to celebrate today, and every single birthday after this, together as <b>Fizakif</b>.
                </p>
                <p style="color: var(--text-sub) !important; font-weight: bold; margin-bottom: 0;">
                    Always yours,<br>Fizakif 💜
                </p>
            </div>
        """, unsafe_allow_html=True)
    elif passcode != "":
        st.markdown("""
            <div class="magic-result">
                Almost! Just type <b>Fizakif</b> 😉
            </div>
        """, unsafe_allow_html=True)
