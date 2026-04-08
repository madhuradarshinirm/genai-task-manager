from database.db import get_connection

def add_event(event):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO events (event) VALUES (?)", (event,))
    conn.commit()
    conn.close()
    return "Event added!"

def get_events():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM events")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_event_by_id(event_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM events WHERE id=?", (event_id,))
    conn.commit()
    conn.close()
    return "Event deleted!"