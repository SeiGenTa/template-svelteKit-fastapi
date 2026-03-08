
from sqlmodel import SQLModel, create_engine, Session

from os import environ

DATABASE_URL = environ.get("URL_DB", "sqlite+aiosqlite:///./test.db")
print(f"Using database URL: {DATABASE_URL}")

engine = create_engine(DATABASE_URL, echo=True, future=True)

def get_session():
    with Session(engine) as session:
        yield session