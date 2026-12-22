from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.base import Base

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/postgres"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=True, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    Base.metadata.create_all(bind=engine)

# autocommit = False -----> Insert ------> commit() need to commit for updating data
# autocommit = True ------> Insert ------. no need to commit() for updating data

# autoflash  = True
"""
    1 insert
    2. select
    final result new data 01
"""

# autoflash  = False
"""
    1 insert
    2. select
    final result new data 01

"""
