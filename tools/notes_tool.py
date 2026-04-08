from database.db import get_connection

def add_note(note):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notes (note) VALUES (?)", (note,))
    conn.commit()
    conn.close()
    return "Note saved!"

def get_notes():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM notes")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_note_by_id(note_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notes WHERE id=?", (note_id,))
    conn.commit()
    conn.close()
    return "Note deleted!"