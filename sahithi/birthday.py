import streamlit as st
from datetime import date

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Birthday Countdown",
    page_icon="🎂",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Purple Background */
.stApp {
    background: linear-gradient(
        135deg,
        #e9d5ff,
        #c4b5fd,
        #a78bfa
    );
    background-attachment: fixed;
}

/* Main Title */
.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: bold;
    color: #4c1d95;
}

/* Developer Name */
.developer {
    text-align: center;
    font-size: 19px;
    color: #5b21b6;
    font-weight: bold;
}

/* Welcome Card */
.welcome-card {
    background: rgba(255, 255, 255, 0.80);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0px 8px 20px rgba(76, 29, 149, 0.20);
    margin-bottom: 25px;
}

/* Result Card */
.result-card {
    background: rgba(255, 255, 255, 0.85);
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0px 8px 25px rgba(76, 29, 149, 0.25);
    margin-top: 25px;
}

/* Countdown Number */
.countdown-number {
    font-size: 65px;
    font-weight: bold;
    color: #7c3aed;
}

/* Birthday Message */
.birthday-message {
    font-size: 22px;
    color: #5b21b6;
    font-weight: bold;
}

/* Footer */
.footer {
    text-align: center;
    background: rgba(255, 255, 255, 0.65);
    padding: 15px;
    border-radius: 20px;
    color: #4c1d95;
    font-weight: bold;
}

/* Button */
.stButton > button {
    width: 100%;
    border-radius: 15px;
    height: 52px;
    font-size: 18px;
    font-weight: bold;
    background: #7c3aed;
    color: white;
    border: none;
}

.stButton > button:hover {
    background: #6d28d9;
    color: white;
}

/* Input Labels */
label {
    font-size: 17px !important;
    font-weight: bold !important;
    color: #4c1d95 !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">🎂 Birthday Countdown</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="developer">Developed by sahithi</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- WELCOME CARD ----------------
st.markdown("""
<div class="welcome-card">

<h1>🎈 🎂 🎁</h1>

<h2 style="color:#5b21b6;">
Welcome to Your Birthday Countdown!
</h2>

<p style="font-size:18px; color:#6d28d9;">
Enter your details and find out how many days are left
until your special day.
</p>

</div>
""", unsafe_allow_html=True)


# ---------------- USER INPUT ----------------
name = st.text_input(
    "👤 Enter Your Name",
    placeholder="Enter your name..."
)

birthday = st.date_input(
    "🎂 Select Your Date of Birth",
    value=date(2000, 1, 1),
    max_value=date.today()
)


# ---------------- BUTTON ----------------
if st.button(
    "Start Birthday Countdown",
    use_container_width=True
):

    today = date.today()

    # Next Birthday
    try:
        next_birthday = date(
            today.year,
            birthday.month,
            birthday.day
        )
    except ValueError:
        next_birthday = date(today.year, 2, 28)

    # If Birthday Already Passed
    if next_birthday < today:

        try:
            next_birthday = date(
                today.year + 1,
                birthday.month,
                birthday.day
            )
        except ValueError:
            next_birthday = date(
                today.year + 1,
                2,
                28
            )

    # Days Remaining
    days_left = (next_birthday - today).days

    # Current Age
    age = (
        today.year
        - birthday.year
        - (
            (today.month, today.day)
            < (birthday.month, birthday.day)
        )
    )

    display_name = (
        name.strip()
        if name.strip()
        else "Birthday Star"
    )


    # ---------------- BIRTHDAY TODAY ----------------
    if days_left == 0:

        st.balloons()

        st.markdown(f"""
        <div class="result-card">

        <h1>🎂 Happy Birthday!</h1>

        <h1 style="color:#7c3aed;">
        {display_name}
        </h1>

        <p class="birthday-message">
        May your birthday be filled with happiness,
        love and beautiful memories.
        </p>

        <h2>🎈 Have a Wonderful Birthday!</h2>

        </div>
        """, unsafe_allow_html=True)


    # ---------------- COUNTDOWN ----------------
    else:

        next_age = age + 1

        st.markdown(f"""
        <div class="result-card">

        <h1>Hello, {display_name}!</h1>

        <p>Your birthday countdown has started.</p>

        <div class="countdown-number">
        {days_left}
        </div>

        <h2>Days To Go 🎂</h2>

        <p style="font-size:18px;">
        Your Next Birthday
        </p>

        <h2 style="color:#5b21b6;">
        {next_birthday.strftime('%A, %d %B %Y')}
        </h2>

        <p style="font-size:18px;">
        You will turn
        </p>

        <h2 style="color:#7c3aed;">
        {next_age} Years Old
        </h2>

        </div>
        """, unsafe_allow_html=True)


        # Progress Bar
        st.write("")
        st.subheader("🎂 Birthday Journey")

        progress = (
            365 - min(days_left, 365)
        ) / 365

        st.progress(progress)


        # Special Messages
        if days_left <= 7:

            st.success(
                "Your birthday is almost here! 🎉"
            )

        elif days_left <= 30:

            st.info(
                "Less than one month to go! 🎈"
            )

        elif days_left <= 100:

            st.info(
                "Your special day is getting closer!"
            )

        else:

            st.info(
                "Every day brings you closer "
                "to your special day."
            )


# ---------------- FOOTER ----------------
st.write("")
st.markdown("---")

st.markdown("""
<div class="footer">

🎂 Birthday Countdown Application

<br><br>

👩‍💻 Developed by <strong>sahithi</strong>

<br><br>

Keep Smiling • Keep Celebrating

</div>
""", unsafe_allow_html=True)