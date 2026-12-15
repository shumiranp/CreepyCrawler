"""SQLite persistence for profiles."""

import sqlite3
from pathlib import Path

from models.profile import Profile
from models.identifier import Identifier


class StorageManager:
    def __init__(self, database_path=None):
        project_root = Path(__file__).resolve().parent.parent
        self.database_path = Path(database_path) if database_path else project_root / "database" / "creepy_crawlers.db"
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize_database()

    def _connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def _initialize_database(self):
        with self._connect() as connection:
            connection.execute(
                """CREATE TABLE IF NOT EXISTS profiles (
                    profile_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL
                )"""
            )
            connection.execute(
                """CREATE TABLE IF NOT EXISTS identifiers (
                    identifier_id TEXT PRIMARY KEY,
                    profile_id TEXT NOT NULL,
                    value TEXT NOT NULL,
                    identifier_type TEXT NOT NULL,
                    verified INTEGER NOT NULL DEFAULT 0,
                    FOREIGN KEY (profile_id) REFERENCES profiles(profile_id) ON DELETE CASCADE
                )"""
            )

    def save_profile(self, profile):
        with self._connect() as connection:
            connection.execute(
                "INSERT INTO profiles (profile_id, name) VALUES (?, ?)",
                (profile.profile_id, profile.name),
            )

    def get_profiles(self):
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT profile_id, name FROM profiles ORDER BY name COLLATE NOCASE, profile_id"
            ).fetchall()
        profiles = [Profile(name=row["name"], profile_id=row["profile_id"]) for row in rows]
        for profile in profiles:
            profile.identifiers = self.get_identifiers(profile.profile_id)
        return profiles

    def get_profile(self, profile_id):
        with self._connect() as connection:
            row = connection.execute(
                "SELECT profile_id, name FROM profiles WHERE profile_id = ?", (profile_id,)
            ).fetchone()
        if row is None:
            return None
        profile = Profile(name=row["name"], profile_id=row["profile_id"])
        profile.identifiers = self.get_identifiers(profile.profile_id)
        return profile

    def save_identifier(self, profile_id, identifier):
        with self._connect() as connection:
            connection.execute(
                """INSERT INTO identifiers
                   (identifier_id, profile_id, value, identifier_type, verified)
                   VALUES (?, ?, ?, ?, ?)""",
                (identifier.identifier_id, profile_id, identifier.value,
                 identifier.identifier_type, int(identifier.verified)),
            )

    def get_identifiers(self, profile_id):
        with self._connect() as connection:
            rows = connection.execute(
                """SELECT identifier_id, value, identifier_type, verified
                   FROM identifiers WHERE profile_id = ?
                   ORDER BY identifier_type COLLATE NOCASE, value COLLATE NOCASE""",
                (profile_id,),
            ).fetchall()
        return [Identifier(value=row["value"], identifier_type=row["identifier_type"],
                           identifier_id=row["identifier_id"], verified=bool(row["verified"]))
                for row in rows]
