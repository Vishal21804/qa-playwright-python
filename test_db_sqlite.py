import sqlite3
import pytest


@pytest.fixture
def db_conn():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            role TEXT NOT NULL,
            active INTEGER NOT NULL
        )
    """)
    cursor.executemany(
        "INSERT INTO users (username, role, active) VALUES (?, ?, ?)",
        [
            ("standard_user", "customer", 1),
            ("locked_out_user", "customer", 0),
            ("admin_user", "admin", 1),
        ],
    )
    conn.commit()
    yield conn
    conn.close()


def test_total_users_count(db_conn):
    cursor = db_conn.execute("SELECT COUNT(*) FROM users")
    assert cursor.fetchone()[0] == 3


def test_active_users_filter(db_conn):
    cursor = db_conn.execute(
        "SELECT username FROM users WHERE active = 1 ORDER BY username"
    )
    active_users = [row[0] for row in cursor.fetchall()]
    assert active_users == ["admin_user", "standard_user"]


def test_unique_username_constraint(db_conn):
    with pytest.raises(sqlite3.IntegrityError):
        db_conn.execute(
            "INSERT INTO users (username, role, active) VALUES (?, ?, ?)",
            ("standard_user", "customer", 1),
        )
