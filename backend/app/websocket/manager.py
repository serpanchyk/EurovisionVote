from __future__ import annotations

from fastapi import WebSocket


class ConnectionManager:
    def __init__(self) -> None:
        self._connections: dict[str, dict[str, WebSocket]] = {}

    async def connect(self, lobby_code: str, user_id: str, websocket: WebSocket) -> None:
        await websocket.accept()
        if lobby_code not in self._connections:
            self._connections[lobby_code] = {}
        self._connections[lobby_code][user_id] = websocket

    def disconnect(self, lobby_code: str, user_id: str) -> None:
        lobby_connections = self._connections.get(lobby_code)
        if lobby_connections is None:
            return
        lobby_connections.pop(user_id, None)
        if not lobby_connections:
            self._connections.pop(lobby_code, None)

    async def send_to_user(self, lobby_code: str, user_id: str, message: dict) -> None:
        websocket = self._connections.get(lobby_code, {}).get(user_id)
        if websocket is not None:
            await websocket.send_json(message)

    async def broadcast(self, lobby_code: str, message: dict) -> None:
        stale_users = []
        for user_id, websocket in self._connections.get(lobby_code, {}).items():
            try:
                await websocket.send_json(message)
            except RuntimeError:
                stale_users.append(user_id)
        for user_id in stale_users:
            self.disconnect(lobby_code, user_id)


manager = ConnectionManager()
