from fastapi import APIRouter

router = APIRouter()


@router.post("/login")
async def login():
    return {"message": "Login Successfully"}


@router.post("/registration")
async def registration():
    return {"message": "Registration Successfully"}


@router.post("/send_otp")
async def send_otp():
    return {"message": "OTP sent successfully"}


@router.post("/verify_otp")
async def verify_otp():
    return {"message": "OTP verify successfully"}


@router.post("/setpassword")
async def setpass():
    return {"message": "set password successfully"}
