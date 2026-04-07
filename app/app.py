import streamlit as st
import time

st.set_page_config(page_title="Choices & Champions", page_icon="🎮")

st.title("🎮 Choices & Champions 💜")
st.markdown("### Answer all questions before time runs out ⏳")

# ---------------- TIMER ----------------
TOTAL_TIME = 120  # seconds

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

time_elapsed = int(time.time() - st.session_state.start_time)
time_left = max(TOTAL_TIME - time_elapsed, 0)

st.progress(time_left / TOTAL_TIME)
st.write(f"⏳ Time Left: {time_left} seconds")

# ---------------- QUESTIONS ----------------
score = 0

# WOULD YOU RATHER
st.header("💖 Would You Rather")

st.radio("1. Loved deeply or admired by many?", ["Loved deeply", "Admired by many"])
st.radio("2. Relive memory or create new?", ["Relive", "Create new"])
st.radio("3. Late-night talks or morning walks?", ["Late-night", "Morning"])
st.radio("4. Letters or gifts?", ["Letters", "Gifts"])
st.radio("5. Travel or home?", ["Travel", "Home"])
st.radio("6. Rich or happy?", ["Rich", "Happy"])
st.radio("7. Small circle or many friends?", ["Small circle", "Many friends"])
st.radio("8. Movies or music?", ["Movies", "Music"])
st.radio("9. Early or late?", ["Early", "Late"])
st.radio("10. Risks or safe?", ["Risks", "Safe"])
st.radio("11. Different life or same life?", ["Different life", "Same life"])
st.radio("12. Afternoon or late-night movie?", ["Afternoon", "Late night"])
st.radio("13. Bungalow or penthouse?", ["Bungalow", "Penthouse"])
st.radio("14. Royden or Ansel?", ["Royden", "Ansel"])
st.radio("15. Ireland or New York?", ["Ireland", "New York"])

# HALLE
st.header("🎂 Halle Special")

st.radio("16. What would Halle choose?", ["Tiramisu", "Cheesecake"])
st.radio("17. Halle’s preference?", ["Korean cuisine", "Italian cuisine"])

# BTS
st.header("🎤 BTS")

b1 = st.radio("18. BTS debuted under?", ["SM Entertainment", "Big Hit Entertainment"])
b2 = st.radio("19. Leader?", ["RM", "Suga"])
b3 = st.radio("20. Fandom name?", ["BLINK", "ARMY"])
b4 = st.radio("21. Golden Maknae?", ["Jungkook", "Jimin"])
b5 = st.radio("22. First English single?", ["Butter", "Dynamite"])
b6 = st.radio("23. Who said 'I purple you'?", ["V", "Jin"])
b7 = st.radio("24. Members?", ["7", "8"])
b8 = st.radio("25. Rapper & producer?", ["Suga", "Jin"])
b9 = st.radio("26. Debut year?", ["2013", "2015"])
b10 = st.radio("27. Worldwide Handsome?", ["Jin", "RM"])

# F1
st.header("🏎️ F1")

f1 = st.radio("28. F1 stands for?", ["Formula 1", "Fast 1"])
f2 = st.radio("29. Drivers per team?", ["2", "3"])
f3 = st.radio("30. Race end flag?", ["Red flag", "Checkered flag"])
f4 = st.radio("31. Greatest driver?", ["Max Verstappen", "Neymar"])
f5 = st.radio("32. Safety gear?", ["Racing suit & helmet", "Jacket & cap"])

# ---------------- SUBMIT ----------------
if st.button("Submit 🎯") or time_left == 0:

    score = 0

    # BTS scoring
    if b1 == "Big Hit Entertainment": score += 2
    if b2 == "RM": score += 2
    if b3 == "ARMY": score += 2
    if b4 == "Jungkook": score += 2
    if b5 == "Dynamite": score += 2
    if b6 == "V": score += 2
    if b7 == "7": score += 2
    if b8 == "Suga": score += 2
    if b9 == "2013": score += 2
    if b10 == "Jin": score += 2

    # F1 scoring
    if f1 == "Formula 1": score += 3
    if f2 == "2": score += 3
    if f3 == "Checkered flag": score += 3
    if f4 == "Max Verstappen": score += 3
    if f5 == "Racing suit & helmet": score += 3

    st.subheader(f"🎉 Your Score: {score}")

    if score <= 20:
        st.success("💕 Soft Heart")
    elif score <= 40:
        st.success("👑 Main Character")
    else:
        st.success("🏆 Ultimate Champion")

    st.balloons()
