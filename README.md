# 🚀 SkillForge AI

<div align="center">

![SkillForge AI](logoofmyproject.svg)

**Transform skill learning into epic quests. Earn XP. Get AI mentorship. Level up faster.** 🎮

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-red.svg)](https://streamlit.io/)

</div>

---

## 📋 Table of Contents

- [✨ Overview](#-overview)
- [🎯 Key Features](#-key-features)
- [🚀 Quick Start](#-quick-start)
- [🏗️ Architecture](#️-architecture)
- [⚙️ How It Works](#️-how-it-works)
- [📁 Project Structure](#-project-structure)
- [🗄️ Database Schema](#️-database-schema)
- [👔 For HR & Recruiters](#-for-hr--recruiters)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## ✨ Overview

**SkillForge AI** is a gamified, AI-powered learning platform that transforms any skill request into a hands-on, project-based learning journey. Break down complex skills into manageable **quests**, earn **XP points**, unlock **achievements**, and receive real-time **AI feedback** from your personal mentor.

### 🎯 Core Mission

Turn abstract learning goals like *"Learn React in 10 days"* into:
- ✅ Concrete, actionable missions
- ✅ Milestone-based progress tracking
- ✅ Real-time AI mentorship
- ✅ Structured code reviews & feedback
- ✅ Gamified motivation through XP & levels

### 👥 Who's It For?

| Audience | Use Case |
|----------|----------|
| 🎓 **Students & Learners** | Structured skill building with AI guidance |
| 👨‍🏫 **Educators & Bootcamps** | Track student progress with validated assessments |
| 🎯 **Hiring Teams** | Evaluate practical skills through take-home assessments |
| 💼 **Career Changers** | Accelerated learning paths with real-world feedback |

---

## 🎯 Key Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI-Powered Planning** | Generates personalized learning plans using Gemini/Groq LLMs |
| 🎮 **Gamified Interface** | Earn XP, unlock levels, build streaks, and track achievements |
| 📚 **Quest-Based Learning** | Organize skills into structured quests with progressive difficulty |
| 💬 **AI Mentor Chat** | Get real-time help, explanations, and guidance |
| 🔍 **Code Evaluation** | Submit code for AI review with detailed feedback & scoring |
| 💾 **Data Persistence** | Optional Supabase integration for saving progress |
| 🌈 **Premium UI/UX** | Glass-morphism design with smooth animations |
| 🎯 **Demo Mode** | Works perfectly without API keys (for testing) |
| 🔄 **Multi-Provider LLMs** | Automatic fallback between Gemini → Groq → Demo mode |

---

## 🚀 Quick Start

### 1️⃣ Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

### 2️⃣ Installation

```bash
# Clone the repository
git clone https://github.com/HarshaVardhan855/SkillForge-AI.git
cd SkillForge-AI

# Install dependencies
pip install -r requirements.txt
```

### 3️⃣ Configure API Keys (Optional)

Create a `.env` file in the project root and add your API keys for enhanced AI responses:

```env
# LLM Providers (choose at least one for better AI responses)
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here

# Database (optional, for data persistence)
SUPABASE_URL=https://xyz.supabase.co
SUPABASE_KEY=your-supabase-key
```

> 💡 **Tip**: The app works in **demo mode** without any API keys! Perfect for testing and exploration.

### 4️⃣ Launch the App

```bash
streamlit run app.py
```

Then open your browser and navigate to: **http://localhost:8501** 🎉

---

## 🏗️ Architecture

### High-Level System Design

```mermaid
flowchart LR
  A[👤 User Browser] -->|interacts| B["🎨 Streamlit Frontend<br/>app.py"]
  B -->|calls| C["🤖 AI Engine<br/>ai_engine.py"]
  C -->|requests| D["☁️ Cloud LLMs<br/>Gemini / Groq"]
  C -->|fallback| E["📦 Demo Mode<br/>Built-in Responses"]
  B -->|saves| F["💾 Database<br/>databasedb.py"]
  F -->|connects| G["🗄️ Supabase"]
  B -->|applies| H["🎨 Styling<br/>styles.py"]
  
  style B fill:#0b0c10,stroke:#6366f1,color:#e2e8f0
  style C fill:#111827,stroke:#c084fc,color:#e2e8f0
  style F fill:#081229,stroke:#34d399,color:#e2e8f0
  style G fill:#081229,stroke:#34d399,color:#e2e8f0
```

### Component Responsibilities

| Component | File | Role |
|-----------|------|------|
| 🎨 **Frontend & Routing** | `app.py` | Streamlit UI for all pages (Home, Dashboard, Quests, Mentor, Evaluate) |
| 🤖 **AI Orchestration** | `ai_engine.py` | Learning plan generation, AI mentor chat, code evaluation |
| 🎯 **Styling Engine** | `styles.py` | Custom CSS for premium UI (glass cards, gradients, animations) |
| 💾 **Data Persistence** | `databasedb.py` | Supabase client wrapper for profiles, plans, and chat logs |
| 📋 **DB Schema** | `schema.sql` | Database table definitions and structure |

---

## ⚙️ How It Works

### 🔄 Complete User Journey

```
1. 📝 Learner Input
   └─> Opens Home page and describes skill to learn
       Example: "Learn React in 10 days"

2. 🧠 AI Planning
   └─> app.py → ai_engine.generate_learning_plan()
       └─> Gemini API → Returns structured JSON plan
           (or Groq fallback, or demo data)

3. 📊 Plan Storage
   └─> Plan saved to session state
       └─> Rendered on Dashboard & Quest Board
           (6-8 tasks with XP, status, milestones)

4. 🎮 Task Completion
   └─> Learner completes tasks in UI
       └─> XP awarded → Level up → Streak increases
           └─> Next tasks automatically unlock

5. 💬 AI Mentorship
   └─> Mentor page: Get help anytime
       └─> Chat history + context sent to mentor_chat()
           └─> Real-time AI guidance & explanations

6. 🔍 Code Evaluation
   └─> Submit code on Evaluate page
       └─> evaluate_code() analyzes submission
           └─> Returns: Score + Strengths + Improvements + XP earned

7. 💾 Optional: Save Progress
   └─> Supabase integration (if configured)
       └─> Profiles, plans, chat logs persisted
```

### 🤖 AI Provider Strategy

**Intelligent Fallback Chain:**

```
Priority 1: Gemini (gemini-1.5-flash) ← Best quality
    ↓ (if not available or quota exceeded)
Priority 2: Groq (llama-3.1-8b-instant) ← Fast alternative
    ↓ (if not available)
Priority 3: Demo Mode ← Built-in fallback (always works!)
```

Check active provider anytime using `ai_engine.get_active_provider()` - displayed in UI.

---

## 📁 Project Structure

```
SkillForge-AI/
├── 📄 README.md                    ← Project documentation (you are here!)
├── 🐍 app.py                       ← Main Streamlit application & routing
├── 🐍 app_pro.py                   ← Pro version (alternate UI/flows)
├── 🤖 ai_engine.py                 ← AI orchestration & demo fallbacks
├── 🎨 styles.py                    ← CSS & UI styling loader
├── 💾 databasedb.py                ← Supabase integration helpers
├── 📋 schema.sql                   ← Database schema (Supabase)
├── 📦 requirements.txt             ← Python dependencies
└── 🖼️ logoofmyproject.svg          ← Project logo
```

### Key Files Explained

#### 🎨 **app.py** - Streamlit Frontend
- Pages: Home, Dashboard, Quests, Mentor, Evaluate
- Handles user interactions & navigation
- Manages Streamlit session state
- Calls AI functions and updates UI

#### 🤖 **ai_engine.py** - AI Brain
- `generate_learning_plan(skill)` - Creates structured learning plans
- `mentor_chat(messages, history)` - AI mentorship conversations
- `evaluate_code(code, task)` - Code review with scoring
- Provider detection and fallback logic

#### 🎨 **styles.py** - Design System
- Custom CSS injection
- Glass-morphism cards
- Gradient buttons
- Animations & transitions
- Dark theme optimized

#### 💾 **databasedb.py** - Data Layer
- Supabase client initialization
- `save_plan()`, `load_profile()`, `save_chat()`
- `@st.cache_resource` optimization
- Error handling & fallbacks

---

## 🗄️ Database Schema

Optional Supabase integration for data persistence. See `schema.sql` for complete DDL.

### 📊 Core Tables

```sql
-- User Profiles
profiles (
  username PRIMARY KEY,
  xp INTEGER,
  level INTEGER,
  streak INTEGER,
  created_at TIMESTAMP
)

-- Learning Plans
learning_quests (
  id PRIMARY KEY,
  username FOREIGN KEY,
  skill_name VARCHAR,
  plan_data JSONB,        ← Full plan JSON
  is_active BOOLEAN,
  created_at TIMESTAMP
)

-- Chat History
chat_logs (
  id PRIMARY KEY,
  username FOREIGN KEY,
  skill_name VARCHAR,
  messages JSONB,         ← Chat message history
  created_at TIMESTAMP
)
```

---

## 👔 For HR & Recruiters

### 💡 Using SkillForge for Assessments

SkillForge AI is perfect for **practical skill evaluation** and **take-home assessments**:

### 📋 Evaluation Checklist

When reviewing a candidate's SkillForge project, look for:

| Criteria | Evidence |
|----------|----------|
| 🎯 **Planning Skills** | Quality of learning plan breakdown & milestone definition |
| 💻 **Implementation** | Code quality & completion of quest tasks |
| 🔄 **Iteration** | How candidate responded to AI feedback & improved code |
| 📚 **Learning Ability** | Chat logs showing problem-solving approach |
| 📈 **Progress** | XP earned, levels reached, streaks maintained |
| 🤝 **Communication** | How they asked for help & explained their thinking |

### 🎯 Suggested Interview Prompt

> "Use SkillForge AI to create a 2-week learning plan for [SKILL], complete the first 3 quests, and submit working code for evaluation. Share:
> 1. Your personalized learning plan
> 2. Code submissions with scores
> 3. Feedback received and changes made
> 4. Key learnings and challenges"

**Why this works:**
- ✅ Tests planning & task breakdown
- ✅ Evaluates practical implementation
- ✅ Shows response to constructive feedback
- ✅ Demonstrates learning agility
- ✅ Creates a portfolio artifact

---

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| ⚠️ "Supabase credentials NOT found" | Add `SUPABASE_URL` and `SUPABASE_KEY` to `.env` or `st.secrets` |
| 🤖 AI responses look like demo data | Verify `GEMINI_API_KEY` or `GROQ_API_KEY` are set and valid |
| 🚫 LLM rate limits hit | System auto-fallbacks to demo mode (check app logs) |
| 💾 No progress saving | Database is optional; data persists in session by default |
| 🔌 "Connection error" | Verify internet connection and API key validity |

**Need more help?** Check the logs:
```bash
streamlit run app.py --logger.level=debug
```

---

## 🤝 Contributing

We welcome contributions! 🙌

### 📋 Suggested Improvements

- ✅ Add comprehensive unit tests for AI parsing & plan validation
- ✅ Implement user authentication & role-based access
- ✅ Hardened JSON parsing with retry logic
- ✅ CI/CD pipeline with automated tests
- ✅ Mobile-responsive UI improvements
- ✅ More LLM provider integrations
- ✅ Gamification features (badges, tournaments)

### 🛠️ Development Setup

```bash
# Clone and setup
git clone https://github.com/HarshaVardhan855/SkillForge-AI.git
cd SkillForge-AI
pip install -r requirements.txt

# Create feature branch
git checkout -b feature/your-feature

# Make changes, test, commit
git commit -m "Add: detailed description of changes"
git push origin feature/your-feature

# Create Pull Request on GitHub
```

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## 🌟 Show Your Support

If you find SkillForge AI helpful, please consider:
- ⭐ Starring this repository
- 🔗 Sharing it with others
- 💬 Providing feedback & suggestions
- 🤝 Contributing improvements

---

<div align="center">

**Made with ❤️ by the SkillForge AI community**

[⬆ Back to Top](#-skillforge-ai)

</div>
