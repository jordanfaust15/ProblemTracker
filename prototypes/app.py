import streamlit as st
import json
from pathlib import Path
from datetime import datetime

# Data file path
DATA_FILE = Path(__file__).parent / "problems.json"


def load_problems():
    """Load problems from JSON file."""
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save_problems(problems):
    """Save problems to JSON file."""
    DATA_FILE.write_text(json.dumps(problems, indent=2))


# Page config
st.set_page_config(page_title="Problem Tracker", page_icon="💡")
st.title("💡 Problem Tracker")
st.caption("Capture everyday frustrations → Find startup ideas")

# Load existing problems
problems = load_problems()

# --- Add New Problem ---
st.header("Add a Problem")

with st.form("new_problem", clear_on_submit=True):
    title = st.text_input("Problem Title", placeholder="e.g., Hard to find parking downtown")
    description = st.text_area(
        "Description",
        placeholder="What happened? Why was it frustrating?",
        height=100
    )
    frequency = st.select_slider(
        "How often does this happen?",
        options=["Rarely", "Monthly", "Weekly", "Daily", "Constantly"],
        value="Weekly"
    )

    submitted = st.form_submit_button("Save Problem", type="primary")

    if submitted and title:
        new_problem = {
            "id": len(problems) + 1,
            "title": title,
            "description": description,
            "frequency": frequency,
            "created_at": datetime.now().isoformat()
        }
        problems.append(new_problem)
        save_problems(problems)
        st.success(f"Saved: {title}")
        st.rerun()

# --- Problem List ---
st.header(f"My Problems ({len(problems)})")

if not problems:
    st.info("No problems yet. Start noticing friction in your daily life!")
else:
    for problem in reversed(problems):  # Show newest first
        with st.container(border=True):
            col1, col2 = st.columns([4, 1])
            with col1:
                st.subheader(problem["title"])
                if problem.get("description"):
                    st.write(problem["description"])
            with col2:
                st.metric("Frequency", problem["frequency"])

            # Delete button
            if st.button("🗑️ Delete", key=f"del_{problem['id']}"):
                problems = [p for p in problems if p["id"] != problem["id"]]
                save_problems(problems)
                st.rerun()
