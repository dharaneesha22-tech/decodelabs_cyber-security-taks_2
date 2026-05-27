from flask import Flask, render_template, request, send_file
from cryptography.fernet import Fernet
import sqlite3
import hashlib
import base64
from datetime import datetime

app = Flask(__name__)

# ================= DATABASE =================

conn = sqlite3.connect("history.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    original TEXT,
    encrypted TEXT,
    decrypted TEXT,
    time TEXT
)
""")

conn.commit()

# ================= ENCRYPTION =================

def generate_key(password):
    key = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key)

def encrypt_text(text, password):
    key = generate_key(password)
    cipher = Fernet(key)
    encrypted = cipher.encrypt(text.encode())
    return encrypted.decode()

def decrypt_text(text, password):
    key = generate_key(password)
    cipher = Fernet(key)
    decrypted = cipher.decrypt(text.encode())
    return decrypted.decode()

# ================= ROUTE =================

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    strength = ""

    if request.method == "POST":

        text = request.form["text"]
        password = request.form["password"]
        action = request.form["action"]

        # PASSWORD STRENGTH
        if len(password) < 5:
            strength = "WEAK PASSWORD"
        elif len(password) < 10:
            strength = "MEDIUM PASSWORD"
        else:
            strength = "STRONG PASSWORD"

        try:

            if action == "encrypt":

                encrypted = encrypt_text(text, password)

                cursor.execute("""
                INSERT INTO history(original, encrypted, decrypted, time)
                VALUES(?,?,?,?)
                """, (
                    text,
                    encrypted,
                    "",
                    str(datetime.now())
                ))

                conn.commit()

                result = encrypted

            elif action == "decrypt":

                decrypted = decrypt_text(text, password)

                cursor.execute("""
                INSERT INTO history(original, encrypted, decrypted, time)
                VALUES(?,?,?,?)
                """, (
                    "",
                    text,
                    decrypted,
                    str(datetime.now())
                ))

                conn.commit()

                result = decrypted

        except:
            result = "INVALID KEY OR ENCRYPTED TEXT"

    cursor.execute("SELECT * FROM history ORDER BY id DESC")
    rows = cursor.fetchall()

    return render_template(
        "index.html",
        result=result,
        rows=rows,
        strength=strength
    )

# ================= MAIN =================

if __name__ == "__main__":
    app.run(debug=True)