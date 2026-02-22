from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------------- DATABASE ----------------
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row   # allows column names in template
    return conn

def create_tables():
    db = get_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS supervisor (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            faculty_name TEXT,
            department TEXT,
            university TEXT,
            recognition_no TEXT UNIQUE,
            recognition_date TEXT,
            specialization TEXT
        )
    """)

    db.commit()

create_tables()


# ---------------- DASHBOARD ----------------
@app.route("/")
def index():
    db = get_db()
    data = db.execute("SELECT * FROM supervisor").fetchall()
    return render_template("index.html", data=data)


# ---------------- ADD SUPERVISOR ----------------
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        try:
            db = get_db()
            db.execute("""
                INSERT INTO supervisor
                (faculty_name, department, university, recognition_no, recognition_date, specialization)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                request.form["faculty_name"],
                request.form["department"],
                request.form["university"],
                request.form["recognition_no"],
                request.form["recognition_date"],
                request.form["specialization"]
            ))
            db.commit()
            return redirect("/")
        except sqlite3.IntegrityError:
            return "Recognition Number already exists!"

    return render_template("add.html")


# ---------------- DELETE ----------------
@app.route("/delete/<int:id>")
def delete(id):
    db = get_db()
    db.execute("DELETE FROM supervisor WHERE id=?", (id,))
    db.commit()
    return redirect("/")


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
