import streamlit as st
import pandas as pd

# Local imports
from database import create_table
from journal_service import add_entry, get_entries, delete_entry
from analysis import mood_count
from utils.helper import format_date


# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="Journal App",
    page_icon="📓",
    layout="centered"
)

# -------------------------------
# Load Custom CSS
# -------------------------------
def load_css():
    with open("assets/styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -------------------------------
# Initialize Database
# -------------------------------
create_table()

# -------------------------------
# Sidebar Navigation
# -------------------------------
st.sidebar.title("📂 Navigation")
menu = ["Add Entry", "View Entries", "Analysis"]
choice = st.sidebar.radio("Go to", menu)

# -------------------------------
# Add Entry Page
# -------------------------------
if choice == "Add Entry":
    st.title("📓 New Journal Entry")

    content = st.text_area("What's on your mind?", height=200)

    mood = st.selectbox(
        "How are you feeling?",
        ["Happy 😊", "Sad 😢", "Neutral 😐", "Angry 😠", "Excited 🤩"]
    )

    if st.button("Save Entry"):
        if content.strip() == "":
            st.warning("Entry cannot be empty.")
        else:
            add_entry(content, mood)
            st.success("Entry saved successfully 💾")

# -------------------------------
# View Entries Page
# -------------------------------
elif choice == "View Entries":
    st.title("📖 Your Entries")

    entries = get_entries()

    if not entries:
        st.info("No entries yet. Start writing ✍️")
    else:
        for entry in entries:
            with st.container():
                st.markdown("---")

                st.subheader("📝 Entry")
                st.write(entry.content)

                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"😊 Mood: {entry.mood}")

                with col2:
                    st.write(f"🕒 {format_date(entry.created_at)}")

                if st.button("Delete", key=f"delete_{entry.id}"):
                    delete_entry(entry.id)
                    st.rerun()

# -------------------------------
# Analysis Page
# -------------------------------
elif choice == "Analysis":
    st.title("📊 Mood Analysis")

    entries = get_entries()

    if not entries:
        st.info("Not enough data to analyze yet.")
    else:
        mood_data = mood_count(entries)

        st.subheader("Mood Distribution")

        # Convert to lists


        df = pd.DataFrame({
            "Mood": list(mood_data.keys()),
            "Count": list(mood_data.values())
        })

        df.set_index("Mood", inplace=True)

        st.bar_chart(df)

        st.write("📌 Insight:")
        st.write("This shows how your moods are distributed over time.")