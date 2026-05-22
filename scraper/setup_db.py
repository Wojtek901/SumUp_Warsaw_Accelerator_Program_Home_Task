import sqlite3

def create_database():
    conn = sqlite3.connect('salons.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS salons (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        address TEXT NOT NULL,
        district TEXT NOT NULL,
        phone TEXT,
        website TEXT,
        services TEXT,
        price_range TEXT,
        rating REAL,
        reviews_count INTEGER
    )
    ''')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    create_database()