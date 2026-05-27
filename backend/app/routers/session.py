from fastapi import APIRouter, Query

from ..schemas import (
    CreateLobbyRequest,
    JoinSessionRequest,
    JoinSessionResponse,
    ResultsEnvelope,
    SessionActionRequest,
    SessionStateResponse,
    SimpleStatusResponse,
    SuccessResponse,
    VoteRequest,
)
from ..storage import storage
from ..websocket.manager import manager

router = APIRouter(prefix="/api/session", tags=["session"])


async def broadcast_session_snapshot(lobby_code: str) -> None:
    await manager.broadcast(
        lobby_code,
        {
            "type": "session_snapshot",
            "payload": storage.get_session_state(lobby_code),
        },
    )


@router.get("", response_model=SessionStateResponse)
async def get_session(lobbyCode: str = Query("GLOBAL", min_length=6, max_length=6)) -> dict:
    return storage.get_session_state(lobbyCode.upper())


@router.post("/create", response_model=JoinSessionResponse)
async def create_lobby(request: CreateLobbyRequest) -> dict:
    return storage.create_lobby(request.displayName)


@router.post("/join", response_model=JoinSessionResponse)
async def join_session(request: JoinSessionRequest) -> dict:
    user = storage.join_lobby(request.displayName, request.lobbyCode)
    await manager.broadcast(
        request.lobbyCode,
        {"type": "user_joined", "payload": user},
    )
    await broadcast_session_snapshot(request.lobbyCode)
    return user


@router.post("/start", response_model=SimpleStatusResponse)
async def start_session(request: SessionActionRequest) -> dict:
    response = storage.start_voting(request.lobbyCode, request.hostId)
    await manager.broadcast(
        request.lobbyCode,
        {"type": "session_started", "payload": response},
    )
    await broadcast_session_snapshot(request.lobbyCode)
    return response


@router.post("/vote", response_model=SuccessResponse)
async def submit_vote(request: VoteRequest) -> dict:
    response = storage.submit_vote(
        request.lobbyCode,
        request.userId,
        request.contestantId,
    )
    await manager.broadcast(
        request.lobbyCode,
        {
            "type": "vote_submitted",
            "payload": {
                "lobbyCode": request.lobbyCode,
                "userId": request.userId,
                "contestantId": request.contestantId,
            },
        },
    )
    await manager.broadcast(
        request.lobbyCode,
        {
            "type": "results_updated",
            "payload": {
                "lobbyCode": request.lobbyCode,
                "results": storage.get_results(request.lobbyCode),
            },
        },
    )
    await broadcast_session_snapshot(request.lobbyCode)
    return response


@router.post("/close", response_model=SimpleStatusResponse)
async def close_session(request: SessionActionRequest) -> dict:
    response = storage.close_voting(request.lobbyCode, request.hostId)
    await manager.broadcast(
        request.lobbyCode,
        {"type": "session_closed", "payload": response},
    )
    await manager.broadcast(
        request.lobbyCode,
        {
            "type": "results_updated",
            "payload": {
                "lobbyCode": request.lobbyCode,
                "results": storage.get_results(request.lobbyCode),
            },
        },
    )
    await broadcast_session_snapshot(request.lobbyCode)
    return response


@router.post("/reset", response_model=SessionStateResponse)
async def reset_session(request: SessionActionRequest) -> dict:
    response = storage.reset_lobby(request.lobbyCode, request.hostId)
    await manager.broadcast(
        request.lobbyCode,
        {"type": "session_reset", "payload": response},
    )
    await broadcast_session_snapshot(request.lobbyCode)
    return response


@router.get("/results", response_model=ResultsEnvelope)
async def get_results(lobbyCode: str = Query("GLOBAL", min_length=6, max_length=6)) -> dict:
    return {"results": storage.get_results(lobbyCode.upper())}
