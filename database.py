import sqlite3
from keygen import generate_short_code

DB_NAME = "urls.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS short_urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_url TEXT NOT NULL,
            short_code TEXT NOT NULL UNIQUE,
            clicks INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP    
        )
    """)

    conn.commit()
    conn.close()
    print("Database initialized successfully")

def create_short_url(original_url):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    while True:
        code = generate_short_code()

        cursor.execute("SELECT id FROM short_urls WHERE short_code = ?", (code,))
        if not cursor.fetchone():
            break

    cursor.execute("""
        INSERT INTO short_urls (original_url, short_code)
        VALUES (?, ?)
    """, (original_url, code))

    conn.commit()
    conn.close()
    return code

def get_original_url(short_code):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT original_url FROM short_urls WHERE short_code = ?", (short_code,))
    result = cursor.fetchone()

    if result:
        cursor.execute("""
            UPDATE short_urls
            SET clicks = clicks + 1
            WHERE short_code = ?
        """, (short_code,))
        conn.commit()
        conn.close()
        return result[0]
    
    conn.close()
    return None

init_db()

print("\n Testing data insertion...")
test_url = "https://www.github.com/alan-barahona"
new_code = create_short_url(test_url)
print(f"URL successfully shortened! Code generated: {new_code}")

print("Testing data recovery and counter...")
retrieved_url = get_original_url(new_code)
print(f"Original URL recovered: {retrieved_url}")
