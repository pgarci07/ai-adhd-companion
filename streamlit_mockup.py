import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="ADHD AI Companion",
    page_icon="🧠",
    layout="wide",
)

# -----------------------------
# SIMPLE STABLE STYLING
# -----------------------------
st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    div[data-testid="stMetric"] {
        background-color: #ffffff;
        border: 1px solid #e8edf5;
        padding: 12px;
        border-radius: 14px;
    }

    .soft-card {
        background: #ffffff;
        border: 1px solid #e8edf5;
        border-radius: 16px;
        padding: 16px 18px;
        margin-bottom: 12px;
    }

    .ai-card {
        background: #eef4ff;
        border: 1px solid #d8e6ff;
        border-left: 6px solid #5b8cff;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 12px;
    }

    .section-title {
        margin-top: 0.5rem;
        margin-bottom: 0.75rem;
        font-weight: 700;
        font-size: 1.05rem;
    }

    .small-muted {
        color: #667085;
        font-size: 0.92rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🧠 ADHD Companion")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Tasks", "Create Task", "AI Companion", "Preferences"],
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Profile**")
st.sidebar.write("Alex – Procrastinator")

st.sidebar.markdown("**Current State**")
st.sidebar.success("⚡ Distracted")

st.sidebar.markdown("**Adaptive mode**")
st.sidebar.toggle("Enabled", value=True, disabled=True)

st.sidebar.markdown("---")
st.sidebar.caption("Prototype teaser UI")

# -----------------------------
# MOCK DATA
# -----------------------------
tasks = pd.DataFrame(
    {
        "Task": [
            "Write Machine Learning essay",
            "Send email to tutor",
            "Clean kitchen",
            "Study neural networks",
        ],
        "Priority": ["High", "Medium", "Low", "High"],
        "Status": ["Open", "Open", "Open", "Delayed"],
        "Delay": [2, 0, 1, 3],
        "Energy": ["Medium", "Low", "Low", "High"],
    }
)

# -----------------------------
# HELPER TO DRAW A TASK CARD
# -----------------------------
def render_task_card(task, priority, status, delay, energy):
    st.markdown(
        f"""
        <div class="soft-card">
            <div style="font-weight:700; font-size:1rem;">{task}</div>
            <div class="small-muted">
                Priority: {priority} &nbsp; | &nbsp;
                Status: {status} &nbsp; | &nbsp;
                Delay count: {delay} &nbsp; | &nbsp;
                Energy: {energy}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# -----------------------------
# DASHBOARD
# -----------------------------
if page == "Dashboard":
    st.title("👋 Good morning Alex")
    st.write("Let’s focus on **small wins today**.")

    c1, c2, c3 = st.columns(3)
    c1.metric("Tasks Today", "4")
    c2.metric("Completed", "1")
    c3.metric("Focus Streak", "2 days")

    st.markdown("### 🎯 Today's Focus")
    st.caption("Inspired by low-clutter ADHD-friendly dashboards and top-3 prioritisation.")

    focus = tasks.head(3)
    for _, row in focus.iterrows():
        render_task_card(
            row["Task"],
            row["Priority"],
            row["Status"],
            row["Delay"],
            row["Energy"],
        )

    left, right = st.columns([1.4, 1])

    with left:
        st.markdown("### 🤖 AI Suggestion")
        st.markdown(
            """
            <div class="ai-card">
                <div style="font-weight:700; margin-bottom:8px;">Adaptive nudge</div>
                This task has been delayed several times.<br><br>
                Would you like help breaking it into smaller steps?
            </div>
            """,
            unsafe_allow_html=True,
        )

        b1, b2 = st.columns(2)
        b1.button("Break into micro-steps", use_container_width=True)
        b2.button("Maybe later", use_container_width=True)

    with right:
        st.markdown("### 🧩 Brain State")
        st.info("You look a bit distracted today. Keep tasks short and visible.")

        st.markdown("### ⏱ Suggested Next Action")
        st.success("Send email to tutor — estimated time: 5 minutes")

# -----------------------------
# TASKS
# -----------------------------
elif page == "Tasks":
    st.title("📋 Task List")
    st.write("All your current tasks in one place.")

    t1, t2 = st.columns([1.35, 1])

    with t1:
        st.markdown("### Current Tasks")
        for i, row in tasks.iterrows():
            render_task_card(
                row["Task"],
                row["Priority"],
                row["Status"],
                row["Delay"],
                row["Energy"],
            )

            c1, c2, c3 = st.columns(3)
            c1.button("Start", key=f"start_{i}", use_container_width=True)
            c2.button("Delay", key=f"delay_{i}", use_container_width=True)
            c3.button("Done", key=f"done_{i}", use_container_width=True)

    with t2:
        st.markdown("### Focus Filters")
        st.selectbox("View", ["All tasks", "High priority", "Low effort", "Delayed tasks"])
        st.selectbox("Sort by", ["Priority", "Delay count", "Deadline", "Energy needed"])

        st.markdown("### Daily Overview")
        st.dataframe(
            tasks[["Task", "Priority", "Status", "Delay"]],
            use_container_width=True,
            hide_index=True,
        )

# -----------------------------
# CREATE TASK
# -----------------------------
elif page == "Create Task":
    st.title("➕ Create New Task")
    st.write("Add something small, clear, and achievable.")

    left, right = st.columns([1.2, 1])

    with left:
        with st.form("task_form"):
            name = st.text_input("Task description", placeholder="e.g. Finish database diagram")
            details = st.text_area("Optional notes", placeholder="What exactly needs to be done?")
            c1, c2 = st.columns(2)

            with c1:
                priority = st.selectbox("Priority", ["Low", "Medium", "High"])
                urgency = st.selectbox("Urgency", ["Low", "Medium", "High"])

            with c2:
                energy = st.selectbox("Energy required", ["Low", "Medium", "High"])
                duration = st.slider("Estimated duration (minutes)", 5, 180, 30)

            deadline = st.date_input("Deadline", value=date.today())
            recurring = st.selectbox("Recurrence", ["None", "Daily", "Weekly", "Monthly"])

            st.form_submit_button("Create task", use_container_width=True)

    with right:
        st.markdown("### 💡 AI Assistance")
        st.info("If the task feels overwhelming, the AI can help break it into smaller steps.")

        st.button("Generate micro-steps", use_container_width=True)

        st.markdown("### Example micro-steps")
        st.markdown(
            """
            - Open the document  
            - Write the title  
            - Draft the introduction  
            - Add one reference  
            """
        )

        st.markdown("### 🧠 Brain dump")
        st.text_area(
            "Quick capture",
            placeholder="Dump messy thoughts here and let the AI structure them later...",
            height=150,
        )

# -----------------------------
# AI COMPANION
# -----------------------------
elif page == "AI Companion":
    st.title("🤖 AI Companion")
    st.write("Supportive, brief, and adapted to the user’s current state.")

    with st.chat_message("assistant"):
        st.write("Hi Alex. What are you struggling with today?")

    with st.chat_message("user"):
        st.write("I can’t start my essay.")

    with st.chat_message("assistant"):
        st.write(
            "That’s okay. Let’s make it smaller.\n\n"
            "Try writing just **one sentence** for the introduction."
        )

    with st.chat_message("assistant"):
        st.write("Do you want me to break the essay into 4 tiny steps?")

    st.chat_input("Tell me what’s on your mind")

    st.markdown("### Suggested prompts")
    p1, p2, p3 = st.columns(3)
    p1.button("Help me start", use_container_width=True)
    p2.button("Break this task down", use_container_width=True)
    p3.button("I feel overwhelmed", use_container_width=True)

# -----------------------------
# PREFERENCES
# -----------------------------
elif page == "Preferences":
    st.title("⚙ Preferences")

    left, right = st.columns([1.1, 1])

    with left:
        st.markdown("### User Profile")
        st.selectbox(
            "ADHD Profile",
            ["Procrastinator", "Overwhelmed Planner", "Hyperfocus"],
        )

        st.selectbox(
            "Current State",
            ["Frozen", "Distracted", "Optimizer", "Recovery"],
        )

        st.markdown("### Adaptive Settings")
        st.toggle("Adaptive mode", value=True)
        st.slider("Delay threshold", 1, 5, 3)
        st.slider("Reminder frequency", 1, 10, 5)
        st.slider("Max visible tasks on dashboard", 1, 5, 3)

        st.button("Save settings", use_container_width=True)

    with right:
        st.markdown("### Personalisation Preview")
        st.success("Profile: Procrastinator")
        st.info("UI style: simple, low-pressure, short prompts")
        st.warning("State today: Distracted → reduce visible choices")

        st.markdown("### Notification Tone")
        st.radio(
            "Preferred tone",
            ["Very gentle", "Supportive", "Direct but calm"],
            index=1,
        )

        st.markdown("### Future features")
        st.checkbox("Voice support", value=False, disabled=True)
        st.checkbox("Calendar sync", value=False, disabled=True)
        st.checkbox("Body doubling mode", value=False, disabled=True)