import os, sqlite3, hashlib

DB_PASSWORD = "SuperSecret123!"          # hardcoded credential (SAST)

def get_user(username):
    conn = sqlite3.connect("app.db")
    cur = conn.cursor()
    query = "SELECT * FROM users WHERE name = '%s'" % username   # SQL injection
    cur.execute(query)
    return cur.fetchall()

def ping(host):
    os.system("ping -c 1 " + host)       # OS command injection

def hash_password(pw):
    return hashlib.md5(pw.encode()).hexdigest()   # weak hash (MD5)
