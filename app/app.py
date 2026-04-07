import streamlit as st
import time

st.set_page_config(page_title="Aesthetic Quiz 💜", page_icon="🎮")

# ---------------- MUSIC ----------------
st.markdown("""
<audio autoplay loop>
  <source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" type="audio/mp3">
</audio>
""", unsafe_allow_html=True)

# ---------------- SESSION ----------------
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.start_time = time.time()

# ---------------- QUESTIONS ----------------
questions = [
    ("Loved deeply or admired by many?", ["Loved deeply", "Admired by many"], None),
    ("Relive memory or create new?", ["Relive", "Create new"], None),
    ("Late-night talks or morning walks?", ["Late-night", "Morning"], None),
    ("Letters or gifts?", ["Letters", "Gifts"], None),
    ("Travel or home?", ["Travel", "Home"], None),
    ("Rich or happy?", ["Rich", "Happy"], None),
    ("Small circle or many friends?", ["Small circle", "Many friends"], None),
    ("Movies or music?", ["Movies", "Music"], None),
    ("Early or late?", ["Early", "Late"], None),
    ("Risks or safe?", ["Risks", "Safe"], None),
    ("Different life or same life?", ["Different life", "Same life"], None),
    ("Afternoon or late-night movie?", ["Afternoon", "Late night"], None),
    ("Bungalow or penthouse?", ["Bungalow", "Penthouse"], None),
    ("Royden or Ansel?", ["Royden", "Ansel"], None),
    ("Ireland or New York?", ["Ireland", "New York"], None),
    ("What would Halle choose?", ["Tiramisu", "Cheesecake"], None),
    ("Halle’s preference?", ["Korean cuisine", "Italian cuisine"], None),

    ("BTS debuted under?", ["SM Entertainment", "Big Hit Entertainment"], "Big Hit Entertainment"),
    ("Leader?", ["RM", "Suga"], "RM"),
    ("Fandom name?", ["BLINK", "ARMY"], "ARMY"),
    ("Golden Maknae?", ["Jungkook", "Jimin"], "Jungkook"),
    ("First English single?", ["Butter", "Dynamite"], "Dynamite"),
    ("Who said 'I purple you'?", ["V", "Jin"], "V"),
    ("Members?", ["7", "8"], "7"),
    ("Rapper & producer?", ["Suga", "Jin"], "Suga"),
    ("Debut year?", ["2013", "2015"], "2013"),
    ("Worldwide Handsome?", ["Jin", "RM"], "Jin"),

    ("F1 stands for?", ["Formula 1", "Fast 1"], "Formula 1"),
    ("Drivers per team?", ["2", "3"], "2"),
    ("Race end flag?", ["Red flag", "Checkered flag"], "Checkered flag"),
    ("Greatest driver?", ["Max Verstappen", "Neymar"], "Max Verstappen"),
    ("Safety gear?", ["Racing suit & helmet", "Jacket & cap"], "Racing suit & helmet"),
]

TOTAL = len(questions)

# ---------------- TIMER ----------------
TOTAL_TIME = 180
time_left = int(TOTAL_TIME - (time.time() - st.session_state.start_time))

st.progress(st.session_state.q_index / TOTAL)
st.write(f"⏳ Time left: {max(time_left,0)}s")

# ---------------- QUIZ ----------------
if st.session_state.q_index < TOTAL:

    q, options, answer = questions[st.session_state.q_index]

    st.markdown(f"## Q{st.session_state.q_index + 1}: {q}")

    choice = st.radio("Choose one:", options, key=st.session_state.q_index)

    if st.button("Next ➡️"):

        # score only if answer exists
        if answer and choice == answer:
            st.session_state.score += 1

        st.session_state.q_index += 1

# ---------------- RESULT ----------------
else:
    st.title("🎉 Quiz Completed!")

    score = st.session_state.score
    st.subheader(f"Your Score: {score}")

    if score <= 10:
        st.success("💕 Soft Heart")
    elif score <= 20:
        st.success("👑 Main Character")
    else:
        st.success("🏆 Ultimate Champion")

    st.balloons()

    if st.button("Restart 🔄"):
        st.session_state.q_index = 0
        st.session_state.score = 0
        st.session_state.start_time = time.time()
