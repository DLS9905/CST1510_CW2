import bcrypt
import sqlite3 


def generate_hash(password: str) -> str:
    """Generate a hashed password using bcrypt."""
    byte_password = password.encode('utf-8')
    salt = bcrypt.gensalt()
    binary_password = password.encode('utf-8')
    hashed = bcrypt.hashpw(binary_password, salt)
    return hashed.decode('utf-8')


def is_valid_hash(password, hashed):
    """Check if the provided password matches the hashed password."""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def add_user(conn, user_name, password):
    """Add a new user to the database."""
    curr = conn.cursor()
    curr.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (user_name, generate_hash(password)))
    conn.commit()

def register_user(conn, username, password):
    """Register a new user with the provided username and password."""
    username = username.strip()
    if username == "" or "" "," in username:
        return False, "Invalid username. It cannot be empty or contain spaces or commas."
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    

    add_user(conn, username, password)  # Add user to the database
    return True, "User registered successfully."

def get_user(conn, username):
    """Retrieve a user from the database by username."""
    curr = conn.cursor()
    curr.execute("SELECT * FROM users WHERE username = ?", (username,))
    return curr.fetchone()

def login_user(conn, username, password):
    _, username, stored_hash = get_user(conn, username)  # Retrieve user from the database
    if username:
        if username.lower() == username.strip().lower():  # Case-insensitive comparison
                        if is_valid_hash(password, stored_hash):
                            return True, "Login successful."
                        else:
                            return False, "Wrong username or password."