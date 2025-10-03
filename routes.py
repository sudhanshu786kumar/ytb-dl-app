from fastapi import APIRouter

router = APIRouter()

@router.get("/sedmousers")
def get_users():
    return {"message": "List of users"}