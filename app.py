# My Day (simple version) - Google Colab
# 1. Change the schedule below.  2. Press Run.

# Times use 24-hour format: 13:30 means 1:30 PM
schedule = [
    ("08:00", "09:00", "Math"),
    ("09:00", "10:00", "Science"),
    ("10:30", "11:30", "English"),
    ("12:00", "13:00", "Lunch"),
    ("16:00", "17:00", "Homework"),
]

# Colab uses a different time zone than you.
# Type your own time here, like "09:30". Or use None for the real clock.
my_time = "09:30"

# ---------- no need to change anything below ----------

from datetime import datetime

now = my_time or datetime.now().strftime("%H:%M")
print("Time now:", now)
print()

current = None
upcoming = None

for start, end, name in schedule:
    if start <= now < end:
        current = (start, end, name)
    elif start > now and upcoming is None:
        upcoming = (start, end, name)

if current:
    print("Right now:", current[2], "(until " + current[1] + ")")
else:
    print("Right now: free time")

if upcoming:
    print("Next:", upcoming[2], "at", upcoming[0])
else:
    print("Nothing else planned today.")

print()
print("Your day:")
for start, end, name in schedule:
    print(" ", start, "-", end, " ", name)
