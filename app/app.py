import streamlit as st

st.set_page_config(page_title="Quiz Game", page_icon="🎮")

st.title("🎮 Fun Quiz 💜")

score = 0

# ---------------- QUESTIONS ----------------
st.header("💖 Would You Rather")

st.radio("1. Loved deeply or admired by many?",
         ["Loved deeply", "Admired by many"])

st.radio("2. Relive memory or create new?",
         ["Relive", "Create new"])

# ---------------- BTS ----------------
st.header("🎤 BTS")

b1 = st.radio("3. BTS debuted under?",
              ["SM Entertainment", "Big Hit Entertainment"])

b2 = st.radio("4. Leader?",
              ["RM", "Suga"])

# ---------------- F1 ----------------
st.header("🏎️ F1")

f1 = st.radio("5. F1 stands for?",
              ["Formula 1", "Fast 1"])

# ---------------- SUBMIT ----------------
if st.button("Submit 🎯"):

    score = 0

    if b1 == "Big Hit Entertainment":
        score += 1
    if b2 == "RM":
        score += 1
    if f1 == "Formula 1":
        score += 1

    st.subheader(f"Score: {score}")

    if score == 3:
        st.success("🏆 Champion")
    else:
        st.success("💜 Nice Try")
