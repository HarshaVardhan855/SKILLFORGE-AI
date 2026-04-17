"""
ai_engine.py — SkillForge AI Backend
Primary  : Gemini 1.5 Flash  (1,500 req/day free)
Fallback : Groq / Llama-3    (14,400 req/day free)
Demo     : Built-in responses (no API key needed)
"""
import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# ── Optional Dependencies ───────────────────────────────────────────────────
try:
    from groq import Groq  # pyrefly: ignore[missing-import]
    HAS_GROQ = True
except ImportError:
    HAS_GROQ = False

# ── Model instances (lazy-loaded) ────────────────────────────────────────────
_gemini_model = None
_groq_client  = None


def _get_gemini():
    global _gemini_model
    if _gemini_model is None:
        api_key = os.getenv("GEMINI_API_KEY", "")
        if not api_key or api_key == "your_gemini_api_key_here":
            return None
        genai.configure(api_key=api_key)
        # Flash = 1,500 req/day free vs Pro's 50/day
        _gemini_model = genai.GenerativeModel("gemini-1.5-flash")
    return _gemini_model


def _get_groq():
    global _groq_client
    if not HAS_GROQ:
        return None
    if _groq_client is None:
        api_key = os.getenv("GROQ_API_KEY", "")
        if not api_key or api_key == "your_groq_api_key_here":
            return None
        try:
            _groq_client = Groq(api_key=api_key)
        except Exception:
            return None
    return _groq_client


def _is_quota_error(e: Exception) -> bool:
    """Detect Gemini rate-limit / quota errors."""
    msg = str(e).lower()
    return any(kw in msg for kw in ["quota", "rate", "limit", "429", "resource exhausted"])


# ── Groq helpers ─────────────────────────────────────────────────────────────

def _groq_generate(prompt: str) -> str:
    """Single-turn generation via Groq (Llama 3.1 8B — fastest free model)."""
    client = _get_groq()
    if client is None:
        raise RuntimeError("Groq client unavailable")
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=2048,
    )
    return response.choices[0].message.content.strip()


def _groq_chat(system: str, history: list, user_msg: str) -> str:
    """Multi-turn chat via Groq."""
    client = _get_groq()
    if client is None:
        raise RuntimeError("Groq client unavailable")
    messages = [{"role": "system", "content": system}]
    for msg in history[-8:]:
        role = "user" if msg["role"] == "user" else "assistant"
        messages.append({"role": role, "content": msg["content"]})
    messages.append({"role": "user", "content": user_msg})
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages,
        temperature=0.7,
        max_tokens=512,
    )
    return response.choices[0].message.content.strip()


# ── Safe JSON parser ──────────────────────────────────────────────────────────

def _parse_json(text: str) -> dict:
    text = text.strip()
    if text.startswith("```"):
        parts = text.split("```")
        text = parts[1] if len(parts) > 1 else text
        if text.startswith("json"):
            text = text[4:]
    return json.loads(text.strip())


# ══════════════════════════════════════════════════════════════════════════════
# PUBLIC API
# ══════════════════════════════════════════════════════════════════════════════

def generate_learning_plan(skill: str) -> dict:
    """
    Generate a structured learning plan for the given skill.
    Tries Gemini Flash first, falls back to Groq, then demo data.
    """
    prompt = f"""
You are SkillForge AI, a world-class learning mentor.
The user wants to learn: "{skill}"

Generate a structured, practical learning plan in the following JSON format (no markdown, pure JSON):
{{
  "goal": "One-line goal statement",
  "project_title": "A real project they will build",
  "duration_days": <int>,
  "milestones": [
    {{"title": "...", "description": "...", "day_range": "Day 1-3"}}
  ],
  "tasks": [
    {{
      "id": 1,
      "title": "Task title (action-oriented)",
      "description": "What to do and why",
      "xp": <int 50-200>,
      "status": "active",
      "mission": "Mission 1 — ...",
      "icon": "<relevant emoji>"
    }}
  ]
}}

Rules:
- 6-8 tasks total
- First task status is "active", rest are "locked"
- XP increases with task complexity
- Tasks are concrete, buildable steps
- Make project_title exciting and real
- milestones: exactly 3 items
Return ONLY valid JSON, no extra text.
"""
    # ── Try Gemini Flash ──
    model = _get_gemini()
    if model:
        try:
            response = model.generate_content(prompt)
            return _parse_json(response.text)
        except Exception as e:
            if _is_quota_error(e):
                print(f"[SkillForge] Gemini quota hit → switching to Groq fallback")
            else:
                print(f"[SkillForge] Gemini error: {e} → trying Groq")

    # ── Fallback: Groq ──
    try:
        text = _groq_generate(prompt)
        return _parse_json(text)
    except Exception as e:
        print(f"[SkillForge] Groq error: {e} → using demo data")

    # ── Final fallback: demo data ──
    return _demo_plan(skill)


def mentor_chat(skill: str, history: list, user_message: str, mode: str = "Friendly Coach") -> str:
    """
    Send a message to the AI mentor.
    Tries Gemini Flash first, falls back to Groq, then demo hint.
    """
    mode_prompts = {
        "Friendly Coach": "You are a warm, encouraging learning coach. Use emojis. Keep responses concise (2-4 sentences).",
        "Strict Mentor":  "You are a rigorous, no-nonsense mentor. Be direct and precise. No fluff. Push the learner.",
        "Debug Expert":   "You are a debugging specialist. Focus on technical root causes. Use code snippets when helpful.",
    }
    system = f"""{mode_prompts.get(mode, mode_prompts["Friendly Coach"])}
The learner is studying: {skill}.
Always give practical, actionable hints. Never write full solutions. Max 100 words."""

    # ── Try Gemini Flash ──
    model = _get_gemini()
    if model:
        try:
            chat_history = []
            for msg in history[-8:]:
                role = "user" if msg["role"] == "user" else "model"
                chat_history.append({"role": role, "parts": [msg["content"]]})
            chat = model.start_chat(history=chat_history)
            response = chat.send_message(f"[System: {system}]\n\nUser: {user_message}")
            return response.text.strip()
        except Exception as e:
            if _is_quota_error(e):
                print("[SkillForge] Gemini quota hit → Groq fallback for chat")
            else:
                print(f"[SkillForge] Gemini chat error: {e} → Groq fallback")

    # ── Fallback: Groq ──
    try:
        return _groq_chat(system, history, user_message)
    except Exception as e:
        print(f"[SkillForge] Groq chat error: {e} → demo hint")

    return _demo_hint(user_message, mode)


def evaluate_code(skill: str, task_title: str, code: str) -> dict:
    """
    Evaluate submitted code and return structured feedback.
    Tries Gemini Flash first, falls back to Groq, then demo evaluation.
    """
    prompt = f"""
You are SkillForge AI evaluating code for a learner studying: {skill}
Task: {task_title}

Code submitted:
```
{code[:3000]}
```

Evaluate and return JSON only (no markdown):
{{
  "score": <0-100>,
  "xp_earned": <0-150>,
  "strengths": ["...", "..."],
  "improvements": ["...", "..."],
  "suggestions": ["...", "..."],
  "overall": "One encouraging sentence summary"
}}
"""
    # ── Try Gemini Flash ──
    model = _get_gemini()
    if model:
        try:
            response = model.generate_content(prompt)
            return _parse_json(response.text)
        except Exception as e:
            if _is_quota_error(e):
                print("[SkillForge] Gemini quota hit → Groq fallback for evaluation")
            else:
                print(f"[SkillForge] Gemini eval error: {e} → Groq fallback")

    # ── Fallback: Groq ──
    try:
        text = _groq_generate(prompt)
        return _parse_json(text)
    except Exception as e:
        print(f"[SkillForge] Groq eval error: {e} → demo evaluation")

    return _demo_evaluation(code)


def get_active_provider() -> str:
    """Return which AI provider is currently configured (for UI display)."""
    has_gemini = bool(os.getenv("GEMINI_API_KEY", "").strip()) and \
                 os.getenv("GEMINI_API_KEY") != "your_gemini_api_key_here"
    
    # Check both key Presence AND Library installation
    has_groq_key = bool(os.getenv("GROQ_API_KEY", "").strip()) and \
                   os.getenv("GROQ_API_KEY") != "your_groq_api_key_here"
    has_groq = has_groq_key and HAS_GROQ

    if has_gemini and has_groq:
        return "⚡ Gemini Flash + Groq Fallback"
    elif has_gemini:
        return "⚡ Gemini 1.5 Flash"
    elif has_groq_key and not HAS_GROQ:
        return "⚠️ Groq (Key found, but library missing)"
    elif has_groq:
        return "🟠 Groq / Llama-3 (Gemini not configured)"
    else:
        return "🎮 Demo Mode (no API keys)"


# ══════════════════════════════════════════════════════════════════════════════
# DEMO DATA — fallback when no API keys are set
# ══════════════════════════════════════════════════════════════════════════════

def _demo_plan(skill: str) -> dict:
    return {
        "goal": f"Master {skill} by building a real-world project from scratch",
        "project_title": f"{skill} Mastery App — Build It From Zero",
        "duration_days": 14,
        "milestones": [
            {"title": "Foundation",  "description": "Core concepts and setup",          "day_range": "Day 1–4"},
            {"title": "Building",    "description": "Implementing key features",         "day_range": "Day 5–10"},
            {"title": "Shipping",    "description": "Polish, test, and deploy",          "day_range": "Day 11–14"},
        ],
        "tasks": [
            {"id": 1, "title": "Project Setup & Environment",  "description": "Initialize your project, install tools, and configure your dev environment.", "xp": 50,  "status": "active", "mission": "Mission 1 — Lay the Foundation",   "icon": "🛠️"},
            {"id": 2, "title": "Core Architecture Design",     "description": "Plan your app structure. Define components, data flow, and folder org.",      "xp": 80,  "status": "locked", "mission": "Mission 2 — Draw the Blueprint",  "icon": "📐"},
            {"id": 3, "title": "Build First Feature",          "description": "Implement the primary feature of your project end-to-end.",                    "xp": 120, "status": "locked", "mission": "Mission 3 — First Blood",         "icon": "⚡"},
            {"id": 4, "title": "Data Layer Integration",       "description": "Connect your app to a data source or API. Handle errors gracefully.",          "xp": 140, "status": "locked", "mission": "Mission 4 — Connect the Dots",    "icon": "🔗"},
            {"id": 5, "title": "UI Polish & Responsiveness",   "description": "Make your app beautiful and work on all screen sizes.",                        "xp": 100, "status": "locked", "mission": "Mission 5 — Make It Shine",       "icon": "✨"},
            {"id": 6, "title": "Testing & Debugging",          "description": "Write tests, hunt bugs, and ensure reliability.",                              "xp": 110, "status": "locked", "mission": "Mission 6 — Bug Hunter",          "icon": "🐛"},
            {"id": 7, "title": "Deploy to Production",         "description": "Ship your project live. Configure hosting and environment variables.",          "xp": 160, "status": "locked", "mission": "Mission 7 — Ship It!",           "icon": "🚀"},
        ],
    }


def _demo_hint(message: str, mode: str) -> str:
    hints = {
        "Friendly Coach": "💡 Great question! Think about breaking this down into smaller pieces. What's the smallest step you can take right now? You've got this! 🚀",
        "Strict Mentor":  "Focus. Identify the root problem first. Abstract the solution before writing a single line of code.",
        "Debug Expert":   "Check your assumptions: (1) Is the input what you expect? (2) Runtime or compile-time error? (3) Isolate the failing unit and add print statements.",
    }
    return hints.get(mode, hints["Friendly Coach"])


def _demo_evaluation(code: str) -> dict:
    lines = len(code.splitlines())
    score = min(95, 50 + lines * 2)
    return {
        "score": score,
        "xp_earned": int(score * 1.3),
        "strengths":    ["Clean code structure", "Good naming conventions", "Logical organization"],
        "improvements": ["Add error handling", "Consider edge cases"],
        "suggestions":  ["Add docstrings to functions", "Consider extracting reusable utilities"],
        "overall":      "Solid effort! You're building strong foundations — keep pushing forward! 🔥",
    }
