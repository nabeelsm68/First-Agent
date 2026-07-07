import sqlite3
from pathlib import Path

from langchain_core.messages import AIMessage, HumanMessage

Path("data").mkdir(exist_ok=True)

DB = "data/conversations.db"


class Memory:

    def __init__(self):
        self.conn = sqlite3.connect(DB)
        self.create_table()

    def create_table(self):
        cursor = self.conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            message TEXT
        )
        """)

        self.conn.commit()

    def save(self, role, message):
        cursor = self.conn.cursor()

        cursor.execute(
            "INSERT INTO conversations(role,message) VALUES(?,?)",
            (role, message),
        )

        self.conn.commit()

    def history(self):
        cursor = self.conn.cursor()

        cursor.execute(
            "SELECT role,message FROM conversations"
        )

        return cursor.fetchall()

    def save_human(self, message):
        self.save("human", message)

    def save_ai(self, message):
        self.save("ai", message)

    def get_messages(self):

        rows = self.history()

        messages = []

        for role, text in rows:

            if role == "human":
                messages.append(HumanMessage(content=text))
            else:
                messages.append(AIMessage(content=text))

        return messages


memory = Memory()