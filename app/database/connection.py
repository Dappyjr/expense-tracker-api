import os

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase, sessionmaker


'''Load environment variables'''
load_dotenv()


'''Database connection configuration'''
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.environ["DB_NAME"],
)


'''Create database engine'''
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


'''Create session factory'''
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


'''Base class for database models'''
class Base(DeclarativeBase):
    pass


'''Database session dependency'''
def get_db():

    with SessionLocal() as db:
        yield db
