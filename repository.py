import sqlite3
from typing import Dict, Optional, Tuple
import config


def get_connection(db_path: Optional[str] = None) -> sqlite3.Connection:
    return sqlite3.connect(db_path or config.DB_NAME)


def init_db(db_path: Optional[str] = None) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS registrations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                club TEXT NOT NULL,
                count INTEGER NOT NULL
            )
            """
        )
        conn.commit()


def insert_registration(
    name: str, club: str, count: int, db_path: Optional[str] = None
) -> int:
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO registrations (name, club, count) VALUES (?, ?, ?)",
            (name, club, count),
        )
        conn.commit()
        return cur.lastrowid


def delete_registration(
    reg_id: int, db_path: Optional[str] = None
) -> Optional[Tuple[str, int]]:
    """刪除指定編號報名，若存在則回傳 (社團, 人數)，否則回傳 None。"""
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "SELECT club, count FROM registrations WHERE id = ?", (reg_id,)
        )
        row = cur.fetchone()
        if not row:
            return None
        conn.execute("DELETE FROM registrations WHERE id = ?", (reg_id,))
        conn.commit()
        return row[0], row[1]


def has_registered(name: str, club: str, db_path: Optional[str] = None) -> bool:
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "SELECT 1 FROM registrations WHERE name = ? AND club = ? LIMIT 1",
            (name, club),
        )
        return cur.fetchone() is not None


def get_club_counts(db_path: Optional[str] = None) -> Dict[str, int]:
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "SELECT club, SUM(count) FROM registrations GROUP BY club"
        )
        return {row[0]: int(row[1]) for row in cur.fetchall()}