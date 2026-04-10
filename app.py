import streamlit as st
import pickle
import pandas as pd
import numpy as np

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Cricket Score Predictor", page_icon="🏏", layout="wide")

# ---------------- CUSTOM CSS (GLASS UI) ----------------
st.markdown(
    """
<style>
.main {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

.block-container {
    padding: 2rem;
}

div.stButton > button {
    background: linear-gradient(90deg, #00FFAA, #00CCFF);
    color: black;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
}

.glass-card {
    backdrop-filter: blur(10px);
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.1);
}
</style>
""",
    unsafe_allow_html=True,
)


# ---------------- LOAD MODELS ----------------
@st.cache_resource
def load_model(path):
    return pickle.load(open(path, "rb"))


# ---------------- TEAM LISTS ----------------
international_teams = [
    "Australia",
    "India",
    "Bangladesh",
    "New Zealand",
    "South Africa",
    "England",
    "West Indies",
    "Afghanistan",
    "Pakistan",
    "Sri Lanka",
]

# ---------------- MANUAL CITIES ----------------
cities = sorted(
    [
        "Melbourne",
        "Sydney",
        "Brisbane",
        "Perth",
        "Assam",
        "Adelaide",
        "Auckland",
        "Wellington",
        "Christchurch",
        "London",
        "Manchester",
        "Nottingham",
        "Dubai",
        "Abu Dhabi",
        "Sharjah",
        "Mumbai",
        "Delhi",
        "Kolkata",
        "Chennai",
        "Bengaluru",
        "Hyderabad",
        "Jaipur",
        "Lucknow",
        "Ahmedabad",
        "Cape Town",
        "Johannesburg",
        "Durban",
        "Karachi",
        "Lahore",
        "Rawalpindi",
        "Colombo",
        "Kandy",
        "Mirpur",
        "Dublin",
        "Harare",
    ]
)

# ---------------- VENUES ----------------
venues = sorted(
    [
        "Melbourne Cricket Ground",
        "Barsapara Cricket Stadium",
        "Sydney Cricket Ground",
        "Brisbane Cricket Ground",
        "Perth Stadium",
        "Adelaide Oval",
        "Eden Park",
        "Lord's",
        "The Oval",
        "Old Trafford",
        "Trent Bridge",
        "Dubai International Cricket Stadium",
        "Sheikh Zayed Stadium",
        "Sharjah Cricket Stadium",
        "Wankhede Stadium",
        "M Chinnaswamy Stadium",
        "Eden Gardens",
        "Firoz Shah Kotla",
        "Chepauk Stadium",
        "Narendra Modi Stadium",
        "Rajiv Gandhi International Stadium",
        "Sawai Mansingh Stadium",
        "Newlands",
        "Wanderers Stadium",
        "Kingsmead",
        "Gaddafi Stadium",
        "National Stadium Karachi",
        "R Premadasa Stadium",
        "Pallekele International Stadium",
        "Shere Bangla National Stadium",
        "Harare Sports Club",
    ]
)

# ---------------- City Wise Stadium ----------------
city_venue_map = {
    "Melbourne": ["Melbourne Cricket Ground"],
    "Sydney": ["Sydney Cricket Ground"],
    "Brisbane": ["Brisbane Cricket Ground"],
    "Perth": ["Perth Stadium"],
    "Adelaide": ["Adelaide Oval"],
    "Auckland": ["Eden Park"],
    "Wellington": ["Sky Stadium"],
    "Christchurch": ["Eden Park"],
    "London": ["Lord's", "The Oval"],
    "Manchester": ["Old Trafford"],
    "Nottingham": ["Trent Bridge"],
    "Dubai": ["Dubai International Cricket Stadium"],
    "Abu Dhabi": ["Sheikh Zayed Stadium"],
    "Sharjah": ["Sharjah Cricket Stadium"],
    "Mumbai": ["Wankhede Stadium"],
    "Bengaluru": ["M Chinnaswamy Stadium"],
    "Kolkata": ["Eden Gardens"],
    "Delhi": ["Firoz Shah Kotla"],
    "Chennai": ["Chepauk Stadium"],
    "Ahmedabad": ["Narendra Modi Stadium"],
    "Hyderabad": ["Rajiv Gandhi International Stadium"],
    "Jaipur": ["Sawai Mansingh Stadium"],
    "Cape Town": ["Newlands"],
    "Johannesburg": ["Wanderers Stadium"],
    "Durban": ["Kingsmead"],
    "Karachi": ["National Stadium Karachi"],
    "Lahore": ["Gaddafi Stadium"],
    "Rawalpindi": ["Gaddafi Stadium"],
    "Colombo": ["R Premadasa Stadium"],
    "Kandy": ["Pallekele International Stadium"],
    "Mirpur": ["Shere Bangla National Stadium"],
    "Harare": ["Harare Sports Club"],
    "Assam": ["Barsapara Cricket Stadium"],
}

# ------------------ IPL Teams and Cities --------------
ipl_teams = [
    "Sunrisers Hyderabad",
    "Mumbai Indians",
    "Royal Challengers Bangalore",
    "Kolkata Knight Riders",
    "Punjab Kings",
    "Chennai Super Kings",
    "Rajasthan Royals",
    "Delhi Capitals",
    "Gujarat Titans",
    "Lucknow Super Giants",
]

ipl_cities = sorted(
    [
        "Assam",
        "Mumbai",
        "Delhi",
        "Kolkata",
        "Chennai",
        "Bengaluru",
        "Hyderabad",
        "Jaipur",
        "Lucknow",
        "Ahmedabad",
        "Chandigarh",
        "Dharmshala",
    ]
)

ipl_venues = sorted(
    [
        "Barsapara Cricket Stadium",
        "Sawai Mansingh Stadium",
        "Wankhede Stadium",
        "M Chinnaswamy Stadium",
        "Eden Gardens",
        "Firoz Shah Kotla",
        "Chepauk Stadium",
        "Narendra Modi Stadium",
        "Rajiv Gandhi International Stadium",
        "Maharaja Yadavindra Singh International Cricket Stadium in Mullanpur"
        "Himachal Pradesh Cricket Association Stadium",
    ]
)

ipl_city_venue_map = {
    "Mumbai": ["Wankhede Stadium"],
    "Bengaluru": ["M Chinnaswamy Stadium"],
    "Kolkata": ["Eden Gardens"],
    "Delhi": ["Firoz Shah Kotla"],
    "Chennai": ["Chepauk Stadium"],
    "Ahmedabad": ["Narendra Modi Stadium"],
    "Hyderabad": ["Rajiv Gandhi International Stadium"],
    "Jaipur": ["Sawai Mansingh Stadium"],
    "Assam": ["Barsapara Cricket Stadium"],
    "Chandigarh": [
        "Maharaja Yadavindra Singh International Cricket Stadium in Mullanpur"
    ],
    "Dharmshala": [
        "Himachal Pradesh Cricket Association Stadium",
    ],
}
# ------------- BBL cities and Venues ---------
bbl_teams = [
    "Sydney Thunder",
    "Brisbane Heat",
    "Melbourne Renegades",
    "Hobart Hurricanes",
    "Perth Scorchers",
    "Adelaide Strikers",
    "Melbourne Stars",
    "Sydney Sixers",
]

bbl_cities = sorted(
    [
        "Melbourne",
        "Sydney",
        "Brisbane",
        "Perth",
        "Adelaide",
    ]
)

bbl_venues = sorted(
    [
        "Melbourne Cricket Ground",
        "Sydney Cricket Ground",
        "Brisbane Cricket Ground",
        "Perth Stadium",
        "Adelaide Oval",
    ]
)

bbl_city_venue_map = {
    "Melbourne": ["Melbourne Cricket Ground"],
    "Sydney": ["Sydney Cricket Ground"],
    "Brisbane": ["Brisbane Cricket Ground"],
    "Perth": ["Perth Stadium"],
    "Adelaide": ["Adelaide Oval"],
}

# ---------------- HEADER ----------------
st.markdown(
    """
<h1 style='text-align:center; color:#00FFAA; font-size:50px;'>
🏏 Cricket Score Predictor
</h1>
<p style='text-align:center; color:gray;'>AI-powered match prediction system</p>
""",
    unsafe_allow_html=True,
)

st.markdown("---")

# ---------------- FORMAT SELECT ----------------
format_type = st.selectbox("🎯 Select Match Format", ["t20", "ipl", "bbl", "odi"])

# ---------------- FORMAT LOGIC ----------------
if format_type == "ipl":
    team_list = ipl_teams
    city_list = ipl_cities
    venue_list = ipl_venues
    venue_map = ipl_city_venue_map
    pipe = load_model("model/ipl_model.pkl")

elif format_type == "bbl":
    team_list = bbl_teams
    city_list = bbl_cities
    venue_list = bbl_venues
    venue_map = bbl_city_venue_map
    pipe = load_model("model/bbl_model.pkl")

elif format_type == "t20":
    team_list = international_teams
    city_list = cities
    venue_list = venues
    venue_map = city_venue_map
    pipe = load_model("model/t20_model.pkl")

else:
    team_list = international_teams
    city_list = cities
    venue_list = venues
    venue_map = city_venue_map
    pipe = load_model("model/odi_model.pkl")

# ---------------- TEAM UI ----------------
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    batting_team = st.selectbox("🏏 Batting Team", sorted(team_list))
with col2:
    bowling_team = st.selectbox("🎯 Bowling Team", sorted(team_list))

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- LOCATION ----------------
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

col_loc1, col_loc2 = st.columns(2)

with col_loc1:
    city = st.selectbox("🌍 Match City (search)", city_list)
with col_loc2:
    filtered_venues = venue_map.get(city, venue_list)
    venue = st.selectbox("🏟 Match Venue", filtered_venues)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- MATCH INPUT ----------------
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

st.markdown("### 📊 Match Situation")

col3, col4, col5 = st.columns(3)

with col3:
    current_score = st.number_input("Current Score", min_value=0)
with col4:
    overs = st.number_input("Overs Completed", min_value=1.0)
with col5:
    wickets = st.number_input("Wickets Fallen", min_value=0, max_value=9)

last_five = st.number_input("Runs in Last 5 Overs", min_value=0)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- FORMAT LOGIC ----------------
total_balls = 120 if format_type in ["t20", "ipl", "bbl"] else 300

# ---------------- PREDICTION ----------------
if st.button("🚀 Predict Score"):

    try:
        balls_left = total_balls - int(overs * 6)
        wickets_left = 10 - wickets
        crr = current_score / overs if overs > 0 else 0

        input_df = pd.DataFrame(
            {
                "batting_team": [batting_team],
                "bowling_team": [bowling_team],
                "current_score": [current_score],
                "wickets": [wickets_left],
                "crr": [crr],
                "city": [city],
                "venue": [venue],
                "balls_left": [balls_left],
                "last_five": [last_five],
            }
        )

        result = pipe.predict(input_df)

        # 🎯 ANIMATED RESULT
        st.markdown(
            f"""
        <div style='text-align:center; padding:30px;
                    background:linear-gradient(90deg,#00FFAA,#00CCFF);
                    border-radius:20px; animation: fadeIn 1s;'>
            <h2 style='color:black;'>🏏 Predicted Score</h2>
            <h1 style='color:black; font-size:60px;'>{int(result[0])}</h1>
        </div>
        """,
            unsafe_allow_html=True,
        )

    except Exception as e:
        st.error(f"Error: {e}")
