from fastapi import APIRouter, Depends
from dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me")
def read_current_user(current_user: dict = Depends(get_current_user)):
    user_info = current_user.copy()
    user_info.pop("password", None)
    return user_info