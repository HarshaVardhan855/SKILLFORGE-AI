import streamlit as st

# ── PAGE CONFIG (MUST BE ABSOLUTELY FIRST) ──────────────────────────────────
st.set_page_config(
    page_title="SkillForge AI Pro — Cloud Sync Enabled",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

import time
import json
from styles import load_css
from ai_engine import generate_learning_plan, mentor_chat, evaluate_code, get_active_provider
from databasedb import SkillForgeDB

# ── INITIALIZE DATABASE ──────────────────────────────────────────────────────
db = SkillForgeDB()

st.markdown(load_css(), unsafe_allow_html=True)

# ── SESSION STATE DEFAULTS ───────────────────────────────────────────────────
# We add 'username' to the defaults.
defaults = {
    "username":      None,
    "page":          "home",
    "skill":         "",
    "plan":          None,
    "tasks":         [],
    "xp":            0,
    "level":         1,
    "streak":        0,
    "chat_history":  [],
    "mentor_mode":   "Friendly Coach",
    "evaluation":    None,
    "active_task":   0,
    "db_synced":     True
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ── DATABASE HELPERS ─────────────────────────────────────────────────────────

def sync_all():
    """Sync all current state to Supabase."""
    if not st.session_state.username or not db.is_configured():
        return
    
    # Sync Profile
    db.sync_profile({
        "username": st.session_state.username,
        "xp": st.session_state.xp,
        "level": st.session_state.level,
        "streak": st.session_state.streak
    })
    
    # Sync Plan (if exists)
    if st.session_state.plan:
        # Note: In a production app, we might check if it's already saved
        pass
    
    # Sync Chat
    if st.session_state.chat_history:
        db.save_chat(st.session_state.username, st.session_state.skill, st.session_state.chat_history)
    
    st.session_state.db_synced = True


def load_from_db(username: str):
    """Load existing user data from Supabase."""
    with st.spinner("☁️ Syncing your profile..."):
        profile = db.load_profile(username)
        if profile:
            st.session_state.xp = profile.get("xp", 0)
            st.session_state.level = profile.get("level", 1)
            st.session_state.streak = profile.get("streak", 0)
        
        # Load active quest
        active_quest = db.load_active_plan(username)
        if active_quest:
            st.session_state.skill = active_quest.get("skill_name", "")
            st.session_state.plan = active_quest.get("plan_data", {})
            st.session_state.tasks = st.session_state.plan.get("tasks", [])
            
            # Load chat for this skill
            st.session_state.chat_history = db.load_chat(username, st.session_state.skill)


# ── HELPERS ──────────────────────────────────────────────────────────────────

def xp_for_level(lvl: int) -> int:
    return lvl * 300


def add_xp(amount: int):
    st.session_state.xp += amount
    needed = xp_for_level(st.session_state.level)
    while st.session_state.xp >= needed:
        st.session_state.xp -= needed
        st.session_state.level += 1
        needed = xp_for_level(st.session_state.level)
    st.session_state.db_synced = False
    sync_all()


def nav(page: str):
    st.session_state.page = page
    st.rerun()


# ── AUTHENTICATION / USERNAME ────────────────────────────────────────────────

def render_auth_screen():
    # Particles/Cyber Background effect (via CSS class in styles.py)
    st.markdown('<div class="login-background"></div>', unsafe_allow_html=True)
    
    st.markdown("<div style='height:12vh;'></div>", unsafe_allow_html=True)
    col_l, col_c, col_r = st.columns([1, 1.4, 1])
    
    with col_c:
        # Centered Logo with specialized floating animation
        st.markdown('<div class="logo-container">', unsafe_allow_html=True)
        try:
            # Prioritize the high-def SVG logo, then fallback to PNG
            import os
            logo_path = None
            for p in ["logo.svg", "logo.png", "skillforge_pro_logo.png"]:
                if os.path.exists(p):
                    logo_path = p
                    break
            
            if logo_path:
                st.image(logo_path, width=200)
            else:
                st.markdown("<div style='font-size:5rem; animation: float 3s ease-in-out infinite;'>🛡️</div>", unsafe_allow_html=True)
        except:
            st.markdown("<div style='font-size:5rem; animation: float 3s ease-in-out infinite;'>🛡️</div>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("""
            <div style='text-align:center; margin-top:20px;'>
                <h1 class='grad-text' style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>SkillForge AI</h1>
                <p style='color:#94a3b8; font-size:1.1rem; letter-spacing:1px; text-transform:uppercase;'>The Future of Learning</p>
            </div>
            <div style='height:40px;'></div>
        """, unsafe_allow_html=True)
        
        # Professional Login Form
        with st.container():
            st.markdown('<div class="auth-card">', unsafe_allow_html=True)
            username = st.text_input("Username", placeholder="Enter your handle...", label_visibility="collapsed")
            st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)
            if st.button("🚀 ENTER THE FORGE", use_container_width=True):
                if username.strip():
                    st.session_state.username = username.strip()
                    load_from_db(st.session_state.username)
                    st.rerun()
                else:
                    st.warning("Please enter a username!")
            st.markdown('</div>', unsafe_allow_html=True)
        
        if not db.is_configured():
            st.markdown("""
                <div style='margin-top:30px; text-align:center; color:#475569; font-size:0.85rem;'>
                    ⚠️ Offline Mode: Data will not be synced to Supabase Cloud.
                </div>
            """, unsafe_allow_html=True)


# ── SIDEBAR NAV ──────────────────────────────────────────────────────────────

def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='text-align:center; padding: 20px 0 10px;'>
            <div style='font-size:2rem;'>⚡</div>
            <div style='font-family:"Space Grotesk",sans-serif; font-weight:800; font-size:1.3rem;
                        background:linear-gradient(135deg,#818cf8,#c084fc);
                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;'>
                SkillForge Pro
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Sync Indicator
        sync_icon = "🟢" if st.session_state.db_synced else "🟠"
        sync_text = "Synced to Cloud" if st.session_state.db_synced else "Unsaved Changes"
        st.markdown(f"""
        <div style='text-align:center; font-size:0.75rem; color:#64748b; margin-bottom:15px;'>
            {sync_icon} {sync_text}<br>
            User: <b>{st.session_state.username}</b>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        lvl = st.session_state.level
        xp  = st.session_state.xp
        needed = xp_for_level(lvl)
        pct = xp / needed

        st.markdown(f"""
        <div style='padding: 0 8px;'>
            <div style='display:flex; justify-content:space-between; margin-bottom:6px;'>
                <div class='level-badge'>⚡ Level {lvl}</div>
                <div class='streak'><span class='streak-flame'>🔥</span>{st.session_state.streak}</div>
            </div>
            <div style='font-size:0.75rem; color:#64748b; margin-bottom:4px;'>XP: {xp} / {needed}</div>
            <div class='xp-bar-outer'>
                <div class='xp-bar-inner' style='width:{int(pct*100)}%;'></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)

        pages = [
            ("🏠", "Home",       "home"),
            ("📊", "Dashboard",  "dashboard"),
            ("✅", "Quests",     "tasks"),
            ("🧭", "Mentor",     "mentor"),
            ("📈", "Evaluate",   "evaluate"),
        ]
        for icon, label, page_id in pages:
            active = st.session_state.page == page_id
            btn_style = "background:rgba(99,102,241,0.2);border:1px solid rgba(99,102,241,0.4);" if active else ""
            if st.button(f"{icon}  {label}", key=f"nav_{page_id}", use_container_width=True):
                nav(page_id)

        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.username = None
            st.rerun()


# ── PAGES (Inherited & Modified) ─────────────────────────────────────────────

def page_home():
    st.markdown("""
    <div class='hero'>
        <div style='display:inline-block; padding:8px 20px; border-radius:50px;
                    background:rgba(99,102,241,0.1); border:1px solid rgba(99,102,241,0.3);
                    font-size:0.85rem; color:#818cf8; font-weight:600; margin-bottom:24px;'>
            ⚡ AI-Powered Skill Acceleration
        </div>
        <h1>Level Up Your Skills<br>With Cloud Persistence</h1>
        <p>Forge your skill quest map. Your progress is now saved to Supabase.</p>
    </div>
    """, unsafe_allow_html=True) 

    col_l, col_c, col_r = st.columns([1, 2.5, 1])
    with col_c:
        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.markdown("### 🎯 What skill do you want to forge?")
        skill = st.text_input("Skill", placeholder="e.g. GPT-4 API, React Native, Rust...", label_visibility="collapsed", key="home_skill_input")
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔥 Forge My Skill", use_container_width=True):
            if skill.strip():
                _start_forge(skill.strip())
            else:
                st.warning("Enter a skill!")
        st.markdown('</div>', unsafe_allow_html=True)


def _start_forge(skill: str):
    st.session_state.skill = skill
    with st.spinner("🔥 Forging your personal skill quest..."):
        plan = generate_learning_plan(skill)
    st.session_state.plan  = plan
    st.session_state.tasks = plan.get("tasks", [])
    st.session_state.chat_history = []
    
    # Save to Database
    db.save_plan(st.session_state.username, skill, plan)
    st.session_state.db_synced = True
    nav("dashboard")


def page_dashboard():
    if not st.session_state.plan:
        st.warning("No skill loaded.")
        if st.button("Go Home"): nav("home")
        return

    plan  = st.session_state.plan
    tasks = st.session_state.tasks

    st.markdown(f"""
    <div style='margin-bottom:8px;'>
        <div style='font-size:0.85rem; color:#64748b; text-transform:uppercase; letter-spacing:1px; margin-bottom:8px;'>Your Quest</div>
        <h2 style='font-size:2rem; font-weight:800; margin-bottom:8px;'>{plan.get("project_title","Your Project")}</h2>
        <div style='color:#94a3b8; font-size:0.95rem;'>{plan.get("goal","")}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sf-divider"></div>', unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)
    stats = [
        (f"Level {st.session_state.level}", "CURRENT LEVEL", "⚡", "#818cf8"),
        (f"{st.session_state.xp}", "TOTAL XP", "💎", "#c084fc"),
        (f"{sum(1 for t in tasks if t['status'] == 'completed')}/{len(tasks)}", "QUESTS DONE", "✅", "#34d399"),
        (f"{st.session_state.streak}", "DAY STREAK", "🔥", "#fb923c"),
    ]
    for col, (val, lbl, icon, color) in zip([s1, s2, s3, s4], stats):
        with col:
            st.markdown(f"""
            <div class='stat-card'>
                <div style='font-size:1.5rem;'>{icon}</div>
                <div class='stat-value' style='color:{color};'>{val}</div>
                <div class='stat-label'>{lbl}</div>
            </div>
            """, unsafe_allow_html=True)


def page_tasks():
    st.markdown("## ⚔️ Quest Board")
    tasks = st.session_state.tasks
    if not tasks:
        st.warning("No quests yet.")
        return

    for i, t in enumerate(tasks):
        status = t["status"]
        css_class = {"completed": "completed", "active": "active", "locked": "locked"}.get(status, "locked")
        
        st.markdown(f"""
        <div class='quest-card {css_class}'>
            <div class='quest-icon'>{t.get("icon","🎯")}</div>
            <div class='quest-body'>
                <div class='quest-title'>{t["title"]}</div>
                <div class='quest-desc'>{t["description"]}</div>
            </div>
            <div style='text-align:right;'>
                <span class='quest-xp'>+{t["xp"]} XP</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if status == "active":
            if st.button(f"✅ Mark Complete", key=f"comp_{t['id']}", use_container_width=True):
                _complete_task(t["id"])
                st.rerun()


def _complete_task(task_id: int):
    tasks = st.session_state.tasks
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task and task["status"] == "active":
        task["status"] = "completed"
        add_xp(task["xp"])
        # Unlock next locked task
        for t in tasks:
            if t["status"] == "locked":
                t["status"] = "active"
                break
        st.session_state.tasks = tasks
        # Sync updated quest list to DB
        db.save_plan(st.session_state.username, st.session_state.skill, st.session_state.plan)
        st.session_state.db_synced = True
        st.toast(f"🎉 Quest complete! Progress synced to cloud.", icon="☁️")


def page_mentor():
    skill = st.session_state.skill or "your skill"
    st.markdown(f"## 🧭 AI Mentor — {skill}")
    
    # Mode selector
    mode = st.selectbox("🎭 Mentor personality", ["Friendly Coach", "Strict Mentor", "Debug Expert"], 
                        index=["Friendly Coach", "Strict Mentor", "Debug Expert"].index(st.session_state.mentor_mode))
    st.session_state.mentor_mode = mode

    # Chat UI
    st.markdown('<div class="glass" style="max-height:400px; overflow-y:auto; padding:20px;">', unsafe_allow_html=True)
    history = st.session_state.chat_history
    if not history:
        st.info("Start a conversation with your mentor!")
    for msg in history:
        role_class = "chat-mentor" if msg["role"] == "assistant" else "chat-user"
        st.markdown(f"<div class='{role_class}'><div class='bubble'>{msg['content']}</div></div>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    user_msg = st.text_input("Your message", key="chat_input", placeholder="Ask a question...")
    if st.button("Send 🚀") and user_msg.strip():
        _send_chat(user_msg.strip())


def _send_chat(msg: str):
    history = st.session_state.chat_history
    history.append({"role": "user", "content": msg})
    with st.spinner("🧭 Mentor is thinking..."):
        reply = mentor_chat(st.session_state.skill, history[:-1], msg, st.session_state.mentor_mode)
    history.append({"role": "assistant", "content": reply})
    st.session_state.chat_history = history
    
    # Sync Chat to DB
    db.save_chat(st.session_state.username, st.session_state.skill, history)
    st.session_state.db_synced = True
    st.rerun()


def page_evaluate():
    st.markdown("## 📈 Code Evaluation")
    tasks = st.session_state.tasks
    active_tasks = [t for t in tasks if t["status"] in ("active", "completed")]
    
    col_l, col_r = st.columns(2)
    with col_l:
        st.markdown("#### Submit Your Work")
        task_titles = [t["title"] for t in active_tasks] if active_tasks else ["General"]
        selected_task = st.selectbox("Select Task", task_titles)
        code = st.text_area("Paste code here", height=200)
        if st.button("🔍 Evaluate") and code.strip():
            with st.spinner("🤖 Analyzing..."):
                result = evaluate_code(st.session_state.skill, selected_task, code)
            st.session_state.evaluation = result
            add_xp(result.get("xp_earned", 50))
            st.rerun()

    with col_r:
        if st.session_state.evaluation:
            res = st.session_state.evaluation
            st.success(f"Score: {res.get('score', 0)}/100")
            st.write(res.get("overall", ""))
        else:
            st.info("Submit code to see evaluation.")


# ── ROUTER ──────────────────────────────────────────────────────────────────

if not st.session_state.username:
    render_auth_screen()
else:
    render_sidebar()
    page = st.session_state.page
    
    if page == "home": page_home()
    elif page == "dashboard": page_dashboard()
    elif page == "tasks": page_tasks()
    elif page == "mentor": page_mentor()
    elif page == "evaluate": page_evaluate()
    else: page_home()
