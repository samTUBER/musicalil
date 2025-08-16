
from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter()

class UserStatus(BaseModel):
    user_id: str
    linked_accounts: dict = {}

@router.get('/me', response_model=UserStatus)
async def me():
    # Stub: frontend will show Supabase user; backend can return linked accounts in future
    return UserStatus(user_id='anonymous', linked_accounts={})
