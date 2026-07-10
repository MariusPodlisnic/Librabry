from sqlalchemy import create_engine
from sqlalchemy.orm import Session,sessionmaker,DeclarativeBase

DATABASE_URL = (
    "postgresql+psycopg://postgres:PAROLA_TA@localhost:5432/library_db"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit =False,autoflush=False,bind = engine)

class Base (DeclarativeBase):
    pass