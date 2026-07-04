import sqlite3
from app.config.settings import DATABASE_FILE

class Database:

    def __init__(self):

        #self.conn = sqlite3.connect("scanner.db")
        self.conn = sqlite3.connect(DATABASE_FILE)
        self.cursor = self.conn.cursor()
        

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                symbol TEXT PRIMARY KEY,
                active INTEGER
            )
        """)

        self.conn.commit()

    def is_active(self, symbol):

        self.cursor.execute(
            "SELECT active FROM alerts WHERE symbol=?",
            (symbol,)
        )

        row = self.cursor.fetchone()

        if row is None:
            return False

        return bool(row[0])

    def activate(self, symbol):

        self.cursor.execute("""
            INSERT OR REPLACE INTO alerts
            VALUES (?,?)
        """, (symbol, 1))

        self.conn.commit()

    def deactivate(self, symbol):

        self.cursor.execute("""
            INSERT OR REPLACE INTO alerts
            VALUES (?,?)
        """, (symbol, 0))

        self.conn.commit()
