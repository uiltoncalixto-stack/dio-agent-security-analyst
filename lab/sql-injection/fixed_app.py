"""Versão corrigida: SQLite recebe o valor separado da instrução SQL."""
import sqlite3


def find_user_safe(connection: sqlite3.Connection, username: str):
    query = "SELECT username, role FROM users WHERE username = ?"
    return connection.execute(query, (username,)).fetchall()
