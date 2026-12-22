from fastapi import APIRouter

router = APIRouter()


@router.post("/")
async def create_user():
    return {"message": "user created"}


@router.get("/")
async def read_users():
    return {"message": "read users"}


@router.get("/{user_id}")
async def read_user():
    return {"message": "read user"}


@router.put("/{user_id}")
async def update_user():
    return {"message": "update user"}


@router.delete("/{user_id}")
async def delete_user():
    return {"message": "delete user"}

@router.put("/update-profile")
async def update_profile():
    return {"message": "update profile"}
