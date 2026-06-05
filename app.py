from flask import Flask, render_template, request, redirect
import mysql.connector
import time

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host="mysql",
        user="root",
        password="root123",
        database="taskdb"
    )

def init_db():
    for i in range(10):
        try:
            conn = get_connection()
            c = conn.cursor()

            c.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    task VARCHAR(255) NOT NULL
                )
            """)

            conn.commit()
            conn.close()

            print("Database connected!")
            break

        except Exception as e:
            print("Waiting for MySQL...", e)
            time.sleep(5)

init_db()

@app.route("/")
def home():
    conn = get_connection()
    c = conn.cursor()

    c.execute("SELECT * FROM tasks")
    tasks = c.fetchall()

    conn.close()

    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")

    if task:
        conn = get_connection()
        c = conn.cursor()

        c.execute(
            "INSERT INTO tasks (task) VALUES (%s)",
            (task,)
        )

        conn.commit()
        conn.close()

    return redirect("/")

@app.route("/delete/<int:id>")
def delete_task(id):
    conn = get_connection()
    c = conn.cursor()

    c.execute(
        "DELETE FROM tasks WHERE id=%s",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
