from sqlalchemy.orm import Session
from schemas.user import LoginRequest, RegistrationRequest, SendOTPRequest, VerifyOTPRequest,   SetPasswordRequest, UserCreate, UserUpdate
from models.user import User

"""
Service itself is a small function
    - DB Session 
    - Request Object -> Body, Params
    - DB Query + Login 
    - Return result 
"""

def login_user (db: Session, request: LoginRequest):
    pass

def register_user (db: Session, request: RegistrationRequest):
    pass

def send_otp (db: Session, request: SendOTPRequest):
    pass

def verify_otp (db: Session, request: VerifyOTPRequest):
    pass

def set_password (db: Session, request: SetPasswordRequest):
    pass

