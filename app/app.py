import streamlit as st

st.set_page_config(page_title="Quiz Game", page_icon="🎮")

st.title("🎮 Choices & Champions 💜")

# ---------------- WOULD YOU RATHER ----------------
st.header("💖 Would You Rather")

st.radio("1. Loved deeply or admired by many?",
         ["Loved deeply", "Admired by many"])

st.radio("2. Relive memory or create new?",
         ["Relive", "Create new"])

st.radio("3. Late-night talks or morning walks?",
         ["Late-night", "Morning"])

# ---------------- BTS ----------------
st.header("🎤 BTS")

b1 = st.radio("4. BTS debuted under?",
              ["SM Entertainment", "Big Hit Entertainment"])

b2 = st.radio("5. Leader?",
              ["RM", "Suga"])

b3 = st.radio("6. Fandom name?",
              ["BLINK", "ARMY"])

# ---------------- F1 ----------------
st.header("🏎️ F1")

f1 = st.radio("7. F1 stands for?",
              ["Formula 1", "Fast 1"])

f2 = st.radio("8. Drivers per team?",
              ["2", "3"])

# ---------------- SUBMIT ----------------
if st.button("Submit 🎯"):

    score = 0

    if b1 == "Big Hit Entertainment":
        score += 1
    if b2 == "RM":
        score += 1
    if b3 == "ARMY":
        score += 1
    if f1 == "Formula 1":
        score += 1
    if f2 == "2":
        score += 1

    st.subheader(f"🎉 Score: {score}")

    if score == 5:
        st.success("🏆 Ultimate Champion")
    elif score >= 3:
        st.success("👑 Main Character")
    else:
        st.success("💜 Soft Heart")

    st.balloons()
