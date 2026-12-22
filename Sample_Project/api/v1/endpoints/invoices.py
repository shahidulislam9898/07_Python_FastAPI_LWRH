from fastapi import APIRouter

router = APIRouter()


@router.post("/")
async def create_invoice():
    return {"message": "create_invoice"}


@router.get("/")
async def read_invoices():
    return {"message": "read_invoices"}


@router.get("/{invoice_id}")
async def read_invoice():
    return {"message": "read_invoice"}


@router.put("/{invoice_id}")
async def update_invoice():
    return {"message": "update_invoice"}


@router.delete("/{invoice_id}")
async def delete_invoice():
    return {"message": "delete_invoice"}


