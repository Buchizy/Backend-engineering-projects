from flask import Flask, render_template, request
from models import get_db_connection
from flask import redirect, url_for
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    conn = get_db_connection()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()

    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title")   # get input
    if not title:
        return "Task cannot be empty"

    conn = get_db_connection()
    conn.execute(
    "INSERT INTO tasks (title, created_at) VALUES (?, ?)",
    (title, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()
    conn.close()

    return redirect(url_for("home"))

@app.route("/done/<int:id>", methods=["POST"])
def mark_done(id):
    conn = get_db_connection()
    conn.execute(
        "UPDATE tasks SET done = 1 WHERE id = ?",
        (id,)
    )
    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/delete/<int:id>", methods=["POST"])
def delete_task(id):
    conn = get_db_connection()
    conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (id,)
    )
    conn.commit()
    conn.close()

    return redirect("/")

# API route
@app.route("/api/tasks", methods=["GET"])
def get_tasks_api():
    conn = get_db_connection()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()

    return [dict(task) for task in tasks]

@app.route("/api/tasks", methods=["POST"])
def add_task_api():
    data = request.get_json()

    title = data.get("title")

    if not title:
        return {"error": "Title is required"}, 400

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )
    conn.commit()
    conn.close()

    return {"message": "Task created"}, 201

@app.route("/api/tasks/<int:id>", methods=["PUT"])
def update_task_api(id):
    data = request.get_json()
    done = data.get("done")

    conn = get_db_connection()
    conn.execute(
        "UPDATE tasks SET done = ? WHERE id = ?",
        (done, id)
    )
    conn.commit()
    conn.close()

    return {"message": "Task updated"}

@app.route("/api/tasks/<int:id>", methods=["DELETE"])
def delete_task_api(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM tasks WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return {"message": "Task deleted"}


if __name__ == "__main__":
    app.run(debug=True)






    
