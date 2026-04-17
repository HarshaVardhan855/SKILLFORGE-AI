def load_css():
    return """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    /* ── ROOT & RESET ── */
    * { box-sizing: border-box; margin: 0; padding: 0; }

    html, body, .stApp {
        font-family: 'Inter', sans-serif;
        background: #08080f;
        color: #e2e8f0;
        min-height: 100vh;
    }

    /* Animated gradient background */
    .stApp {
        background:
            radial-gradient(ellipse at 20% 20%, rgba(99,102,241,0.15) 0%, transparent 50%),
            radial-gradient(ellipse at 80% 80%, rgba(139,92,246,0.12) 0%, transparent 50%),
            radial-gradient(ellipse at 50% 50%, rgba(16,16,28,1) 0%, #08080f 100%);
        background-attachment: fixed;
    }

    /* Hide default Streamlit chrome */
    #MainMenu, footer, header { visibility: hidden; }
    .stDeployButton { display: none; }
    .block-container { padding: 2rem 2rem 4rem; max-width: 1100px; }

    /* ── SCROLLBAR ── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #08080f; }
    ::-webkit-scrollbar-thumb { background: #6366f1; border-radius: 10px; }

    /* ── TYPOGRAPHY ── */
    h1, h2, h3, h4 { font-family: 'Space Grotesk', sans-serif; }

    /* ── GLASS CARD ── */
    .glass {
        background: rgba(255,255,255,0.04);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 20px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 8px 40px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.06);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .glass:hover {
        transform: translateY(-2px);
        box-shadow: 0 16px 48px rgba(99,102,241,0.2), inset 0 1px 0 rgba(255,255,255,0.08);
    }

    /* ── GRADIENT TEXT ── */
    .grad-text {
        background: linear-gradient(135deg, #818cf8 0%, #c084fc 50%, #fb7185 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    /* ── HERO SECTION ── */
    .hero {
        text-align: center;
        padding: 60px 20px 40px;
    }
    .hero h1 {
        font-size: 3.5rem;
        font-weight: 900;
        line-height: 1.1;
        margin-bottom: 16px;
        background: linear-gradient(135deg, #c7d2fe 0%, #a78bfa 40%, #f472b6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: #ffc0cb;
        background-clip: text;
    }
    .hero p {
        font-size: 1.2rem;
        color: #94a3b8;
        max-width: 560px;
        margin: 0 auto 40px;
        line-height: 1.7;
    }

    /* Animated typewriter cursor */
    .typewriter::after {
        content: '|';
        animation: blink 1s step-end infinite;
        color: #818cf8;
    }
    @keyframes blink { 50% { opacity: 0; } }

    /* ── BUTTONS ── */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
        color: white !important;
        border: none !important;
        border-radius: 14px !important;
        padding: 12px 28px !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        font-family: 'Inter', sans-serif !important;
        transition: all 0.25s ease !important;
        box-shadow: 0 4px 24px rgba(99,102,241,0.4) !important;
        letter-spacing: 0.3px !important;
        cursor: pointer !important;
    }
    .stButton > button:hover {
        transform: scale(1.04) translateY(-1px) !important;
        box-shadow: 0 8px 32px rgba(139,92,246,0.6) !important;
        background: linear-gradient(135deg, #818cf8, #a78bfa) !important;
    }
    .stButton > button:active { transform: scale(0.98) !important; }

    /* ── INPUTS ── */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(99,102,241,0.4) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.95rem !important;
        padding: 12px 16px !important;
        transition: border-color 0.2s !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #818cf8 !important;
        box-shadow: 0 0 0 3px rgba(99,102,241,0.2) !important;
        outline: none !important;
    }
    .stTextInput label, .stTextArea label, .stSelectbox label {
        color: #94a3b8 !important;
        font-size: 0.875rem !important;
        font-weight: 500 !important;
    }

    /* ── PROGRESS BAR ── */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #6366f1, #8b5cf6, #c084fc) !important;
        border-radius: 10px !important;
    }
    .stProgress > div > div { background: rgba(255,255,255,0.06) !important; border-radius: 10px !important; }

    /* ── SELECTBOX ── */
    .stSelectbox > div > div {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(99,102,241,0.4) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
    }

    /* ── SIDEBAR ── */
    [data-testid="stSidebar"] {
        background: rgba(8,8,15,0.95) !important;
        border-right: 1px solid rgba(255,255,255,0.06) !important;
    }
    [data-testid="stSidebar"] .stMarkdown { color: #94a3b8; }

    /* ── STATUS BADGES ── */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .badge-completed { background: rgba(52,211,153,0.15); color: #34d399; border: 1px solid rgba(52,211,153,0.3); }
    .badge-active    { background: rgba(99,102,241,0.2);  color: #818cf8; border: 1px solid rgba(99,102,241,0.4); animation: pulse-glow 2s ease-in-out infinite; }
    .badge-locked    { background: rgba(148,163,184,0.1); color: #64748b; border: 1px solid rgba(148,163,184,0.2); }

    @keyframes pulse-glow {
        0%, 100% { box-shadow: 0 0 0 0 rgba(99,102,241,0.4); }
        50%       { box-shadow: 0 0 0 6px rgba(99,102,241,0); }
    }

    /* ── XP BAR ── */
    .xp-bar-outer {
        background: rgba(255,255,255,0.06);
        border-radius: 10px;
        height: 10px;
        overflow: hidden;
        margin-top: 6px;
    }
    .xp-bar-inner {
        height: 100%;
        border-radius: 10px;
        background: linear-gradient(90deg, #6366f1, #c084fc);
        transition: width 0.8s cubic-bezier(0.4,0,0.2,1);
    }

    /* ── STAT CARD ── */
    .stat-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        transition: all 0.2s;
    }
    .stat-card:hover { border-color: rgba(99,102,241,0.4); transform: translateY(-2px); }
    .stat-card .stat-value { font-size: 2rem; font-weight: 800; font-family: 'Space Grotesk', sans-serif; }
    .stat-card .stat-label { font-size: 0.8rem; color: #64748b; margin-top: 4px; text-transform: uppercase; letter-spacing: 0.8px; }

    /* ── TASK QUEST CARD ── */
    .quest-card {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 16px;
        padding: 20px 24px;
        margin-bottom: 14px;
        display: flex;
        align-items: center;
        gap: 16px;
        transition: all 0.25s ease;
        position: relative;
        overflow: hidden;
    }
    .quest-card::before {
        content: '';
        position: absolute; left: 0; top: 0; bottom: 0;
        width: 3px;
        border-radius: 3px 0 0 3px;
    }
    .quest-card.completed::before { background: #34d399; }
    .quest-card.active::before    { background: linear-gradient(180deg, #6366f1, #c084fc); }
    .quest-card.locked::before    { background: #334155; }
    .quest-card.active { border-color: rgba(99,102,241,0.25); background: rgba(99,102,241,0.06); }
    .quest-card.completed { opacity: 0.75; }
    .quest-card.locked    { opacity: 0.5; }
    .quest-icon { font-size: 1.6rem; min-width: 40px; text-align: center; }
    .quest-body { flex: 1; }
    .quest-title { font-weight: 700; font-size: 1rem; margin-bottom: 4px; }
    .quest-desc  { font-size: 0.82rem; color: #64748b; }
    .quest-xp    { font-size: 0.85rem; font-weight: 700; color: #c084fc; white-space: nowrap; }

    /* ── CHAT BUBBLES ── */
    .chat-user {
        display: flex;
        justify-content: flex-end;
        margin-bottom: 14px;
    }
    .chat-user .bubble {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white;
        border-radius: 18px 18px 4px 18px;
        padding: 12px 18px;
        max-width: 75%;
        font-size: 0.93rem;
        line-height: 1.6;
        box-shadow: 0 4px 16px rgba(99,102,241,0.3);
    }
    .chat-mentor {
        display: flex;
        justify-content: flex-start;
        margin-bottom: 14px;
        gap: 10px;
        align-items: flex-end;
    }
    .chat-mentor .avatar {
        width: 36px; height: 36px;
        background: linear-gradient(135deg, #1e1b4b, #312e81);
        border: 1px solid rgba(99,102,241,0.4);
        border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.1rem;
        flex-shrink: 0;
    }
    .chat-mentor .bubble {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.1);
        color: #e2e8f0;
        border-radius: 18px 18px 18px 4px;
        padding: 12px 18px;
        max-width: 78%;
        font-size: 0.93rem;
        line-height: 1.6;
    }

    /* ── DIVIDER ── */
    .sf-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(99,102,241,0.3), transparent);
        margin: 24px 0;
    }

    /* ── FEEDBACK CARD ── */
    .fb-card {
        border-radius: 14px;
        padding: 16px 20px;
        margin-bottom: 12px;
        display: flex;
        gap: 14px;
        align-items: flex-start;
    }
    .fb-card.good    { background: rgba(52,211,153,0.08);  border: 1px solid rgba(52,211,153,0.2); }
    .fb-card.warn    { background: rgba(251,191,36,0.08);  border: 1px solid rgba(251,191,36,0.2); }
    .fb-card.suggest { background: rgba(99,102,241,0.08);  border: 1px solid rgba(99,102,241,0.2); }
    .fb-card .fb-icon { font-size: 1.3rem; margin-top: 1px; }
    .fb-card .fb-title { font-weight: 700; font-size: 0.88rem; margin-bottom: 4px; }
    .fb-card.good    .fb-title { color: #34d399; }
    .fb-card.warn    .fb-title { color: #fbbf24; }
    .fb-card.suggest .fb-title { color: #818cf8; }
    .fb-card .fb-text { font-size: 0.88rem; color: #94a3b8; line-height: 1.5; }

    /* ── LEVEL BADGE ── */
    .level-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: linear-gradient(135deg, #1e1b4b, #2e1065);
        border: 1px solid rgba(129,140,248,0.3);
        border-radius: 50px;
        padding: 6px 16px;
        font-size: 0.9rem;
        font-weight: 700;
        color: #a78bfa;
    }

    /* ── STREAK WIDGET ── */
    .streak {
        display: flex;
        align-items: center;
        gap: 6px;
        font-size: 0.9rem;
        font-weight: 700;
        color: #fb923c;
    }
    .streak-flame { font-size: 1.2rem; animation: flame 1.5s ease-in-out infinite alternate; }
    @keyframes flame {
        from { transform: scale(1) rotate(-3deg); }
        to   { transform: scale(1.15) rotate(3deg); }
    }

    /* ── MENTOR MODE SELECTOR ── */
    .mode-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 8px 16px;
        border-radius: 50px;
        font-size: 0.85rem;
        font-weight: 600;
        cursor: pointer;
        border: 1px solid rgba(255,255,255,0.1);
        background: rgba(255,255,255,0.04);
        color: #94a3b8;
        transition: all 0.2s;
        margin-right: 8px;
    }

    /* ── AUTH PAGE SPECIALS ── */
    .logo-container {
        display: flex;
        justify-content: center;
        margin-bottom: -10px;
        animation: float 4s ease-in-out infinite;
    }
    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-15px); }
    }
    
    .auth-card {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(99,102,241,0.2);
        padding: 40px;
        border-radius: 28px;
        box-shadow: 0 0 40px rgba(0,0,0,0.4), 0 0 20px rgba(99,102,241,0.05);
        backdrop-filter: blur(15px);
        transition: all 0.3s ease;
    }
    .auth-card:hover {
        border-color: rgba(99,102,241,0.5);
        box-shadow: 0 0 50px rgba(99,102,241,0.1);
    }

    .login-background {
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        z-index: -1;
        background: radial-gradient(circle at 50% 50%, rgba(99,102,241,0.05) 0%, transparent 70%);
        animation: pulse-bg 8s infinite alternate;
    }
    @keyframes pulse-bg {
        from { opacity: 0.3; }
        to { opacity: 1; }
    }

    /* ── RESPONSIVE ── */
    @media (max-width: 768px) {
        .hero h1 { font-size: 2.2rem; }
        .block-container { padding: 1rem; }
    }

    /* Spinner color */
    .stSpinner > div { border-top-color: #8b5cf6 !important; }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(255,255,255,0.03) !important;
        border-radius: 12px !important;
        padding: 4px !important;
        gap: 4px !important;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px !important;
        color: #64748b !important;
        font-weight: 600 !important;
        padding: 8px 20px !important;
        transition: all 0.2s !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
        color: white !important;
    }

    </style>
    """
