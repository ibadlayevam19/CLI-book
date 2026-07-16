import psycopg2

url="postgresql://postgres.ywyhykrsupgwmzyucgpe:Ibadlayevam19@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres"

def get_connection():
    return psycopg2.connect(url)

def create_tables():
    conn=get_connection()
    cur=conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username VARCHAR(25) UNIQUE NOT NULL,
            password VARCHAR(25) NOT NULL
        );""")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id SERIAL PRIMARY KEY,
            title VARCHAR(55) NOT NULL,
            author VARCHAR(55),
            description TEXT
        );
    """)
    conn.commit()
    cur.close()
    conn.close()


def username_exists(username):
    conn=get_connection()
    cur=conn.cursor()
    cur.execute("SELECT 1 FROM users WHERE username = %s", (username,))
    result=cur.fetchone()
    cur.close()
    conn.close()
    return result is not None

def create_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (username, password)
    )
    conn.commit()
    cur.close()
    conn.close()

def check_login(username, password):
    """Returns True if username/password match a row in users."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT 1 FROM users WHERE username = %s AND password = %s",
        (username, password)
    )
    result = cur.fetchone()
    cur.close()
    conn.close()
    return result is not None

def get_all_users():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT username FROM users")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [row[0] for row in rows]

def get_all_books():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT title, author, description FROM books")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def add_book(title, author, description):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO books (title, author, description) VALUES (%s, %s, %s)",
        (title, author, description)
    )
    conn.commit()
    cur.close()
    conn.close()

def delete_book(title):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM books WHERE title = %s", (title,))
    deleted = cur.rowcount > 0
    conn.commit()
    cur.close()
    conn.close()
    return deleted