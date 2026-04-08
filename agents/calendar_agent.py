import re
from datetime import datetime, timedelta
from tools.calendar_tool import add_event

def handle_calendar(text):
    text = text.lower()

    # 📅 Detect date
    if "tomorrow" in text:
        date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    elif "today" in text:
        date = datetime.now().strftime("%Y-%m-%d")
    else:
        date = datetime.now().strftime("%Y-%m-%d")

    # ⏰ Detect time (11:00, 9:30 etc)
    time_match = re.search(r'(\d{1,2}:\d{2})', text)

    if time_match:
        time = time_match.group()
        event = f"{date} {time} - {text}"
    else:
        event = f"{date} - {text}"

    return add_event(event)