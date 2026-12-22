from fastapi import APIRouter

router = APIRouter()


@router.post("/invoices")
async def create_invoice_item():
    return {"message": "create invoice item"}


@router.get("/")
async def read_invoice_items():
    return {"message": "read invoice items"}


@router.get("/{invoice_item_id}")
async def read_invoice_item(invoice_item_id):
    return {"message": "read invoice item"}


@router.put("/{invoice_item_id}")
async def update_invoice_item():
    return {"message": "update invoice item"}


@router.delete("/{invoice_item_id}")
async def delete_invoice_item():
    return {"message": "delete invoice item"}
