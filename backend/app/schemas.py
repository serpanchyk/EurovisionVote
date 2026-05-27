from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, field_validator


SessionStatus = Literal["waiting", "voting", "closed"]
ManagedRole = Literal["admin", "regular"]
SessionRole = Literal["host", "regular"]


class ContestantResponse(BaseModel):
    id: str
    runningOrder: int
    country: str
    artist: str
    song: str


class ContestantsEnvelope(BaseModel):
    contestants: list[ContestantResponse]


class CreateLobbyRequest(BaseModel):
    displayName: str = Field(min_length=1, max_length=32)

    @field_validator("displayName")
    @classmethod
    def validate_display_name(cls, value: str) -> str:
        trimmed = value.strip()
        if not trimmed:
            raise ValueError("Display name cannot be empty.")
        return trimmed


class JoinSessionResponse(BaseModel):
    lobbyCode: str
    userId: str
    displayName: str
    role: SessionRole
    managementRole: ManagedRole


class JoinSessionRequest(CreateLobbyRequest):
    lobbyCode: str = Field(default="GLOBAL", min_length=6, max_length=6)

    @field_validator("lobbyCode")
    @classmethod
    def validate_lobby_code(cls, value: str) -> str:
        normalized = value.strip().upper()
        if len(normalized) != 6 or not normalized.isalnum():
            raise ValueError("Lobby code must be 6 letters or numbers.")
        return normalized


class SessionActionRequest(BaseModel):
    lobbyCode: str = Field(default="GLOBAL", min_length=6, max_length=6)
    hostId: str = Field(min_length=1)

    @field_validator("lobbyCode")
    @classmethod
    def validate_lobby_code(cls, value: str) -> str:
        normalized = value.strip().upper()
        if len(normalized) != 6 or not normalized.isalnum():
            raise ValueError("Lobby code must be 6 letters or numbers.")
        return normalized


class VoteRequest(BaseModel):
    lobbyCode: str = Field(default="GLOBAL", min_length=6, max_length=6)
    userId: str = Field(min_length=1)
    contestantId: str = Field(min_length=1)

    @field_validator("lobbyCode")
    @classmethod
    def validate_lobby_code(cls, value: str) -> str:
        normalized = value.strip().upper()
        if len(normalized) != 6 or not normalized.isalnum():
            raise ValueError("Lobby code must be 6 letters or numbers.")
        return normalized


class SessionUserResponse(BaseModel):
    userId: str
    displayName: str
    role: SessionRole
    managementRole: ManagedRole


class ResultEntryResponse(BaseModel):
    contestantId: str
    country: str
    artist: str
    song: str
    votes: int


class SessionStateResponse(BaseModel):
    lobbyCode: str
    status: SessionStatus
    hostId: str | None
    users: list[SessionUserResponse]
    votes: dict[str, str]
    results: list[ResultEntryResponse]


class SimpleStatusResponse(BaseModel):
    status: SessionStatus


class SuccessResponse(BaseModel):
    success: bool


class ResultsEnvelope(BaseModel):
    results: list[ResultEntryResponse]


class ManagedUserCreateRequest(BaseModel):
    username: str = Field(min_length=1, max_length=32)
    password: str = Field(min_length=1, max_length=64)
    confirmPassword: str = Field(min_length=1, max_length=64)
    role: ManagedRole

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        trimmed = value.strip()
        if not trimmed:
            raise ValueError("Username cannot be empty.")
        return trimmed

    @field_validator("confirmPassword")
    @classmethod
    def validate_password_match(cls, value: str, info) -> str:
        password = info.data.get("password")
        if password is not None and value != password:
            raise ValueError("Password confirmation does not match.")
        return value


class ManagedUserUpdateRequest(BaseModel):
    username: str = Field(min_length=1, max_length=32)
    password: str = Field(min_length=1, max_length=64)
    confirmPassword: str = Field(min_length=1, max_length=64)
    role: ManagedRole

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        trimmed = value.strip()
        if not trimmed:
            raise ValueError("Username cannot be empty.")
        return trimmed

    @field_validator("confirmPassword")
    @classmethod
    def validate_password_match(cls, value: str, info) -> str:
        password = info.data.get("password")
        if password is not None and value != password:
            raise ValueError("Password confirmation does not match.")
        return value


class ManagedUserResponse(BaseModel):
    id: str
    username: str
    role: ManagedRole
    participationCount: int
    activeInSession: bool


class ManagedUsersEnvelope(BaseModel):
    users: list[ManagedUserResponse]
