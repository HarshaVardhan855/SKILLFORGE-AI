# SkillForge AI

![SkillForge AI](logoofmyproject.svg)

SkillForge AI is a gamified, AI-powered learning app that turns skills into small, actionable quests (missions) so learners can progress step-by-step, earn XP, and get real-time AI feedback. It’s built for learners and hiring managers: by reading this README an HR reviewer can understand the product, architecture, runtime flow, and where to look in code.

---

## Quick HR/Product summary

- Purpose: Turn any skill request (e.g., “Learn React in 10 days”) into a hands-on project-based learning plan with concrete tasks, milestones, and an AI mentor.
- Audience: learners, educators, bootcamps, hiring teams who want to evaluate practical progress.
- Value for hiring: demonstrates a candidate’s ability to break problems into milestones, submit work, and receive structured feedback (score + suggestions) — great for take-home assessments or portfolio building.

---

## Live demo / Run locally

1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Add optional API keys (app works in demo mode without any keys)

Create a `.env` file and set any of the following if you want real AI responses:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
SUPABASE_URL=https://xyz.supabase.co
SUPABASE_KEY=your-supabase-key
```

3. Start the app

```bash
streamlit run app.py
```

Open http://localhost:8501

---

## Architecture (high-level)

Mermaid diagram (rendered on GitHub when mermaid is enabled):

```mermaid
flowchart LR
  A[User (Browser)] -->|interacts| B[Streamlit Frontend (app.py)]
  B -->|calls| C[AI Engine (ai_engine.py)]
  C -->|requests| D[Gemini / Groq (cloud LLMs)]
  C -->|demo fallback| E[Built-in Demo Response]
  B -->|persists| F[Supabase (databasedb.py)]
  B -->|styles| G[styles.py]
  subgraph Backend
    C
    F
  end

  style B fill:#0b0c10,stroke:#6366f1,color:#e2e8f0
  style C fill:#111827,stroke:#c084fc,color:#e2e8f0
  style F fill:#081229,stroke:#34d399,color:#e2e8f0
```

How the pieces map to files:

- Streamlit UI & router: `app.py` — all pages (Home, Dashboard, Quests, Mentor, Evaluate) and UI logic.
- AI orchestration: `ai_engine.py` — generate_learning_plan, mentor_chat, evaluate_code, provider detection and fallbacks.
- Styling: `styles.py` — custom CSS injected into the Streamlit app for the polished look.
- Persistence: `databasedb.py` — optional Supabase client and helpers for profiles, plans, and chat logs.
- DB schema: `schema.sql` — reference SQL layout for Supabase tables.

---

## Detailed runtime flow (step-by-step)

1. Learner opens the app and types a skill they want to learn on the Home page.
2. `app.py` calls `generate_learning_plan(skill)` in `ai_engine.py`.
   - `ai_engine` attempts to use Gemini (if GEMINI_API_KEY is set), falls back to Groq library if configured, otherwise returns a demo plan.
   - The plan is structured JSON: `goal`, `project_title`, `duration_days`, `milestones`, and `tasks` (6–8 tasks with xp, status fields).
3. `app.py` stores the plan into session state and renders Dashboard & Quest Board.
4. Learner completes tasks in the UI; `app.py` awards XP, unlocks next tasks, and updates level/streak in session state.
5. For chat help, the Mentor page collects history and calls `mentor_chat(...)` which follows the same provider/fallback pattern.
6. For code review, the Evaluate page sends submitted code to `evaluate_code(...)` which returns a JSON feedback object: `score`, `xp_earned`, `strengths`, `improvements`, `suggestions`.
7. Optional: `databasedb.SkillForgeDB` can persist profiles, plans, and chat logs to Supabase when credentials are provided.

---

## Key behaviours & implementation notes (for developers / reviewers)

- AI provider strategy
  - Priority: Gemini (gemini-1.5-flash) → Groq (llama-3.1-8b-instant) → Demo.
  - `ai_engine.get_active_provider()` reports current provider shown in UI.
  - Quota and rate-limit errors are detected and cause automatic fallback to the next provider.

- Plan format
  - `generate_learning_plan` expects and returns strict JSON. The UI parses this JSON into `plan` and `tasks` session state.
  - Tasks include fields: `id`, `title`, `description`, `xp`, `status` (active/locked/completed), `mission`, `icon`.

- Session-first UX
  - The app stores everything in Streamlit session state by default so a running instance is usable even without a DB.
  - `databasedb.SkillForgeDB` uses `st.cache_resource` to cache the Supabase client and offers `save_plan`, `load_profile`, `save_chat` helpers.

- Styling
  - `styles.py` returns an injected CSS string to create the premium UI (glass cards, gradient buttons, XP bars).

---

## File map (top-level)

```text
README.md           ← (this file)
app.py              ← Streamlit frontend + routing
app_pro.py          ← Pro variation (alternate UI/flows)
ai_engine.py        ← AI orchestration + demo fallbacks
styles.py           ← CSS & UI styling loader
databasedb.py       ← Supabase helpers
schema.sql          ← DB schema for Supabase tables
requirements.txt    ← Python dependencies
logoofmyproject.svg ← Project logo (used by the README header)
```

---

## Database schema (overview)

See `schema.sql` for the full DDL. At a glance, tables used by `databasedb.py`:

- profiles(username PK, xp, level, streak, created_at)
- learning_quests(id PK, username FK, skill_name, plan_data JSONB, is_active, created_at)
- chat_logs(username, skill_name, messages JSONB)

---

## How to evaluate a candidate (HR-friendly checklist)

When a candidate submits a SkillForge project or uses it for assessments, HR/engineers can look for:

- Completed quest tasks and associated code submissions.
- `evaluate_code` output (score + structured feedback) and the kind of improvements suggested.
- Chat logs (if saved) to see how the candidate asked for help and iterated on feedback.
- Repo contributions: look at commits to identify iterative problem solving.

---

## Suggested interview / take-home prompt

"Use SkillForge AI to create a 2-week plan for learning X, complete the first 3 quests, and submit working code for evaluation. Share your learning plan, results, and what you changed after feedback."

This prompt surfaces planning, implementation, and response to review — all valuable interview signals.

---

## Troubleshooting & tips

- App shows "Supabase credentials NOT found" — add SUPABASE_URL and SUPABASE_KEY to `.env` or `st.secrets`.
- AI responses look like demo data — ensure GEMINI_API_KEY or GROQ_API_KEY are set and valid.
- If LLM calls hit rate limits, the system prints fallback messages to the app logs and continues in demo mode.

---

## Contributing

Contributions welcome. Suggested next improvements:

- Add unit tests for AI parsing and plan validation.
- Add persistent user authentication and user-scoped plans.
- Add automated CI checks for `ai_engine._parse_json` to harden against malformed LLM output.

---

## License

MIT
