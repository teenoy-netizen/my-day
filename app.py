# My Day - simple Streamlit app
import streamlit as st
from datetime import datetime, timedelta

# Hours your time is ahead of UTC. Thailand = 7. New York = -5.
UTC_OFFSET = 7

# Times use 24-hour format: 13:30 means 1:30 PM
schedule = [
    {"Start": "08:00", "End": "09:00", "Activity": "Math"},
    {"Start": "09:00", "End": "10:00", "Activity": "Science"},
    {"Start": "10:30", "End": "11:30", "Activity": "English"},
    {"Start": "12:00", "End": "13:00", "Activity": "Lunch"},
    {"Start": "16:00", "End": "17:00", "Activity": "Homework"},
]

st.title("My Day")

now = (datetime.utcnow() + timedelta(hours=UTC_OFFSET)).strftime("%H:%M")
st.write("Time now: " + now)

current = None
upcoming = None
for item in schedule:
    if item["Start"] <= now < item["End"]:
        current = item
    elif item["Start"] > now and upcoming is None:
        upcoming = item

if current:
    st.success("Right now: " + current["Activity"] + " (until " + current["End"] + ")")
else:
    st.info("Right now: free time")

if upcoming:
    st.write("Next: " + upcoming["Activity"] + " at " + upcoming["Start"])
else:
    st.write("Nothing else planned today.")

st.subheader("Your day")
st.table(schedule)
