# Python Task Manager - Jenkins CI/CD Project
from flask import Flask, render_template, request, redirect, url_for
from database import get_db_connection

app = Flask(__name__)


@app.route("/")
def home():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    task_name = request.form["task_name"]

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO tasks (task_name, status) VALUES (%s, %s)",
        (task_name, "Pending")
    )

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("home"))


@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET status = %s WHERE id = %s",
        ("Completed", task_id)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("home"))

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = %s",
        (task_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("home"))
if __name__ == "__main__":
    app.run(debug=True)
    # Testing automatic Jenkins build trigger