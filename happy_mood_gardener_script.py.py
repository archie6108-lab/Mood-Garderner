import streamlit as st
import json
import os
from datetime import datetime

# ---------------------------
# Config
# ---------------------------
st.set_page_config(page_title="Mood Gardener — Emotional Diary", page_icon="🌿", layout="wide")

DATA_DIR = "mood_diaries"
os.makedirs(DATA_DIR, exist_ok=True)

EMOTIONS = {
    "Happy": {"color": "#FFE97F", "emoji": "🌞", "message": "Your joy lights up the garden with blooming sunflowers!"},
    "Sad": {"color": "#A9B7C0", "emoji": "🌧️", "message": "It's okay to feel low — the garden still grows."},
    "Angry": {"color": "#FF6F61", "emoji": "🔥", "message": "Channel the heat into something powerful."},
    "Furious": {"color": "#B22222", "emoji": "💢", "message": "Breathe. This storm will pass."},
    "Jealous": {"color": "#98FB98", "emoji": "💚", "message": "Nurture your own flowers — they will bloom."},
    "Romantic": {"color": "#FFC0CB", "emoji": "💖", "message": "The garden glows under your warm feelings."},
}

# ---------------------------
# Helper functions
# ---------------------------
def diary_path(mood_name: str) -> str:
    """Return the path to the mood's JSON diary file."""
    safe_name = mood_name.lower().replace(" ", "_")
    return os.path.join(DATA_DIR, f"{safe_name}.json")


def load_diary(mood_name: str):
    """Load diary entries for the given mood."""
    path = diary_path(mood_name)
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def save_diary_entry(mood_name: str, text: str):
    """Append a diary entry with timestamp to the mood's JSON file."""
    entries = load_diary(mood_name)
    timestamp = datetime.now().strftime("%d %B %Y, %I:%M %p")
    entries.append({"date": timestamp, "text": text})
    path = diary_path(mood_name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=4)

# ---------------------------
# Page header
# ---------------------------
st.markdown("<h1 style='text-align:center;'>🌿 Mood Gardener — Emotional Diary</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Choose a mood, write what happened, and save it to your mood diary.</p>", unsafe_allow_html=True)
st.write("")

# ---------------------------
# Choose mood and write
# ---------------------------
selected_mood = st.selectbox("✨ Choose your mood today:", options=["Select..."] + list(EMOTIONS.keys()))

if selected_mood != "Select...":
    theme = EMOTIONS[selected_mood]

    # Background + style adjustments
    st.markdown(
        f"""
        <style>
        [data-testid="stAppViewContainer"] {{
            background-color: {theme['color']};
            background-size: cover;
            background-position: center;
        }}
        h1, h2, h3, p, label {{
            color: #2E2E2E !important;
        }}
        /* Dark textbox with white text */
        .stTextArea textarea {{
            background-color: #000000 !important;
            color: white !important;
            border: 1px solid white !important;
            border-radius: 12px;
            font-size: 16px;
        }}
        /* Brighter Save button */
        div.stButton > button:first-child {{
            background-color: #FFD700 !important;
            color: black !important;
            font-weight: bold;
            border-radius: 12px;
            border: 1px solid #000;
            transition: all 0.3s ease;
        }}
        div.stButton > button:first-child:hover {{
            background-color: #fff700 !important;
            transform: scale(1.05);
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(f"<h2 style='text-align:center;'>{theme['emoji']} {selected_mood} Mood</h2>", unsafe_allow_html=True)
    st.write("")

    diary_text = st.text_area(
        f"🪴 What happened so lately while you felt {selected_mood.lower()}?",
        placeholder="Write freely about your experience today...",
        height=160,
    )

    if st.button("🌱 Save to My Diary"):
        if diary_text.strip():
            save_diary_entry(selected_mood, diary_text.strip())
            st.success("Entry saved successfully! 🌼")

            # Animations
            if selected_mood == "Happy":
                try:
                    st.balloons()
                except Exception:
                    pass
            elif selected_mood == "Romantic":
                try:
                    st.snow()
                except Exception:
                    pass
        else:
            st.warning("Please write something before saving!")

st.markdown("---")

# ---------------------------
# Diary viewer (open any mood)
# ---------------------------
st.markdown("### 📔 Open any emotion diary below")
view_mood = st.selectbox("Choose a diary to view:", options=["Select..."] + list(EMOTIONS.keys()), key="view_mood_select")

if view_mood != "Select...":
    entries = load_diary(view_mood)
    st.markdown(f"## {EMOTIONS[view_mood]['emoji']} {view_mood} Diary")
    if not entries:
        st.info(f"No entries yet for {view_mood} — start writing to create memories 🌱")
    else:
        for entry in reversed(entries):
            date = entry.get("date", "Unknown Date")
            text = entry.get("text", "")
            st.markdown(
                f"""
                <div style="background-color:rgba(255,255,255,0.9); 
                            padding:14px; margin-bottom:12px; border-radius:12px; 
                            border-left:6px solid #444;">
                    <b style="color:#000; font-size:15px;">📅 {date}</b>
                    <p style="font-size:16px; color:#333; margin-top:6px;">{text}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.markdown("---")
st.caption("🗂️ Diaries are saved locally in the folder `mood_diaries/` as JSON files (one file per emotion).")
