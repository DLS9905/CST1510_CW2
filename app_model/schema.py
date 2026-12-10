



def create_users_table(conn):
    """Create the users table in the database if it doesn't exist."""
    curr = conn.cursor()
    curr.execute('''
        CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
    )
    ''')
    conn.commit()