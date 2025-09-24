import streamlit as st

# ------------------ SETUP ------------------ #
st.set_page_config(page_title="WanderMatch", layout="centered")

st.title("🌍 WanderMatch")
st.subheader("Find your perfect travel destination based on your vibes!")

st.markdown("---")

# ------------------ USER FORM ------------------ #
with st.form("user_form"):
    name = st.text_input("👤 What's your name?")
    email = st.text_input("📧 Your email to send the match:")
    st.write("### 🤔 Answer a few quick questions:")

    q1 = st.radio("1️⃣ How do you usually spend weekends?", 
                  ["Reading or relaxing at home", "Hiking or outdoor activities", "Partying and meeting people"])

    q2 = st.radio("2️⃣ Pick a preferred climate:", 
                  ["Snowy & Cold", "Sunny & Tropical", "Cool & Breezy"])

    q3 = st.radio("3️⃣ You’re handed two free tickets, you’d go to:", 
                  ["A peaceful hill station", "A bustling city", "A quiet beach"])

    q4 = st.radio("4️⃣ What describes you best today?", 
                  ["I want peace", "I feel adventurous", "I want fun & people"])

    submitted = st.form_submit_button("🔍 Find My Destination")

# ------------------ LOGIC ------------------ #
if submitted:
    if not name.strip() or not email.strip():
        st.error("Please enter both your name and email.")
    else:
        # Score mood type
        mood_score = {
            "peace": 0,
            "adventure": 0,
            "fun": 0
        }

        # Simple scoring logic
        if q1 == "Reading or relaxing at home": mood_score["peace"] += 1
        if q1 == "Hiking or outdoor activities": mood_score["adventure"] += 1
        if q1 == "Partying and meeting people": mood_score["fun"] += 1

        if q2 == "Snowy & Cold": mood_score["peace"] += 1
        if q2 == "Sunny & Tropical": mood_score["fun"] += 1
        if q2 == "Cool & Breezy": mood_score["adventure"] += 1

        if q3 == "A peaceful hill station": mood_score["peace"] += 1
        if q3 == "A bustling city": mood_score["fun"] += 1
        if q3 == "A quiet beach": mood_score["peace"] += 1

        if q4 == "I want peace": mood_score["peace"] += 1
        if q4 == "I feel adventurous": mood_score["adventure"] += 1
        if q4 == "I want fun & people": mood_score["fun"] += 1

        # Decide mood
        mood_type = max(mood_score, key=mood_score.get)

        # Destination suggestion
        if mood_type == "peace":
            destination = "Manali, Himachal Pradesh 🏔️"
            roadmap = [
                "Day 1: Arrival & check-in at riverside stay",
                "Day 2: Visit Solang Valley & relax at Old Manali cafes",
                "Day 3: Meditation & yoga retreat",
                "Day 4: Local market & return"
            ]
        elif mood_type == "adventure":
            destination = "Rishikesh, Uttarakhand 🧗‍♂️"
            roadmap = [
                "Day 1: Arrival & Ganga Aarti",
                "Day 2: River rafting & cliff jumping",
                "Day 3: Trek to Neer Garh waterfall",
                "Day 4: Yoga session & return"
            ]
        else:
            destination = "Goa 🎉🏖️"
            roadmap = [
                "Day 1: Beach hopping (Baga, Anjuna)",
                "Day 2: Water sports & cruise party",
                "Day 3: Explore forts & nightclubs",
                "Day 4: Local shopping & chill at beach shack"
            ]

        # ------------------ OUTPUT ------------------ #
        st.success(f"🌟 Hi {name}! Based on your vibes, your perfect travel match is:")
        st.header(destination)

        st.subheader("🧭 Suggested 4-Day Itinerary:")
        for i, item in enumerate(roadmap, 1):
            st.markdown(f"**Day {i}**: {item}")

        st.markdown("---")
        st.info("📩 We'll send this match to your email soon!")

