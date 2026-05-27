from fastapi import APIRouter, Header

from ..schemas import (
    ManagedUserCreateRequest,
    ManagedUserResponse,
    ManagedUsersEnvelope,
    ManagedUserUpdateRequest,
)
from ..storage import storage

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("", response_model=ManagedUsersEnvelope)
async def list_users() -> dict:
    return {"users": storage.list_managed_users()}


@router.get("/{user_id}", response_model=ManagedUserResponse)
async def get_user(user_id: str) -> dict:
    return storage.get_managed_user(user_id)


@router.post("", response_model=ManagedUserResponse)
async def create_user(
    request: ManagedUserCreateRequest,
    x_actor_id: str = Header(alias="X-Actor-Id"),
) -> dict:
    return storage.create_managed_user(
        actor_id=x_actor_id,
        username=request.username,
        password=request.password,
        role=request.role,
    )


@router.put("/{user_id}", response_model=ManagedUserResponse)
async def update_user(
    user_id: str,
    request: ManagedUserUpdateRequest,
    x_actor_id: str = Header(alias="X-Actor-Id"),
) -> dict:
    return storage.update_managed_user(
        actor_id=x_actor_id,
        user_id=user_id,
        username=request.username,
        password=request.password,
        role=request.role,
    )


@router.delete("/{user_id}", response_model=ManagedUserResponse)
async def delete_user(
    user_id: str,
    x_actor_id: str = Header(alias="X-Actor-Id"),
) -> dict:
    return storage.delete_managed_user(actor_id=x_actor_id, user_id=user_id)
