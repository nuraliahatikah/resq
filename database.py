import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
DATABASE_URL_UNPOOLED = os.getenv("DATABASE_URL_UNPOOLED")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not configured in .env")


def create_database_engine(url: str):
    parsed_url = make_url(url)
    if parsed_url.drivername in {
        "postgres",
        "postgresql",
        "postgresql+psycopg",
    }:
        parsed_url = parsed_url.set(drivername="postgresql+psycopg2")

    return create_engine(
        parsed_url,
        echo=False,
        pool_pre_ping=True,
    )


engine = create_database_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    pass