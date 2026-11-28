import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    db_url = os.environ.get("DATABASE_URL")
    return psycopg2.connect(db_url)

@app.route("/")
def home():
    return jsonify({"message": "Halo! Versi 2.0 otomatis terdeploy via Watchtower!"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/kunjungan")
def kunjungan():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY);")
    cur.execute("INSERT INTO visits DEFAULT VALUES;")
    cur.execute("SELECT COUNT(*) FROM visits;")
    total = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({
        "status": "terhubung ke PostgreSQL",
        "total_kunjungan": total
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)