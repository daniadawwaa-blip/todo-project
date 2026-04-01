from flask import Flask, render_template, request, redirect, jsonify
import psycopg2

conn = psycopg2.connect(
    dbname="todo_db",
    user="postgres",
    password="1234", 
    host="localhost"
)

cur = conn.cursor()

app = Flask(__name__)

@app.route("/")
def home():

    cur.execute("SELECT * FROM tasks ORDER BY id")

    tasks = cur.fetchall()

    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():

    task = request.form.get("task")

    if task:
        cur.execute(
            "INSERT INTO tasks (task, completed) VALUES (%s,%s)",
            (task, False)
        )

        conn.commit()

    return redirect("/")


@app.route("/delete", methods=["DELETE"])
def delete_task():

    data = request.get_json()

    task_id = int(data["id"])

    cur.execute("DELETE FROM tasks WHERE id=%s",(task_id,))

    conn.commit()

    return jsonify({"status":"success"})


@app.route("/clear", methods=["POST"])
def clear_tasks():

    cur.execute("DELETE FROM tasks")

    conn.commit()

    return redirect("/")


@app.route("/update", methods=["PUT"])
def update_task():

    data = request.get_json()

    task_id = int(data["id"])

    new_task = data["new_task"]

    cur.execute(
        "UPDATE tasks SET task=%s WHERE id=%s",
        (new_task,task_id)
    )

    conn.commit()

    return jsonify({"status":"success"})


if __name__ == "__main__":
    app.run(debug=True)