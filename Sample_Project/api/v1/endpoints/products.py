from fastapi import APIRouter
router = APIRouter()

@router.post("/")
async def create_product():
    return {"message": "create product"}


@router.get("/")
async def read_products():
    return {"message": "read products"}


@router.get("/{product_id}")
async def read_product():
    return {"message": "read product"}


@router.put("/{product_id}")
async def update_product():
    return {"message": "update product"}

@router.delete("/{product_id}")
async def delete_product():
    return {"message": "delete product"}