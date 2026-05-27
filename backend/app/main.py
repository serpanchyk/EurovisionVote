from pathlib import Path

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .routers import contestants, session, users
from .routers.session import broadcast_session_snapshot
from .storage import storage
from .websocket.manager import manager

BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BASE_DIR / "frontend"
INDEX_FILE = FRONTEND_DIR / "public" / "index.html"

app = FastAPI(title="EuroVote 2026 Party")

app.include_router(contestants.router)
app.include_router(session.router)
app.include_router(users.router)

app.mount("/src", StaticFiles(directory=FRONTEND_DIR / "src"), name="src")


@app.websocket("/ws/session")
async def session_websocket(websocket: WebSocket, userId: str, lobbyCode: str) -> None:
    lobby_code = lobbyCode.upper()
    if not storage.user_in_lobby(lobby_code, userId):
        await websocket.accept()
        await websocket.send_json(
            {
                "type": "error",
                "payload": {"message": "User is not part of this lobby."},
            },
        )
        await websocket.close(code=1008)
        return

    await manager.connect(lobby_code, userId, websocket)
    await manager.send_to_user(
        lobby_code,
        userId,
        {
            "type": "session_snapshot",
            "payload": storage.get_session_state(lobby_code),
        },
    )
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(lobby_code, userId)
        removed_user = storage.remove_session_user(lobby_code, userId)
        if removed_user is not None:
            await manager.broadcast(
                lobby_code,
                {"type": "user_left", "payload": removed_user},
            )
            await broadcast_session_snapshot(lobby_code)


@app.get("/")
async def serve_index() -> FileResponse:
    return FileResponse(INDEX_FILE)


@app.get("/{full_path:path}")
async def serve_spa(full_path: str) -> FileResponse:
    if full_path.startswith("api/") or full_path.startswith("ws/"):
        raise HTTPException(status_code=404, detail="Not found.")
    return FileResponse(INDEX_FILE)
