"""
SkillForge AI — Main Application
Premium gamified learning experience built on Streamlit
"""
import streamlit as st
import time
import json
from styles import load_css
from ai_engine import generate_learning_plan, mentor_chat, evaluate_code, get_active_provider

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SkillForge AI — Level Up Your Skills",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(load_css(), unsafe_allow_html=True)

# ── SESSION STATE DEFAULTS ───────────────────────────────────────────────────
defaults = {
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
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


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


def nav(page: str):
    st.session_state.page = page
    st.rerun()


def task_icon(status: str) -> str:
    return {"completed": "✅", "active": "▶️", "locked": "🔒"}.get(status, "❓")


def progress_percent() -> float:
    tasks = st.session_state.tasks
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t["status"] == "completed")
    return done / len(tasks)


# ── SIDEBAR NAV ──────────────────────────────────────────────────────────────

def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='text-align:center; padding: 20px 0 10px;'>
            <div style='font-size:2rem;'>⚡</div>
            <div style='font-family:"Space Grotesk",sans-serif; font-weight:800; font-size:1.3rem;
                        background:linear-gradient(135deg,#818cf8,#c084fc);
                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;'>
                SkillForge
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        # XP display
        lvl = st.session_state.level
        xp  = st.session_state.xp
        needed = xp_for_level(lvl)
        pct = xp / needed

        st.markdown(f"""
        <div style='padding: 0 8px;'>
            <div style='display:flex; justify-content:space-between; margin-bottom:6px;'>
                <div class='level-badge'>⚡ Level {lvl}</div>
                <div class='streak'><span class='streak-flame'>🔥</span>{st.session_state.streak} day streak</div>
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

        st.markdown("<br>", unsafe_allow_html=True)
        if st.session_state.skill:
            st.markdown(f"""
            <div style='font-size:0.75rem; color:#475569; padding: 0 8px;'>
                🎯 Current skill:<br>
                <span style='color:#818cf8; font-weight:600;'>{st.session_state.skill[:40]}</span>
            </div>
            """, unsafe_allow_html=True)

        # ── AI Provider indicator ──
        st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)
        provider = get_active_provider()
        st.markdown(f"""
        <div style='
            margin: 0 4px;
            padding: 10px 14px;
            border-radius: 12px;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.07);
            font-size: 0.75rem;
            color: #64748b;
            line-height: 1.6;
        '>
            <div style='font-size:0.7rem; text-transform:uppercase; letter-spacing:0.8px; margin-bottom:4px; color:#475569;'>AI Engine</div>
            <div style='font-weight:600; color:#94a3b8;'>{provider}</div>
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: HOME
# ══════════════════════════════════════════════════════════════════════════════

def page_home():
    st.markdown("""
    <div class='hero'>
        <div style='display:inline-block; padding:8px 20px; border-radius:50px;
                    background:rgba(99,102,241,0.1); border:1px solid rgba(99,102,241,0.3);
                    font-size:0.85rem; color:#818cf8; font-weight:600; margin-bottom:24px;'>
            ⚡ AI-Powered Skill Acceleration
        </div>
        <h1>Level Up Your Skills<br>Like a Game</h1>
        <p>Enter any skill. SkillForge AI builds you a personalized quest map,<br>
        AI mentor, and XP system — so learning feels like playing.</p>
    </div>
    """, unsafe_allow_html=True) 

    # ── Input card ──
    col_l, col_c, col_r = st.columns([1, 2.5, 1])
    with col_c:
        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.markdown("### 🎯 What skill do you want to forge?")
        skill = st.text_input(
            "Skill",
            placeholder="e.g. Learn React in 10 days, Master Python Data Science, Build a REST API...",
            label_visibility="collapsed",
            key="home_skill_input",
        )

        st.markdown("<br>", unsafe_allow_html=True)

        col_btn, col_demo = st.columns([3, 2])
        with col_btn:
            forge_btn = st.button("🔥 Forge My Skill", use_container_width=True, key="forge_btn")
        with col_demo:
            demo_btn = st.button("▶ Try a Demo", use_container_width=True, key="demo_btn")

        st.markdown('</div>', unsafe_allow_html=True)

        if forge_btn and skill.strip():
            _start_forge(skill.strip())
        elif forge_btn and not skill.strip():
            st.warning("Please enter a skill first! 👆")
        if demo_btn:
            _start_forge("Learn React.js — Build a Todo App in 10 days")

    # ── Feature highlights ──
    st.markdown("<br>", unsafe_allow_html=True)
    f1, f2, f3, f4 = st.columns(4)
    features = [
        ("🗺️", "Quest Map",    "Structured missions, not boring tutorials"),
        ("🧭", "AI Mentor",    "3 personality modes: Coach, Strict, Debug"),
        ("⚡", "XP & Levels",  "Earn XP, level up, track your streak"),
        ("📈", "Code Review",  "Real-time AI feedback on your code"),
    ]
    for col, (icon, title, desc) in zip([f1, f2, f3, f4], features):
        with col:
            st.markdown(f"""
            <div class='stat-card'>
                <div style='font-size:2rem; margin-bottom:10px;'>{icon}</div>
                <div style='font-weight:700; font-size:0.95rem; margin-bottom:6px;'>{title}</div>
                <div style='font-size:0.8rem; color:#64748b; line-height:1.5;'>{desc}</div>
            </div>
            """, unsafe_allow_html=True)


def _start_forge(skill: str):
    st.session_state.skill = skill
    with st.spinner("🔥 Forging your personal skill quest..."):
        plan = generate_learning_plan(skill)
    st.session_state.plan  = plan
    st.session_state.tasks = plan.get("tasks", [])
    st.session_state.xp    = 0
    st.session_state.level = 1
    st.session_state.chat_history = []
    nav("dashboard")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════

def page_dashboard():
    if not st.session_state.plan:
        st.warning("No skill loaded. Go to Home first!")
        if st.button("← Go Home"):
            nav("home")
        return

    plan  = st.session_state.plan
    tasks = st.session_state.tasks

    # Header
    st.markdown(f"""
    <div style='margin-bottom:8px;'>
        <div style='font-size:0.85rem; color:#64748b; text-transform:uppercase; letter-spacing:1px; margin-bottom:8px;'>Your Quest</div>
        <h2 style='font-size:2rem; font-weight:800; margin-bottom:8px;'>{plan.get("project_title","Your Project")}</h2>
        <div style='color:#94a3b8; font-size:0.95rem;'>{plan.get("goal","")}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sf-divider"></div>', unsafe_allow_html=True)

    # ── Stats row ──
    done  = sum(1 for t in tasks if t["status"] == "completed")
    total = len(tasks)
    total_xp = sum(t["xp"] for t in tasks if t["status"] == "completed")
    pct = progress_percent()

    s1, s2, s3, s4 = st.columns(4)
    stats = [
        (f"Level {st.session_state.level}", "CURRENT LEVEL", "⚡", "#818cf8"),
        (f"{st.session_state.xp}", "TOTAL XP", "💎", "#c084fc"),
        (f"{done}/{total}", "QUESTS DONE", "✅", "#34d399"),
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

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Progress ──
    col_prog, col_miles = st.columns([1.4, 1])

    with col_prog:
        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.markdown(f"#### 📊 Overall Progress — {int(pct*100)}%")
        st.progress(pct)
        st.markdown(f"<div style='color:#64748b; font-size:0.85rem; margin-top:8px;'>{done} of {total} missions completed · {plan.get('duration_days',14)} day plan</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Mini task list
        for t in tasks[:4]:
            icon_map = {"completed": "✅", "active": "🔵", "locked": "⚪"}
            st.markdown(f"""
            <div style='display:flex; align-items:center; gap:10px; padding:8px 0;
                        border-bottom:1px solid rgba(255,255,255,0.05);'>
                <span>{icon_map.get(t["status"],"⚪")}</span>
                <span style='font-size:0.88rem; flex:1;'>{t["title"]}</span>
                <span style='font-size:0.8rem; color:#c084fc; font-weight:700;'>+{t["xp"]}XP</span>
            </div>
            """, unsafe_allow_html=True)
        if total > 4:
            st.markdown(f"<div style='font-size:0.8rem; color:#475569; margin-top:8px;'>+ {total-4} more quests →</div>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_miles:
        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.markdown("#### 🏁 Milestones")
        milestones = plan.get("milestones", [])
        for i, m in enumerate(milestones):
            m_pct = min(1.0, pct * 3 - i) if pct * 3 > i else 0
            m_pct = max(0, min(1, m_pct))
            color = "#34d399" if m_pct >= 1 else ("#818cf8" if m_pct > 0 else "#1e293b")
            st.markdown(f"""
            <div style='margin-bottom:16px;'>
                <div style='display:flex; justify-content:space-between; margin-bottom:5px;'>
                    <span style='font-size:0.88rem; font-weight:600;'>{'✅' if m_pct>=1 else '🔵'} {m["title"]}</span>
                    <span style='font-size:0.78rem; color:#64748b;'>{m.get("day_range","")}</span>
                </div>
                <div style='font-size:0.78rem; color:#64748b; margin-bottom:6px;'>{m["description"]}</div>
                <div class='xp-bar-outer'>
                    <div class='xp-bar-inner' style='width:{int(m_pct*100)}%; background:{"#34d399" if m_pct>=1 else "linear-gradient(90deg,#6366f1,#c084fc)"};'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Quick nav ──
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("✅ View All Quests", use_container_width=True, key="dash_quests"):
            nav("tasks")
    with c2:
        if st.button("🧭 Open Mentor Chat", use_container_width=True, key="dash_mentor"):
            nav("mentor")
    with c3:
        if st.button("📈 Evaluate My Code", use_container_width=True, key="dash_eval"):
            nav("evaluate")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: TASKS / QUESTS
# ══════════════════════════════════════════════════════════════════════════════

def page_tasks():
    tasks = st.session_state.tasks
    if not tasks:
        st.warning("No quests yet — generate a skill plan first!")
        if st.button("← Go Home"):
            nav("home")
        return

    st.markdown("""
    <h2 style='margin-bottom:4px;'>⚔️ Quest Board</h2>
    <p style='color:#64748b; margin-bottom:24px;'>Complete missions to earn XP and unlock the next challenge.</p>
    """, unsafe_allow_html=True)

    # Filter tabs
    tab_all, tab_active, tab_done = st.tabs(["🗺️ All Quests", "▶️ Active", "✅ Completed"])

    def render_tasks(filtered, tab_prefix=""):
        for i, t in enumerate(filtered):
            status = t["status"]
            css_class = {"completed": "completed", "active": "active", "locked": "locked"}.get(status, "locked")
            badge_class = {"completed": "badge-completed", "active": "badge-active", "locked": "badge-locked"}.get(status, "badge-locked")
            badge_label = {"completed": "✅ Completed", "active": "▶ Active", "locked": "🔒 Locked"}.get(status, "🔒 Locked")

            st.markdown(f"""
            <div class='quest-card {css_class}'>
                <div class='quest-icon'>{t.get("icon","🎯")}</div>
                <div class='quest-body'>
                    <div style='font-size:0.75rem; color:#6366f1; font-weight:600; margin-bottom:4px; text-transform:uppercase; letter-spacing:0.5px;'>
                        {t.get("mission", f"Mission {t['id']}")}
                    </div>
                    <div class='quest-title'>{t["title"]}</div>
                    <div class='quest-desc'>{t["description"]}</div>
                </div>
                <div style='display:flex; flex-direction:column; align-items:flex-end; gap:8px;'>
                    <span class='badge {badge_class}'>{badge_label}</span>
                    <span class='quest-xp'>+{t["xp"]} XP</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Complete button for active tasks — key is unique per tab via tab_prefix
            if status == "active":
                btn_key = f"complete_{tab_prefix}_{t['id']}"
                if st.button(f"✅ Mark Complete — +{t['xp']} XP", key=btn_key, use_container_width=False):
                    _complete_task(t["id"])
                    st.rerun()

    with tab_all:
        render_tasks(tasks, tab_prefix="all")

    with tab_active:
        active_tasks = [t for t in tasks if t["status"] == "active"]
        if active_tasks:
            render_tasks(active_tasks, tab_prefix="active")
        else:
            st.markdown("<div class='glass' style='text-align:center; color:#64748b;'>No active quests right now.</div>", unsafe_allow_html=True)

    with tab_done:
        done_tasks = [t for t in tasks if t["status"] == "completed"]
        if done_tasks:
            render_tasks(done_tasks, tab_prefix="done")
        else:
            st.markdown("<div class='glass' style='text-align:center; color:#64748b;'>Complete your first quest to see it here!</div>", unsafe_allow_html=True)


def _complete_task(task_id: int):
    """Complete a task by its id (not list index) — avoids index drift across tabs."""
    tasks = st.session_state.tasks
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task is None or task["status"] != "active":
        return
    xp_gain = task["xp"]
    task["status"] = "completed"
    add_xp(xp_gain)
    # Unlock the next locked task
    for t in tasks:
        if t["status"] == "locked":
            t["status"] = "active"
            break
    st.session_state.tasks = tasks
    st.toast(f"🎉 Quest complete! +{xp_gain} XP earned!", icon="⚡")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: MENTOR CHAT
# ══════════════════════════════════════════════════════════════════════════════

def page_mentor():
    skill = st.session_state.skill or "your skill"

    st.markdown("""
    <h2 style='margin-bottom:4px;'>🧭 AI Mentor</h2>
    <p style='color:#64748b; margin-bottom:20px;'>Ask for hints, get unstuck, and explore concepts — your AI mentor adapts to your style.</p>
    """, unsafe_allow_html=True)

    # ── Mode selector ──
    col_mode, col_spacer = st.columns([2, 3])
    with col_mode:
        mode = st.selectbox(
            "🎭 Mentor personality",
            ["Friendly Coach", "Strict Mentor", "Debug Expert"],
            index=["Friendly Coach", "Strict Mentor", "Debug Expert"].index(st.session_state.mentor_mode),
            key="mode_select"
        )
        st.session_state.mentor_mode = mode

    mode_desc = {
        "Friendly Coach": "Warm, encouraging, emoji-friendly 😊",
        "Strict Mentor":  "Direct, rigorous, no-nonsense 🎯",
        "Debug Expert":   "Technical, precise, code-focused 🔍",
    }
    st.markdown(f"<div style='font-size:0.82rem; color:#6366f1; margin-bottom:20px;'>Mode: {mode_desc.get(mode,'')}</div>", unsafe_allow_html=True)

    # ── Chat history ──
    st.markdown('<div class="glass" style="max-height:420px; overflow-y:auto; padding: 20px;">', unsafe_allow_html=True)

    history = st.session_state.chat_history
    if not history:
        st.markdown(f"""
        <div class='chat-mentor'>
            <div class='avatar'>🧭</div>
            <div class='bubble'>
                Hey! I'm your AI mentor for <strong>{skill}</strong>. 
                Ask me anything — hints, concept explanations, debugging help. I'm here to guide, not give away the answer! 💪
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        for msg in history:
            if msg["role"] == "user":
                st.markdown(f"""
                <div class='chat-user'>
                    <div class='bubble'>{msg["content"]}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class='chat-mentor'>
                    <div class='avatar'>🧭</div>
                    <div class='bubble'>{msg["content"]}</div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # ── Input ──
    st.markdown("<br>", unsafe_allow_html=True)
    c_inp, c_btn = st.columns([4, 1])
    with c_inp:
        user_msg = st.text_input("Your message", placeholder="Ask for a hint, explain a concept, or describe what you're stuck on...", label_visibility="collapsed", key="chat_input")
    with c_btn:
        send_btn = st.button("Send 🚀", key="send_chat", use_container_width=True)

    # Quick hints
    st.markdown("<div style='margin-top:10px; display:flex; gap:8px; flex-wrap:wrap;'>", unsafe_allow_html=True)
    quick = ["💡 Give me a hint", "🤔 I'm stuck", "📚 Explain simply", "🐛 Help me debug"]
    qcols = st.columns(len(quick))
    for col, q in zip(qcols, quick):
        with col:
            if st.button(q, key=f"quick_{q}", use_container_width=True):
                _send_chat(q)

    if send_btn and user_msg.strip():
        _send_chat(user_msg.strip())


def _send_chat(msg: str):
    history = st.session_state.chat_history
    history.append({"role": "user", "content": msg})
    with st.spinner("🧭 Mentor is thinking..."):
        reply = mentor_chat(
            st.session_state.skill,
            history[:-1],
            msg,
            st.session_state.mentor_mode,
        )
    history.append({"role": "assistant", "content": reply})
    st.session_state.chat_history = history
    st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: EVALUATE
# ══════════════════════════════════════════════════════════════════════════════

def page_evaluate():
    tasks = st.session_state.tasks
    active_tasks = [t for t in tasks if t["status"] in ("active", "completed")]

    st.markdown("""
    <h2 style='margin-bottom:4px;'>📈 Code Evaluation</h2>
    <p style='color:#64748b; margin-bottom:24px;'>Submit your code for AI-powered feedback. Get scored, earn XP, and level up your craft.</p>
    """, unsafe_allow_html=True)

    col_form, col_result = st.columns([1, 1])

    with col_form:
        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.markdown("#### 📝 Submit Your Work")

        task_titles = [t["title"] for t in active_tasks] if active_tasks else ["General Submission"]
        selected_task = st.selectbox("Select Task", task_titles, key="eval_task")

        code = st.text_area(
            "Paste your code here",
            height=260,
            placeholder="# Paste your code here...\n\ndef my_solution():\n    pass",
            key="eval_code"
        )

        eval_btn = st.button("🔍 Evaluate My Code", use_container_width=True, key="eval_btn")
        st.markdown('</div>', unsafe_allow_html=True)

        if eval_btn and code.strip():
            with st.spinner("🤖 AI is analyzing your code..."):
                result = evaluate_code(st.session_state.skill, selected_task, code)
            st.session_state.evaluation = result
            # Award XP
            xp_bonus = result.get("xp_earned", 50)
            add_xp(xp_bonus)
            st.toast(f"⚡ Code evaluated! +{xp_bonus} XP earned!", icon="📈")
            st.rerun()
        elif eval_btn and not code.strip():
            st.warning("Please paste your code first!")

    with col_result:
        result = st.session_state.evaluation
        if result:
            score = result.get("score", 0)
            xp_earned = result.get("xp_earned", 0)

            # Score ring
            score_color = "#34d399" if score >= 80 else "#fbbf24" if score >= 60 else "#f87171"
            st.markdown(f"""
            <div class='glass' style='text-align:center;'>
                <div style='font-size:0.8rem; color:#64748b; text-transform:uppercase; letter-spacing:1px; margin-bottom:16px;'>Code Score</div>
                <div style='
                    width:120px; height:120px;
                    border-radius:50%;
                    background: conic-gradient({score_color} {int(score*3.6)}deg, rgba(255,255,255,0.06) 0deg);
                    display:flex; align-items:center; justify-content:center;
                    margin: 0 auto 16px;
                    box-shadow: 0 0 30px {score_color}40;
                '>
                    <div style='
                        width:90px; height:90px;
                        background:#08080f; border-radius:50%;
                        display:flex; align-items:center; justify-content:center;
                        flex-direction:column;
                    '>
                        <div style='font-size:1.8rem; font-weight:900; color:{score_color};'>{score}</div>
                        <div style='font-size:0.7rem; color:#64748b;'>/ 100</div>
                    </div>
                </div>
                <div style='font-size:0.9rem; color:#c084fc; font-weight:700; margin-bottom:4px;'>+{xp_earned} XP Earned</div>
                <div style='font-size:0.85rem; color:#94a3b8; line-height:1.5;'>{result.get("overall","")}</div>
            </div>
            """, unsafe_allow_html=True)

            # Feedback sections
            st.markdown("<br>", unsafe_allow_html=True)

            if result.get("strengths"):
                for s in result["strengths"]:
                    st.markdown(f"""
                    <div class='fb-card good'>
                        <div class='fb-icon'>✅</div>
                        <div>
                            <div class='fb-title'>STRENGTH</div>
                            <div class='fb-text'>{s}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            if result.get("improvements"):
                for imp in result["improvements"]:
                    st.markdown(f"""
                    <div class='fb-card warn'>
                        <div class='fb-icon'>⚠️</div>
                        <div>
                            <div class='fb-title'>IMPROVE</div>
                            <div class='fb-text'>{imp}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            if result.get("suggestions"):
                for sug in result["suggestions"]:
                    st.markdown(f"""
                    <div class='fb-card suggest'>
                        <div class='fb-icon'>💡</div>
                        <div>
                            <div class='fb-title'>SUGGESTION</div>
                            <div class='fb-text'>{sug}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

        else:
            st.markdown("""
            <div class='glass' style='text-align:center; padding:60px 20px;'>
                <div style='font-size:3rem; margin-bottom:16px;'>📋</div>
                <div style='font-weight:700; font-size:1.1rem; margin-bottom:8px;'>Ready to evaluate!</div>
                <div style='color:#64748b; font-size:0.9rem;'>Paste your code on the left and hit Evaluate.</div>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# MAIN ROUTER
# ══════════════════════════════════════════════════════════════════════════════

render_sidebar()

page = st.session_state.page

if page == "home":
    page_home()
elif page == "dashboard":
    page_dashboard()
elif page == "tasks":
    page_tasks()
elif page == "mentor":
    page_mentor()
elif page == "evaluate":
    page_evaluate()
else:
    page_home()
