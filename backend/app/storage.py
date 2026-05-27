from __future__ import annotations

import random
import sqlite3
from collections import Counter
from pathlib import Path
from threading import RLock
from uuid import uuid4

from fastapi import HTTPException, status

from .models import Contestant


class SQLiteStorage:
    def __init__(self) -> None:
        self._lock = RLock()
        self._global_lobby_code = "GLOBAL"
        self._contestants = [
            Contestant("denmark", 1, "Denmark", "Søren Torpegaard Lund", "Før Vi Går Hjem"),
            Contestant("germany", 2, "Germany", "Sarah Engels", "Fire"),
            Contestant("israel", 3, "Israel", "Noam Bettan", "Michelle"),
            Contestant("belgium", 4, "Belgium", "ESSYLA", "Dancing on the Ice"),
            Contestant("albania", 5, "Albania", "Alis", "Nân"),
            Contestant("greece", 6, "Greece", "Akylas", "Ferto"),
            Contestant("ukraine", 7, "Ukraine", "LELÉKA", "Ridnym"),
            Contestant("australia", 8, "Australia", "Delta Goodrem", "Eclipse"),
            Contestant("serbia", 9, "Serbia", "LAVINA", "Kraj Mene"),
            Contestant("malta", 10, "Malta", "AIDAN", "Bella"),
            Contestant("czechia", 11, "Czechia", "Daniel Zizka", "CROSSROADS"),
            Contestant("bulgaria", 12, "Bulgaria", "DARA", "Bangaranga"),
            Contestant("croatia", 13, "Croatia", "LELEK", "Andromeda"),
            Contestant("united-kingdom", 14, "United Kingdom", "LOOK MUM NO COMPUTER", "Eins, Zwei, Drei"),
            Contestant("france", 15, "France", "Monroe", "Regarde !"),
            Contestant("moldova", 16, "Moldova", "Satoshi", "Viva, Moldova!"),
            Contestant("finland", 17, "Finland", "Linda Lampenius x Pete Parkkonen", "Liekinheitin"),
            Contestant("poland", 18, "Poland", "ALICJA", "Pray"),
            Contestant("lithuania", 19, "Lithuania", "Lion Ceccah", "Sólo Quiero Más"),
            Contestant("sweden", 20, "Sweden", "FELICIA", "My System"),
            Contestant("cyprus", 21, "Cyprus", "Antigoni", "JALLA"),
            Contestant("italy", 22, "Italy", "Sal Da Vinci", "Per Sempre Sì"),
            Contestant("norway", 23, "Norway", "JONAS LOVV", "YA YA YA"),
            Contestant("romania", 24, "Romania", "Alexandra Căpitănescu", "Choke Me"),
            Contestant("austria", 25, "Austria", "COSMÓ", "Tanzschein"),
        ]
        data_dir = Path(__file__).resolve().parent / "data"
        data_dir.mkdir(parents=True, exist_ok=True)
        self._db_path = data_dir / "eurovote.db"
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self._db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _init_db(self) -> None:
        with self._connect() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS lobbies (
                    code TEXT PRIMARY KEY,
                    status TEXT NOT NULL,
                    host_id TEXT,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS lobby_users (
                    user_id TEXT PRIMARY KEY,
                    lobby_code TEXT NOT NULL,
                    display_name TEXT NOT NULL,
                    role TEXT NOT NULL,
                    management_role TEXT NOT NULL,
                    joined_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY(lobby_code) REFERENCES lobbies(code) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS votes (
                    lobby_code TEXT NOT NULL,
                    user_id TEXT NOT NULL,
                    contestant_id TEXT NOT NULL,
                    PRIMARY KEY (lobby_code, user_id),
                    FOREIGN KEY(lobby_code) REFERENCES lobbies(code) ON DELETE CASCADE,
                    FOREIGN KEY(user_id) REFERENCES lobby_users(user_id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS managed_users (
                    id TEXT PRIMARY KEY,
                    username TEXT NOT NULL UNIQUE,
                    password TEXT NOT NULL,
                    role TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS participation_counts (
                    managed_user_id TEXT PRIMARY KEY,
                    count INTEGER NOT NULL DEFAULT 0,
                    FOREIGN KEY(managed_user_id) REFERENCES managed_users(id) ON DELETE CASCADE
                );
                """
            )
            connection.commit()

        self._seed_managed_users()

    def _seed_managed_users(self) -> None:
        seeded_users = [
            ("admin_seed", "Score Captain", "eurovote", "admin"),
            ("guest_seed", "Watch Party Friend", "eurovote", "regular"),
        ]
        with self._connect() as connection:
            for user_id, username, password, role in seeded_users:
                connection.execute(
                    """
                    INSERT OR IGNORE INTO managed_users (id, username, password, role)
                    VALUES (?, ?, ?, ?)
                    """,
                    (user_id, username, password, role),
                )
                connection.execute(
                    """
                    INSERT OR IGNORE INTO participation_counts (managed_user_id, count)
                    VALUES (?, 0)
                    """,
                    (user_id,),
                )
            connection.commit()

    def list_contestants(self) -> list[dict]:
        return [
            {
                "id": contestant.id,
                "runningOrder": contestant.running_order,
                "country": contestant.country,
                "artist": contestant.artist,
                "song": contestant.song,
            }
            for contestant in self._contestants
        ]

    def _find_contestant(self, contestant_id: str) -> Contestant | None:
        return next(
            (contestant for contestant in self._contestants if contestant.id == contestant_id),
            None,
        )

    def _require_lobby(self, connection: sqlite3.Connection, lobby_code: str) -> sqlite3.Row:
        lobby = connection.execute(
            "SELECT code, status, host_id FROM lobbies WHERE code = ?",
            (lobby_code,),
        ).fetchone()
        if lobby is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Lobby code was not found.",
            )
        return lobby

    def _get_lobby_user(
        self,
        connection: sqlite3.Connection,
        user_id: str,
    ) -> sqlite3.Row | None:
        return connection.execute(
            """
            SELECT user_id, lobby_code, display_name, role, management_role
            FROM lobby_users
            WHERE user_id = ?
            """,
            (user_id,),
        ).fetchone()

    def _serialize_user_row(self, user: sqlite3.Row) -> dict:
        return {
            "userId": user["user_id"],
            "displayName": user["display_name"],
            "role": user["role"],
            "managementRole": user["management_role"],
        }

    def _list_lobby_users(
        self,
        connection: sqlite3.Connection,
        lobby_code: str,
    ) -> list[sqlite3.Row]:
        return connection.execute(
            """
            SELECT user_id, display_name, role, management_role, joined_at
            FROM lobby_users
            WHERE lobby_code = ?
            ORDER BY joined_at, user_id
            """,
            (lobby_code,),
        ).fetchall()

    def _find_managed_user_by_name(
        self,
        connection: sqlite3.Connection,
        display_name: str,
    ) -> sqlite3.Row | None:
        return connection.execute(
            """
            SELECT id, username, role
            FROM managed_users
            WHERE lower(username) = lower(?)
            """,
            (display_name.strip(),),
        ).fetchone()

    def _increment_participation_if_managed(
        self,
        connection: sqlite3.Connection,
        display_name: str,
    ) -> None:
        managed_user = self._find_managed_user_by_name(connection, display_name)
        if managed_user is None:
            return
        connection.execute(
            """
            INSERT INTO participation_counts (managed_user_id, count)
            VALUES (?, 1)
            ON CONFLICT(managed_user_id) DO UPDATE SET count = count + 1
            """,
            (managed_user["id"],),
        )

    def _generate_lobby_code(self, connection: sqlite3.Connection) -> str:
        alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
        for _ in range(100):
            code = "".join(random.choice(alphabet) for _ in range(6))
            existing = connection.execute(
                "SELECT code FROM lobbies WHERE code = ?",
                (code,),
            ).fetchone()
            if existing is None:
                return code
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not generate a unique lobby code.",
        )

    def _serialize_session_state(
        self,
        connection: sqlite3.Connection,
        lobby_code: str,
    ) -> dict:
        lobby = self._require_lobby(connection, lobby_code)
        users = [
            self._serialize_user_row(user)
            for user in self._list_lobby_users(connection, lobby_code)
        ]
        votes_rows = connection.execute(
            "SELECT user_id, contestant_id FROM votes WHERE lobby_code = ?",
            (lobby_code,),
        ).fetchall()
        votes = {
            row["user_id"]: row["contestant_id"]
            for row in votes_rows
        }
        return {
            "lobbyCode": lobby["code"],
            "status": lobby["status"],
            "hostId": lobby["host_id"],
            "users": users,
            "votes": votes,
            "results": self._get_results(connection, lobby_code),
        }

    def _get_results(
        self,
        connection: sqlite3.Connection,
        lobby_code: str,
    ) -> list[dict]:
        lobby = self._require_lobby(connection, lobby_code)
        if lobby["status"] == "waiting":
            vote_count = connection.execute(
                "SELECT COUNT(*) AS vote_count FROM votes WHERE lobby_code = ?",
                (lobby_code,),
            ).fetchone()
            if vote_count["vote_count"] == 0:
                return []

        vote_rows = connection.execute(
            "SELECT contestant_id FROM votes WHERE lobby_code = ?",
            (lobby_code,),
        ).fetchall()
        counts = Counter(row["contestant_id"] for row in vote_rows)
        results = []
        for contestant in self._contestants:
            results.append(
                {
                    "contestantId": contestant.id,
                    "country": contestant.country,
                    "artist": contestant.artist,
                    "song": contestant.song,
                    "votes": counts.get(contestant.id, 0),
                },
            )
        results.sort(key=lambda item: (-item["votes"], item["country"]))
        return results

    def create_lobby(self, display_name: str) -> dict:
        with self._lock, self._connect() as connection:
            lobby_code = self._global_lobby_code
            existing = connection.execute(
                "SELECT code FROM lobbies WHERE code = ?",
                (lobby_code,),
            ).fetchone()
            if existing is not None:
                return self.join_lobby(display_name, lobby_code)
            user_id = f"user_{uuid4().hex[:8]}"
            connection.execute(
                """
                INSERT INTO lobbies (code, status, host_id)
                VALUES (?, 'voting', ?)
                """,
                (lobby_code, user_id),
            )
            connection.execute(
                """
                INSERT INTO lobby_users (user_id, lobby_code, display_name, role, management_role)
                VALUES (?, ?, ?, 'host', 'admin')
                """,
                (user_id, lobby_code, display_name.strip()),
            )
            self._increment_participation_if_managed(connection, display_name)
            connection.commit()
            return {
                "lobbyCode": lobby_code,
                "userId": user_id,
                "displayName": display_name.strip(),
                "role": "host",
                "managementRole": "admin",
            }

    def get_session_state(self, lobby_code: str) -> dict:
        with self._lock, self._connect() as connection:
            return self._serialize_session_state(connection, lobby_code)

    def join_lobby(self, display_name: str, lobby_code: str) -> dict:
        with self._lock, self._connect() as connection:
            normalized_lobby_code = (lobby_code or self._global_lobby_code).upper()
            lobby = connection.execute(
                "SELECT code, status, host_id FROM lobbies WHERE code = ?",
                (normalized_lobby_code,),
            ).fetchone()
            if lobby is None:
                user_id = f"user_{uuid4().hex[:8]}"
                connection.execute(
                    """
                    INSERT INTO lobbies (code, status, host_id)
                    VALUES (?, 'voting', ?)
                    """,
                    (normalized_lobby_code, user_id),
                )
                connection.execute(
                    """
                    INSERT INTO lobby_users (user_id, lobby_code, display_name, role, management_role)
                    VALUES (?, ?, ?, 'host', 'admin')
                    """,
                    (user_id, normalized_lobby_code, display_name.strip()),
                )
                self._increment_participation_if_managed(connection, display_name)
                connection.commit()
                return {
                    "lobbyCode": normalized_lobby_code,
                    "userId": user_id,
                    "displayName": display_name.strip(),
                    "role": "host",
                    "managementRole": "admin",
                }
            duplicate = connection.execute(
                """
                SELECT user_id
                FROM lobby_users
                WHERE lobby_code = ? AND lower(display_name) = lower(?)
                """,
                (normalized_lobby_code, display_name.strip()),
            ).fetchone()
            if duplicate is not None:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Display name is already in use in this lobby.",
                )

            user_count = connection.execute(
                "SELECT COUNT(*) AS user_count FROM lobby_users WHERE lobby_code = ?",
                (normalized_lobby_code,),
            ).fetchone()["user_count"]
            user_id = f"user_{uuid4().hex[:8]}"
            role = "host" if user_count == 0 else "regular"
            management_role = "admin" if user_count == 0 else "regular"
            connection.execute(
                """
                INSERT INTO lobby_users (user_id, lobby_code, display_name, role, management_role)
                VALUES (?, ?, ?, ?, ?)
                """,
                (user_id, normalized_lobby_code, display_name.strip(), role, management_role),
            )
            if user_count == 0 or lobby["host_id"] is None:
                connection.execute(
                    "UPDATE lobbies SET host_id = ? WHERE code = ?",
                    (user_id, normalized_lobby_code),
                )
            self._increment_participation_if_managed(connection, display_name)
            connection.commit()
            return {
                "lobbyCode": normalized_lobby_code,
                "userId": user_id,
                "displayName": display_name.strip(),
                "role": role,
                "managementRole": management_role,
            }

    def _require_host(
        self,
        connection: sqlite3.Connection,
        lobby_code: str,
        host_id: str,
    ) -> None:
        lobby = self._require_lobby(connection, lobby_code)
        if lobby["host_id"] != host_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only the host can perform this action.",
            )

    def start_voting(self, lobby_code: str, host_id: str) -> dict:
        with self._lock, self._connect() as connection:
            self._require_host(connection, lobby_code, host_id)
            connection.execute(
                "UPDATE lobbies SET status = 'voting' WHERE code = ?",
                (lobby_code,),
            )
            connection.commit()
            return {"status": "voting"}

    def submit_vote(self, lobby_code: str, user_id: str, contestant_id: str) -> dict:
        with self._lock, self._connect() as connection:
            self._require_lobby(connection, lobby_code)
            user = self._get_lobby_user(connection, user_id)
            if user is None or user["lobby_code"] != lobby_code:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User is not connected to this lobby.",
                )
            lobby = self._require_lobby(connection, lobby_code)
            if lobby["status"] == "closed":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Voting is already closed.",
                )
            if self._find_contestant(contestant_id) is None:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid contestant selected.",
                )
            connection.execute(
                """
                INSERT INTO votes (lobby_code, user_id, contestant_id)
                VALUES (?, ?, ?)
                ON CONFLICT(lobby_code, user_id) DO UPDATE SET contestant_id = excluded.contestant_id
                """,
                (lobby_code, user_id, contestant_id),
            )
            connection.commit()
            return {"success": True}

    def close_voting(self, lobby_code: str, host_id: str) -> dict:
        with self._lock, self._connect() as connection:
            self._require_host(connection, lobby_code, host_id)
            connection.execute(
                "UPDATE lobbies SET status = 'closed' WHERE code = ?",
                (lobby_code,),
            )
            connection.commit()
            return {"status": "closed"}

    def reset_lobby(self, lobby_code: str, host_id: str) -> dict:
        with self._lock, self._connect() as connection:
            self._require_host(connection, lobby_code, host_id)
            connection.execute("DELETE FROM votes WHERE lobby_code = ?", (lobby_code,))
            connection.execute("DELETE FROM lobby_users WHERE lobby_code = ?", (lobby_code,))
            connection.execute(
                "UPDATE lobbies SET status = 'waiting', host_id = NULL WHERE code = ?",
                (lobby_code,),
            )
            connection.commit()
            return self._serialize_session_state(connection, lobby_code)

    def remove_session_user(self, lobby_code: str, user_id: str) -> dict | None:
        with self._lock, self._connect() as connection:
            user = self._get_lobby_user(connection, user_id)
            if user is None or user["lobby_code"] != lobby_code:
                return None

            connection.execute(
                "DELETE FROM votes WHERE lobby_code = ? AND user_id = ?",
                (lobby_code, user_id),
            )
            connection.execute(
                "DELETE FROM lobby_users WHERE user_id = ?",
                (user_id,),
            )

            lobby = self._require_lobby(connection, lobby_code)
            if lobby["host_id"] == user_id:
                remaining_users = self._list_lobby_users(connection, lobby_code)
                if remaining_users:
                    promoted = remaining_users[0]
                    connection.execute(
                        """
                        UPDATE lobby_users
                        SET role = CASE WHEN user_id = ? THEN 'host' ELSE 'regular' END,
                            management_role = CASE WHEN user_id = ? THEN 'admin' ELSE 'regular' END
                        WHERE lobby_code = ?
                        """,
                        (promoted["user_id"], promoted["user_id"], lobby_code),
                    )
                    connection.execute(
                        "UPDATE lobbies SET host_id = ? WHERE code = ?",
                        (promoted["user_id"], lobby_code),
                    )
                else:
                    connection.execute(
                        "UPDATE lobbies SET host_id = NULL WHERE code = ?",
                        (lobby_code,),
                    )

            connection.commit()
            return self._serialize_user_row(user)

    def user_in_lobby(self, lobby_code: str, user_id: str) -> bool:
        with self._lock, self._connect() as connection:
            user = self._get_lobby_user(connection, user_id)
            return user is not None and user["lobby_code"] == lobby_code

    def get_results(self, lobby_code: str) -> list[dict]:
        with self._lock, self._connect() as connection:
            return self._get_results(connection, lobby_code)

    def list_managed_users(self) -> list[dict]:
        with self._lock, self._connect() as connection:
            rows = connection.execute(
                """
                SELECT
                    managed_users.id,
                    managed_users.username,
                    managed_users.role,
                    COALESCE(participation_counts.count, 0) AS participation_count
                FROM managed_users
                LEFT JOIN participation_counts
                    ON participation_counts.managed_user_id = managed_users.id
                ORDER BY managed_users.username
                """
            ).fetchall()
            active_names = {
                row["display_name"].strip().lower()
                for row in connection.execute(
                    "SELECT display_name FROM lobby_users",
                ).fetchall()
            }
            return [
                {
                    "id": row["id"],
                    "username": row["username"],
                    "role": row["role"],
                    "participationCount": row["participation_count"],
                    "activeInSession": row["username"].strip().lower() in active_names,
                }
                for row in rows
            ]

    def get_managed_user(self, user_id: str) -> dict:
        with self._lock, self._connect() as connection:
            user = connection.execute(
                """
                SELECT
                    managed_users.id,
                    managed_users.username,
                    managed_users.role,
                    COALESCE(participation_counts.count, 0) AS participation_count
                FROM managed_users
                LEFT JOIN participation_counts
                    ON participation_counts.managed_user_id = managed_users.id
                WHERE managed_users.id = ?
                """,
                (user_id,),
            ).fetchone()
            if user is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found.",
                )
            active = connection.execute(
                """
                SELECT 1
                FROM lobby_users
                WHERE lower(display_name) = lower(?)
                LIMIT 1
                """,
                (user["username"],),
            ).fetchone()
            return {
                "id": user["id"],
                "username": user["username"],
                "role": user["role"],
                "participationCount": user["participation_count"],
                "activeInSession": active is not None,
            }

    def _require_admin(self, connection: sqlite3.Connection, actor_id: str) -> None:
        actor = self._get_lobby_user(connection, actor_id)
        if actor is None or actor["management_role"] != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only an admin can manage users.",
            )

    def create_managed_user(
        self,
        actor_id: str,
        username: str,
        password: str,
        role: str,
    ) -> dict:
        with self._lock, self._connect() as connection:
            self._require_admin(connection, actor_id)
            existing = connection.execute(
                "SELECT id FROM managed_users WHERE lower(username) = lower(?)",
                (username.strip(),),
            ).fetchone()
            if existing is not None:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username already exists.",
                )
            user_id = f"managed_{uuid4().hex[:8]}"
            connection.execute(
                """
                INSERT INTO managed_users (id, username, password, role)
                VALUES (?, ?, ?, ?)
                """,
                (user_id, username.strip(), password, role),
            )
            connection.execute(
                """
                INSERT INTO participation_counts (managed_user_id, count)
                VALUES (?, 0)
                """,
                (user_id,),
            )
            connection.commit()
            return self.get_managed_user(user_id)

    def update_managed_user(
        self,
        actor_id: str,
        user_id: str,
        username: str,
        password: str,
        role: str,
    ) -> dict:
        with self._lock, self._connect() as connection:
            self._require_admin(connection, actor_id)
            current_user = connection.execute(
                "SELECT id FROM managed_users WHERE id = ?",
                (user_id,),
            ).fetchone()
            if current_user is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found.",
                )
            duplicate = connection.execute(
                """
                SELECT id
                FROM managed_users
                WHERE id != ? AND lower(username) = lower(?)
                """,
                (user_id, username.strip()),
            ).fetchone()
            if duplicate is not None:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username already exists.",
                )
            connection.execute(
                """
                UPDATE managed_users
                SET username = ?, password = ?, role = ?
                WHERE id = ?
                """,
                (username.strip(), password, role, user_id),
            )
            connection.commit()
            return self.get_managed_user(user_id)

    def delete_managed_user(self, actor_id: str, user_id: str) -> dict:
        with self._lock, self._connect() as connection:
            self._require_admin(connection, actor_id)
            user = connection.execute(
                "SELECT id, username, role FROM managed_users WHERE id = ?",
                (user_id,),
            ).fetchone()
            if user is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found.",
                )
            if user_id == "admin_seed":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="The seeded admin account cannot be deleted.",
                )
            connection.execute(
                "DELETE FROM managed_users WHERE id = ?",
                (user_id,),
            )
            connection.execute(
                "DELETE FROM participation_counts WHERE managed_user_id = ?",
                (user_id,),
            )
            connection.commit()
            return {
                "id": user["id"],
                "username": user["username"],
                "role": user["role"],
                "participationCount": 0,
                "activeInSession": False,
            }


storage = SQLiteStorage()
