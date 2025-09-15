import sqlite3

def init_db():
    """Initialize the SQLite database and create tables."""
    conn = sqlite3.connect("health_chatbot.db")
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id TEXT PRIMARY KEY,
            age INTEGER,
            gender TEXT,
            height REAL,
            weight REAL,
            bmi REAL,
            calories REAL,
            water REAL,
            blood_pressure TEXT,
            heart_rate INTEGER,
            sugar_level REAL
        )
    """)
    
    # Create chat history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            query TEXT,
            response TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

def save_user_data(user_id, age, gender, height, weight, bmi, calories, water,
                   blood_pressure=None, heart_rate=None, sugar_level=None):
    """Save user health data to the database."""
    conn = sqlite3.connect("health_chatbot.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO users (user_id, age, gender, height, weight, bmi, calories, water,
                           blood_pressure, heart_rate, sugar_level)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (user_id, age, gender, height, weight, bmi, calories, water,
          blood_pressure, heart_rate, sugar_level))

def save_chat_history(user_id, query, response):
    """Save chat query and response to the database."""
    conn = sqlite3.connect("health_chatbot.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO chat_history (user_id, query, response)
        VALUES (?, ?, ?)
    """, (user_id, query, response))
    conn.commit()
    conn.close()

def get_chat_history():
    """Retrieve chat history from the database."""
    conn = sqlite3.connect("health_chatbot.db")
    cursor = conn.cursor()
    cursor.execute("SELECT query, response, timestamp FROM chat_history ORDER BY timestamp DESC")
    history = cursor.fetchall()
    conn.close()
    return history