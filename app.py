import streamlit as st
import pandas as pd
import pickle
import time
import base64

st.set_page_config(page_title="Insurance RPG Arena", layout="wide")

model = pickle.load(open("model.pkl", "rb"))

st.markdown("""
<style>

.stApp {
    background: radial-gradient(circle at top, #020617, #000000);
    color: white;
    overflow-x: hidden;
}

/* TITLE */
.title {
    text-align:center;
    font-size:50px;
    font-weight:900;
    color:#00f5ff;
    text-shadow: 0 0 20px #00f5ff, 0 0 40px #0066ff;
}

/* CARD */
.card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(0,245,255,0.2);
    padding: 20px;
    border-radius: 20px;
    backdrop-filter: blur(15px);
    box-shadow: 0 0 25px rgba(0,245,255,0.1);
}

/* BUTTON */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg,#00f5ff,#0066ff);
    color: white;
    font-size: 18px;
    border-radius: 12px;
    border: none;
    box-shadow: 0 0 25px #00f5ff;
}

/* RESULT ANIMATION */
.result {
    font-size: 34px;
    text-align: center;
    font-weight: bold;
    animation: glow 1s infinite alternate;
}

@keyframes glow {
    from { transform: scale(1); opacity: 0.7; }
    to { transform: scale(1.08); opacity: 1; }
}

/* SMOKE EFFECT */
.smoke {
    position: fixed;
    top:0;
    left:0;
    width:100%;
    height:100%;
    background: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSo6ZXP90IYu3mC5nL_1omeW1jgyWsP1YXDocnjzv6C&s");
    background-size: cover;
    opacity: 0.08;
    pointer-events: none;
}
</style>

<div class="smoke"></div>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>⚔ INSURANCE RPG ARENA ⚔</div>", unsafe_allow_html=True)
st.write("🔥 Fight against the Insurance Boss and see your fate!")

col1, col2 = st.columns(2)

with col1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("🧍 PLAYER STATS")

    age = st.number_input("🎂 Age", 18, 100)
    sex = st.selectbox("🧍 Gender", ["male", "female"])
    bmi = st.number_input("⚖ BMI", 10.0, 50.0)
    children = st.number_input("👶 Children", 0, 10)
    smoker = st.selectbox("🚬 Smoker", ["yes", "no"])
    region = st.selectbox("🌍 Region", ["southwest", "southeast", "northwest", "northeast"])

    fight = st.button("⚔ ATTACK INSURANCE BOSS")

    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("💀 INSURANCE BOSS HP")

    if fight:

        with st.spinner("🧠 AI is calculating damage..."):
            time.sleep(2)

        input_data = pd.DataFrame([[
            age, sex, bmi, children, smoker, region
        ]], columns=["age","sex","bmi","children","smoker","region"])

        result = model.predict(input_data)[0]
        result = max(0, result)
        boss_hp = max(0, min(int(result/100),100))

        st.write("🔥 Boss HP (Insurance Cost Damage System)")

        st.progress(boss_hp)

        if result < 8000:
            rank = "🥉 Bronze Warrior"
            xp = 100
            color = "green"
        elif result < 20000:
            rank = "🥈 Silver Knight"
            xp = 300
            color = "orange"
        else:
            rank = "💎 Diamond Legend"
            xp = 500
            color = "red"

        st.markdown(f"<h2 style='color:{color}; text-align:center;'>{rank}</h2>", unsafe_allow_html=True)

        st.markdown(f"""
        <div class='result'>
        💰 DAMAGE DEALT: ₹ {result:.2f}
        </div>
        """, unsafe_allow_html=True)

        st.write(f"⭐ XP Earned: {xp}")

        st.markdown("""
        <audio autoplay>
        <source src="https://www.myinstants.com/media/sounds/mixkit-arcade-game-jump-coin-216.wav" type="audio/wav">
        </audio>
        """, unsafe_allow_html=True)

    else:
        st.info("⚔ Enter stats and attack the boss!")

    st.markdown("</div>", unsafe_allow_html=True)