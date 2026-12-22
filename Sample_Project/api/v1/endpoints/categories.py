from fastapi import APIRouter
router = APIRouter()


@router.post("/")
async def create_category():
    return{"message":"create category successfully"}

@router.get("/")
async def read_categories():
    return{"message":"read category successfully"}

@router.get("/{category_id}")
async def read_category():
    return{"message":"read category successfully"}

@router.put("/{category_id}")
async def update_category():
    return{"message":"update category successfully"}

@router.delete("/{category_id}")
async def delete_category():
    return{"message":"delete category successfully"}