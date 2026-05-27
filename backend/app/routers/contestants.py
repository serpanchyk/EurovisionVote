from fastapi import APIRouter

from ..schemas import ContestantsEnvelope
from ..storage import storage

router = APIRouter(prefix="/api/contestants", tags=["contestants"])


@router.get("", response_model=ContestantsEnvelope)
async def get_contestants() -> dict:
    return {"contestants": storage.list_contestants()}
