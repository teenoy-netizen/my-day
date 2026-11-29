# My Day - Streamlit app with editing inside the page
import streamlit as st
from datetime import datetime, timedelta, timezone

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# Starting schedule for school days (you can change everything inside the app too)
school = [
    {"Start": "08:00", "End": "09:00", "Activity": "Math"},
    {"Start": "09:00", "End": "10:00", "Activity": "Science"},
    {"Start": "10:30", "End": "11:30", "Activity": "English"},
    {"Start": "12:00", "End": "13:00", "Activity": "Lunch"},
    {"Start": "16:00", "End": "17:00", "Activity": "Homework"},
]
# Starting schedule for Saturday and Sunday
weekend = [
    {"Start": "10:00", "End": "11:00", "Activity": "Homework"},
]

st.title("My Day")
status = st.container()   # the "Right now" box is filled in below

with st.expander("Settings"):
    offset = st.number_input(
        "Hours ahead of UTC (Thailand = 7, New York = -5)", value=7, step=1
    )

# Current time and day in your time zone
now_dt = datetime.now(timezone.utc) + timedelta(hours=offset)
now = now_dt.strftime("%H:%M")
today = DAYS[now_dt.weekday()]                # Monday is 0

st.write("Tap a day, then change the table. Click the empty bottom row to add a class.")
st.caption("Times use 24-hour format: 13:30 means 1:30 PM.")

tabs = st.tabs([d + (" (today)" if d == today else "") for d in DAYS])
tables = {}
for d, tab in zip(DAYS, tabs):
    with tab:
        start = school if d in DAYS[:5] else weekend
        tables[d] = st.data_editor(start, num_rows="dynamic", key="table_" + d)

def to_rows(table):
    if hasattr(table, "to_dict"):
        table = table.to_dict("records")
    rows = [r for r in table if r.get("Start") and r.get("End") and r.get("Activity")]
    return sorted(rows, key=lambda r: r["Start"])

with status:
    st.write("Today is " + today + ". Time now: " + now)
    current = None
    upcoming = None
    for r in to_rows(tables[today]):
        if r["Start"] <= now < r["End"]:
            current = r
        elif r["Start"] > now and upcoming is None:
            upcoming = r
    if current:
        st.success("Right now: " + current["Activity"] + " (until " + current["End"] + ")")
    else:
        st.info("Right now: free time")
    if upcoming:
        st.write("Next: " + upcoming["Activity"] + " at " + upcoming["Start"])
    else:
        st.write("Nothing else planned today.")
