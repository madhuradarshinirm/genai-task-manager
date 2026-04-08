from agents.task_agent import handle_task
from agents.calendar_agent import handle_calendar
from agents.notes_agent import handle_notes

def handle_request(text):
    text = text.lower()

    if "task" in text:
        return handle_task(text)
    elif "meeting" in text or "schedule" in text:
        return handle_calendar(text)
    elif "note" in text:
        return handle_notes(text)
    else:
        return "Try mentioning task, meeting or note."