"""Exemplo intencionalmente vulnerável. Execute apenas em laboratório local.""" 
import sqlite3


def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (username TEXT NOT NULL, role TEXT NOT NULL)")
    connection.executemany(
        "INSERT INTO users (username, role) VALUES (?, ?)",
        [("alice", "student"), ("bob", "admin")],
    )
    return connection


def find_user_unsafe(connection, username):
    # NÃO use este padrão em aplicações reais: entrada concatenada vira parte do SQL.
    query = "SELECT username, role FROM users WHERE username = '" + username + "'"
    return connection.execute(query).fetchall()
