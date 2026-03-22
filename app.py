# ============================================================
# AIAgentStarterKit — Single-file Streamlit App
# Built by a solo founder in Fes, Morocco – March 2026
# ============================================================

import streamlit as st
from datetime import datetime

# ─────────────────────────────────────────────
# PAGE CONFIG — must be the very first st call
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AI Agent Starter Kit",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# GLOBAL CSS — clean, modern, mobile-friendly
# ─────────────────────────────────────────────
st.markdown("""
<style>
    /* Import a clean Google Font */
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=DM+Mono&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* Hide default Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Soft gradient background */
    .stApp {
        background: linear-gradient(135deg, #f0f4ff 0%, #fafafa 60%, #f5f0ff 100%);
    }

    /* Card-style section wrappers */
    .kit-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 24px 28px;
        margin-bottom: 20px;
        box-shadow: 0 2px 16px rgba(80,80,200,0.07);
        border: 1px solid #ebebff;
    }

    /* Section title inside card */
    .kit-card h3 {
        color: #3d3d9e;
        font-size: 1.1rem;
        margin-bottom: 10px;
    }

    /* Tool link style */
    .tool-link a {
        color: #5c5ce0;
        font-weight: 600;
        text-decoration: none;
    }
    .tool-link a:hover { text-decoration: underline; }

    /* Progress bar custom color */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #6366f1, #a78bfa);
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 14px 32px;
        font-size: 1rem;
        font-weight: 700;
        font-family: 'DM Sans', sans-serif;
        transition: transform 0.15s, box-shadow 0.15s;
        width: 100%;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(99,102,241,0.35);
        color: white;
    }

    /* Radio button labels */
    .stRadio label { font-size: 0.97rem; }

    /* Sidebar polish */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e1b4b 0%, #312e81 100%);
        color: #e0e7ff;
    }
    [data-testid="stSidebar"] * { color: #e0e7ff !important; }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 { color: #ffffff !important; }

    /* Footer */
    .footer {
        text-align: center;
        color: #9ca3af;
        font-size: 0.82rem;
        padding: 32px 0 16px;
        border-top: 1px solid #e5e7eb;
        margin-top: 40px;
    }

    /* Previous kits expander */
    .prev-kit-box {
        background: #f8f7ff;
        border-left: 4px solid #8b5cf6;
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 12px;
        font-size: 0.9rem;
    }

    /* Prompt code blocks */
    .prompt-box {
        background: #1e1b4b;
        color: #c7d2fe;
        font-family: 'DM Mono', monospace;
        font-size: 0.85rem;
        border-radius: 10px;
        padding: 14px 18px;
        margin: 8px 0;
        white-space: pre-wrap;
    }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SESSION STATE INITIALISATION
# ─────────────────────────────────────────────
def init_state():
    """Initialise all session_state keys exactly once."""
    defaults = {
        "step": 0,              # Current quiz question (0 = not started)
        "answers": {},          # Dict of q_index → answer string
        "kit_generated": False, # Whether the kit has been shown
        "history": [],          # List of past kits (max 3 stored)
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

init_state()


# ─────────────────────────────────────────────
# SIDEBAR — static marketing copy
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🚀 AI Agent Starter Kit")
    st.markdown("---")
    st.markdown("✅ **Made for first-time founders**")
    st.markdown("🎁 **Free forever for first 50 users**")
    st.markdown("---")
    st.markdown(
        "⚡ **Upgrade to Pro** — $9/month  \n"
        "Get custom agents, weekly tool updates,  \n"
        "and a private community of builders."
    )
    st.markdown("---")
    st.markdown("📬 Questions? DM on X: **@AIStarterKit**")
    st.caption("v1.0 · March 2026")


# ─────────────────────────────────────────────
# QUIZ DEFINITION
# ─────────────────────────────────────────────
QUESTIONS = [
    {
        "label": "🎯 What main tasks do you want to automate?",
        "key": "task",
        "options": [
            "Research & writing",
            "Email & outreach",
            "Social media & content",
            "Personal productivity",
            "Other",
        ],
    },
    {
        "label": "🧠 What's your current AI experience level?",
        "key": "level",
        "options": [
            "Complete beginner",
            "Used ChatGPT a bit",
            "Some experience with prompts",
        ],
    },
    {
        "label": "💰 What's your monthly budget for AI tools?",
        "key": "budget",
        "options": [
            "$0 only",
            "Under $10",
            "$10–30",
            "Doesn't matter",
        ],
    },
    {
        "label": "🔓 Do you want ONLY free tools, or are you okay with cheap paid ones later?",
        "key": "paid_ok",
        "options": [
            "Free only",
            "Open to cheap options",
        ],
    },
    {
        "label": "🏆 What's your main goal?",
        "key": "goal",
        "options": [
            "Save time",
            "Make money",
            "Learn fast",
            "Other",
        ],
    },
]


# ─────────────────────────────────────────────
# KIT GENERATION LOGIC
# Pure Python — no external APIs needed
# Returns a dict with the 4 kit sections
# ─────────────────────────────────────────────
def generate_kit(answers: dict) -> dict:
    """
    Build a personalised starter kit based on quiz answers.
    All logic is local — no API calls, no external dependencies.
    """
    task   = answers.get("task", "")
    level  = answers.get("level", "")
    budget = answers.get("budget", "")
    paid   = answers.get("paid_ok", "")
    goal   = answers.get("goal", "")

    free_only = (budget == "$0 only" or paid == "Free only")

    # ── A. Recommended Tools ──────────────────
    base_tools = [
        {
            "name": "ChatGPT (Free tier)",
            "why": "The best all-around AI assistant for drafting, brainstorming, and answering questions.",
            "url": "https://chat.openai.com",
        },
        {
            "name": "Perplexity AI",
            "why": "AI-powered search that cites sources — perfect for research without hallucinations.",
            "url": "https://www.perplexity.ai",
        },
        {
            "name": "Notion AI (free plan)",
            "why": "Organise your notes, tasks, and AI outputs in one beautiful workspace.",
            "url": "https://www.notion.so",
        },
    ]

    task_tools = {
        "Research & writing": {
            "name": "Claude.ai (free)",
            "why": "Excellent for long-form writing, summarisation, and nuanced research tasks.",
            "url": "https://claude.ai",
        },
        "Email & outreach": {
            "name": "Mailmeteor (free plan)",
            "why": "Send personalised AI-assisted cold emails at scale straight from Gmail.",
            "url": "https://mailmeteor.com",
        },
        "Social media & content": {
            "name": "Buffer (free plan)",
            "why": "Schedule AI-written posts across platforms — start free, upgrade when you grow.",
            "url": "https://buffer.com",
        },
        "Personal productivity": {
            "name": "Reclaim.ai (free tier)",
            "why": "AI scheduler that automatically blocks focus time and protects your calendar.",
            "url": "https://reclaim.ai",
        },
        "Other": {
            "name": "Zapier (free plan)",
            "why": "Connect any two apps with AI-powered automation — no code required.",
            "url": "https://zapier.com",
        },
    }

    tools = base_tools.copy()
    if task in task_tools:
        tools.append(task_tools[task])

    if not free_only:
        tools.append({
            "name": "Make.com (was Integromat)",
            "why": "More powerful than Zapier for complex workflows — generous free tier to start.",
            "url": "https://www.make.com",
        })

    tools = tools[:5]  # Cap at 5

    # ── B. Starter Prompts ────────────────────
    task_prompt = {
        "Research & writing":    "Summarise the top 5 trends in [your industry] in 2025, with one real-world example each. Keep it under 300 words.",
        "Email & outreach":      "Write a cold email to a [job title] at a [company type]. The goal is to get a 15-minute call. Be conversational, not salesy. Max 90 words.",
        "Social media & content":"Write 5 LinkedIn post hooks about [your topic] that start with a bold statement or surprising stat. No hashtags.",
        "Personal productivity": "I need to finish [task] by [deadline]. Break it into a realistic 3-day action plan with daily time blocks under 2 hours.",
        "Other":                 "Act as an expert consultant in [your field]. Ask me 3 clarifying questions before giving advice so your answer is perfectly tailored.",
    }.get(task, "Tell me what you're working on and I'll help you break it into clear, actionable next steps.")

    goal_prompt = {
        "Save time":   "Review my weekly routine below and identify the 3 tasks I should automate or delegate first. Rank by time saved. [Paste your routine here]",
        "Make money":  "I want to start a solo business using AI tools in [your niche]. Give me a lean 30-day launch plan with free tools only.",
        "Learn fast":  "I want to learn [skill] in 30 days using only free resources and AI tools. Build me a structured weekly curriculum.",
        "Other":       "I'm trying to [describe goal]. What's the fastest path to get there using AI tools available today?",
    }.get(goal, "What's the smartest first step I should take today to make real progress on [your goal]?")

    prompts = [
        {
            "title": f"🎯 Task Prompt ({task})",
            "text": task_prompt,
        },
        {
            "title": f"🏆 Goal Prompt ({goal})",
            "text": goal_prompt,
        },
        {
            "title": "🔁 Daily AI Habit Prompt",
            "text": (
                "Every morning, give me a 3-bullet briefing: "
                "(1) One thing I should know today in my field, "
                "(2) One small action that will move my goal forward, "
                "(3) One thing I should stop wasting time on."
            ),
        },
    ]

    # ── C. Safety Rules ───────────────────────
    safety_rules = [
        "Never paste private data (passwords, card numbers, client PII) into any AI chat.",
        "Always double-check AI-generated facts — hallucinations are real and common.",
        "Don't publish AI content without a human review pass first.",
        "Keep a 'prompt library' so you don't reinvent the wheel every week.",
        "Set a monthly spending cap alert if you add any paid AI tool.",
        "If an AI gives you legal, medical, or financial advice — verify it with a real expert.",
    ]

    # ── D. Next Steps ─────────────────────────
    next_steps = []
    if level == "Complete beginner":
        next_steps = [
            "Open ChatGPT right now and type: 'Explain what you can do for someone who wants to automate [your task].'",
            "Bookmark this kit page — you'll come back to it.",
            "Try one starter prompt above, unedited. See what happens.",
            "Join one free AI community (r/ChatGPT or the Indie Hackers AI thread).",
        ]
    else:
        next_steps = [
            "Pick ONE tool from the list above and set it up fully today.",
            "Run all 3 starter prompts and save the best output in Notion.",
            "Set a 30-minute daily 'AI experiment' block in your calendar.",
            "Share your first result publicly — accountability accelerates learning.",
        ]

    return {
        "tools": tools,
        "prompts": prompts,
        "safety_rules": safety_rules,
        "next_steps": next_steps,
        "generated_at": datetime.now().strftime("%d %b %Y, %H:%M"),
        "answers_snapshot": {
            "Task": task, "Level": level,
            "Budget": budget, "Goal": goal,
        },
    }


# ─────────────────────────────────────────────
# RENDER KIT — displays the full personalised kit
# ─────────────────────────────────────────────
def render_kit(kit: dict, is_preview: bool = False):
    """
    Renders a full AI Agent Starter Kit.
    is_preview=True shows a condensed version in the history section.
    """
    prefix = "" if not is_preview else "📋 "

    # ── Section A: Tools ──
    st.markdown(f"""
    <div class="kit-card">
        <h3>{prefix}🛠️ A. Your Recommended Free Tools</h3>
    </div>
    """, unsafe_allow_html=True)

    for tool in kit["tools"]:
        st.markdown(
            f"**{tool['name']}** — {tool['why']}  \n"
            f"<span class='tool-link'><a href='{tool['url']}' target='_blank'>→ {tool['url']}</a></span>",
            unsafe_allow_html=True,
        )
        st.markdown("---")

    # ── Section B: Prompts ──
    st.markdown("""
    <div class="kit-card">
        <h3>✍️ B. 3 Ready-to-Copy Starter Prompts</h3>
    </div>
    """, unsafe_allow_html=True)

    for p in kit["prompts"]:
        st.markdown(f"**{p['title']}**")
        st.markdown(
            f"<div class='prompt-box'>{p['text']}</div>",
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Section C: Safety Rules ──
    st.markdown("""
    <div class="kit-card">
        <h3>🛡️ C. 6 Safety Rules — Check These Off</h3>
    </div>
    """, unsafe_allow_html=True)

    if not is_preview:
        # Interactive checkboxes in the live kit
        all_checked = True
        for i, rule in enumerate(kit["safety_rules"]):
            checked = st.checkbox(rule, key=f"safety_{i}")
            if not checked:
                all_checked = False
        if all_checked:
            st.success("🎉 All safety rules checked — you're ready to build responsibly!")
    else:
        # Static list in history preview
        for rule in kit["safety_rules"]:
            st.markdown(f"☑️ {rule}")

    # ── Section D: Next Steps ──
    st.markdown("""
    <div class="kit-card">
        <h3>🚀 D. Your First 10 Minutes — Next Steps</h3>
    </div>
    """, unsafe_allow_html=True)

    for i, step in enumerate(kit["next_steps"], 1):
        st.markdown(f"**{i}.** {step}")


# ─────────────────────────────────────────────
# MAIN APP FLOW
# ─────────────────────────────────────────────

# ── Hero header ──
st.title("🤖 AI Agent Starter Kit")
st.markdown(
    "**Answer 5 quick questions** and get your personalised AI toolkit — "
    "free tools, ready-to-use prompts, and a clear action plan. No fluff."
)
st.markdown("---")

# ─────────────────────────────────────────────
# QUIZ SECTION
# ─────────────────────────────────────────────
total_q = len(QUESTIONS)
answered = len(st.session_state.answers)

# Progress bar
if answered > 0:
    st.progress(answered / total_q, text=f"Progress: {answered}/{total_q} questions answered")

# Render each question progressively
for i, q in enumerate(QUESTIONS):
    # Show question only if previous ones are answered
    if i > answered:
        break

    # If already answered, show as read-only summary
    if i < answered:
        st.markdown(
            f"✅ **Q{i+1}. {q['label']}**  \n"
            f"→ *{st.session_state.answers[q['key']]}*"
        )
        continue

    # Current unanswered question
    st.markdown(f"### Q{i+1} of {total_q}")
    st.markdown(f"**{q['label']}**")

    choice = st.radio(
        label=q["label"],
        options=q["options"],
        key=f"radio_{i}",
        label_visibility="collapsed",
    )

    if st.button(f"Next →", key=f"btn_{i}"):
        st.session_state.answers[q["key"]] = choice
        st.rerun()

    break   # Only show one question at a time

st.markdown("---")

# ─────────────────────────────────────────────
# GENERATE BUTTON — appears once all 5 answered
# ─────────────────────────────────────────────
if answered == total_q and not st.session_state.kit_generated:
    st.success("✅ All done! Your personalised kit is ready to generate.")
    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("✨ Generate My Personal Starter Kit"):
        with st.spinner("Building your custom kit..."):
            try:
                kit = generate_kit(st.session_state.answers)

                # Save to history (keep last 3)
                st.session_state.history.insert(0, kit)
                if len(st.session_state.history) > 3:
                    st.session_state.history = st.session_state.history[:3]

                st.session_state.current_kit = kit
                st.session_state.kit_generated = True
                st.rerun()

            except Exception as e:
                st.error(f"Something went wrong generating your kit: {e}")

# ─────────────────────────────────────────────
# KIT DISPLAY — shown after generation
# ─────────────────────────────────────────────
if st.session_state.kit_generated and hasattr(st.session_state, "current_kit"):
    kit = st.session_state.current_kit

    st.markdown("## 🎉 Your Personal AI Agent Starter Kit")
    st.info(
        f"Generated on {kit['generated_at']} · "
        f"Based on: **{kit['answers_snapshot']['Task']}** · "
        f"Goal: **{kit['answers_snapshot']['Goal']}**"
    )

    render_kit(kit)

    st.markdown("<br>", unsafe_allow_html=True)

    # Reset button — lets the user retake the quiz
    if st.button("🔄 Retake Quiz & Generate New Kit"):
        st.session_state.step = 0
        st.session_state.answers = {}
        st.session_state.kit_generated = False
        if hasattr(st.session_state, "current_kit"):
            del st.session_state.current_kit
        # Clear radio widget state
        for i in range(total_q):
            for pfx in [f"radio_{i}", f"btn_{i}"]:
                if pfx in st.session_state:
                    del st.session_state[pfx]
        st.rerun()

# ─────────────────────────────────────────────
# HISTORY SECTION — last 3 generated kits
# ─────────────────────────────────────────────
if st.session_state.history:
    st.markdown("---")
    st.markdown("## 📚 My Previous Kits")
    st.caption("Your last 3 generated kits — stored in this session.")

    # Skip index 0 if it's the kit currently on screen
    history_to_show = st.session_state.history[1:] if st.session_state.kit_generated else st.session_state.history

    if not history_to_show:
        st.caption("No previous kits yet — this is your first one!")
    else:
        for idx, old_kit in enumerate(history_to_show[:3]):
            snap = old_kit["answers_snapshot"]
            with st.expander(
                f"Kit #{idx+1} — {snap['Task']} · {snap['Goal']} · {old_kit['generated_at']}",
                expanded=False,
            ):
                render_kit(old_kit, is_preview=True)

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown(
    "<div class='footer'>"
    "Built by a solo founder in Fes, Morocco – March 2026 🇲🇦<br>"
    "Made with ❤️ and <a href='https://streamlit.io' target='_blank'>Streamlit</a>"
    "</div>",
    unsafe_allow_html=True,
)