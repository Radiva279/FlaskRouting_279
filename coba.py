from flask import Flask, render_template, request, url_for, redirect
import sqlite3

app = Flask(__name__)

# 1. Inisialisasi Database
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# 2. Rute Halaman Utama (Login)
@app.route("/")
def index():
    return render_template("login.html")

# 3. Rute Proses Simpan Data
@app.route("/login", methods=["POST"])
def login():
    user_name = request.form.get("nm")
    if user_name:
        conn = sqlite3.connect("database.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO users (name) VALUES (?)", (user_name,))
        conn.commit()
        conn.close()
    return redirect(url_for('list_users'))

# 4. Rute Tampilan Daftar User (Infografis)
@app.route("/users")
def list_users():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()
    conn.close()
    return render_template("user.html", rows=rows)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)