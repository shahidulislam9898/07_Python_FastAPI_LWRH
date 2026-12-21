from sqlalchemy.orm import relationship
from sqlalchemy import BigInteger, Column, String, TIMESTAMP
from datetime import datetime, timezone

from models.base import Base


class User(Base):
    __table_name__ = "users"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    mobile = Column(String, nullable=False)
    password = Column(String, nullable=False)
    otp = Column(String, nullable=False)
    create_at = Column(
        TIMESTAMP,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
    updated_at = Column(
        TIMESTAMP,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationship
    # table_name                        model_name                single_user
    categories = relationship("Category", back_populates="user")
    products = relationship("Product", back_populates="user")
    invoices = relationship("Invoice", back_populates="user")
    invoice_products = relationship("InvoiceProduct", back_populates="user")
    customers = relationship("Customer", back_populates="user")
