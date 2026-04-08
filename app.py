from flask import Flask, request, jsonify, render_template
from agents.main_agent import handle_request
from tools.task_tool import get_tasks
from tools.calendar_tool import get_events
from tools.notes_tool import get_notes

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    user_input = data.get("message")
    response = handle_request(user_input)
    return jsonify({"response": response})

@app.route("/view")
def view_data():
    return render_template("view.html")


@app.route("/all_data")
def all_data():
    return jsonify({
        "tasks": get_tasks(),
        "events": get_events(),
        "notes": get_notes()
    })

@app.route("/get_by_date", methods=["POST"])
def get_by_date():
    data = request.json
    date = data.get("date")

    tasks = [t[1] for t in get_tasks() if date in t[1]]
    events = [e[1] for e in get_events() if date in e[1]]
    notes = [n[1] for n in get_notes() if date in n[1]]

    return jsonify({
        "tasks": tasks,
        "events": events,
        "notes": notes
    })

@app.route("/delete_task/<int:id>")
def delete_task(id):
    from tools.task_tool import delete_task_by_id
    return delete_task_by_id(id)

@app.route("/delete_event/<int:id>")
def delete_event(id):
    from tools.calendar_tool import delete_event_by_id
    return delete_event_by_id(id)

@app.route("/delete_note/<int:id>")
def delete_note(id):
    from tools.notes_tool import delete_note_by_id
    return delete_note_by_id(id)

if __name__ == "__main__":
    app.run(debug=True)