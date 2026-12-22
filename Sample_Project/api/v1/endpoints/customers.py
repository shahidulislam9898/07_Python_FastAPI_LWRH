from fastapi import APIRouter

router = APIRouter()


@router.post("/")
async def create_customer():
    return {"message": "create customer successfully"}


@router.get("/")
async def read_customers():
    return {"message": "read customer successfully"}


@router.get("/{customer_id}")
async def read_customer():
    return {"message": "read customer successfully"}


@router.post("/{customer_id}")
async def update_customer():
    return {"message": "update customer successfully"}


@router.delete("/{customer_id}")
async def delete_customer():
    return {"message": "delete customer successfully"}


