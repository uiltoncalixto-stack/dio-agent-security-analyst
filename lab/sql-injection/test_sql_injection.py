import sqlite3
import unittest

from fixed_app import find_user_safe
from vulnerable_app import create_database, find_user_unsafe


class SQLInjectionLabTests(unittest.TestCase):
    def setUp(self):
        self.connection = create_database()

    def tearDown(self):
        self.connection.close()

    def test_normal_username_returns_matching_user(self):
        self.assertEqual(find_user_unsafe(self.connection, "alice"), [("alice", "student")])
        self.assertEqual(find_user_safe(self.connection, "alice"), [("alice", "student")])

    def test_lab_input_changes_unsafe_query_logic(self):
        # Demonstração local com dados fictícios; não direcionar a sistemas externos.
        lab_input = "' OR '1'='1"
        unsafe_rows = find_user_unsafe(self.connection, lab_input)
        safe_rows = find_user_safe(self.connection, lab_input)

        self.assertEqual(len(unsafe_rows), 2)
        self.assertEqual(safe_rows, [])

    def test_safe_query_does_not_return_other_users(self):
        self.assertEqual(find_user_safe(self.connection, "bob"), [("bob", "admin")])
        self.assertEqual(find_user_safe(self.connection, "nobody"), [])


if __name__ == "__main__":
    unittest.main()
