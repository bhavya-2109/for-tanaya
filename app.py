import streamlit as st
from datetime import date
import base64

st.set_page_config(page_title="For You ❤️", layout="centered")

# ---------- Helper to load images ----------
def get_base64_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# ---------- Session state ----------
if "page" not in st.session_state:
    st.session_state.page = "intro"

# ---------- INTRO PAGE ----------
if st.session_state.page == "intro":

    st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffb3c6, #ffc8dd);
}

.card {
    background: white;
    padding: 35px;
    border-radius: 24px;
    box-shadow: 0px 15px 40px rgba(0,0,0,0.3);
    text-align: center;
    max-width: 600px;
    margin: auto;
}
</style>
""", unsafe_allow_html=True)


    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.title("Before You Go Ahead 😌")
    st.write("Answer honestly. No cheating.")

    name = st.text_input("Your Name")
    dob = st.date_input(
        "Your Date of Birth",
        min_value=date(1995, 1, 1),
        max_value=date(2010, 12, 31),
        value=date(2003, 9, 28)
    )
    love = st.text_input("Name of the love of your life ❤️")

    if st.button("Continue"):
        if name.strip().lower() != "tanaya":
            st.error("Hmm… that doesn't seem right 👀")
        elif dob != date(2003, 9, 28):
            st.error("I think you know your birthday better than this 😏")
        elif love.strip().lower() != "bhavya":
            st.error("Wrong answer. Try again carefully 💗")
        else:
            st.session_state.page = "sorry"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ---------- SORRY PAGE ----------
elif st.session_state.page == "sorry":

    img1 = get_base64_image("assets/pic1.jpg")
    img2 = get_base64_image("assets/pic2.jpg")
    img3 = get_base64_image("assets/pic3.jpg")

    st.markdown(f"""
<style>
.stApp {{
    background: linear-gradient(135deg, #ffd6e8, #ffeaf4);
}}

.bg {{
    position: fixed;
    inset: 0;
    background-image:
        url("data:image/jpeg;base64,{img1}"),
        url("data:image/jpeg;base64,{img2}"),
        url("data:image/jpeg;base64,{img3}");
    background-size: 250px, 280px, 220px;
    background-position: top left, bottom right, center;
    background-repeat: no-repeat;
    opacity: 0.50;
    z-index: 0;
}}

.message-box {{
    background: rgba(255,255,255,0.92);
    padding: 45px;
    border-radius: 28px;
    text-align: center;
    box-shadow: 0px 20px 50px rgba(0,0,0,0.35);
    max-width: 650px;
    margin: auto;
    position: relative;
    z-index: 1;
}}

.title {{
    color: #ff4d6d;
    font-size: 36px;
    font-weight: 700;
}}

.text {{
    font-size: 18px;
    color: #333;
    line-height: 1.9;
    margin-top: 25px;
    white-space: pre-line;
}}
</style>

<div class="bg"></div>
""", unsafe_allow_html=True)


    st.markdown("<div class='message-box'>", unsafe_allow_html=True)
    st.markdown("<div class='title'>I’m Really Sorry ❤️</div>", unsafe_allow_html=True)

    # 👇 WRITE YOUR MESSAGE HERE
    sorry_message = """
    Hi Babygirl,
    
    see ik we did not meet today and u think that ur day was ruined so here i am trying to bring the smile back on 
    my baby's face🥹. I just want you to know that im really sorry for whatever happened today but also I don't
    want my baby to be sad aese cz i dont like that 🥹
   
    I promise abse aesa kabhi ill not do and will not make u feel bad about something like this. I promise k ye 
    upcoming week mein bhi will meet jyada and ye bandra bhi jaayege 🥹
    
    Bas all I want from you is to forgive me🥹 and talk to me achese so that we can love each other thoda🥹💗
    I LOVE YOU ALOTTT 💗💗💗

    
    """

    st.markdown(f"<div class='text'>{sorry_message}</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
