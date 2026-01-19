import os
from contextlib import contextmanager
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy import create_engine

from dotenv import load_dotenv

load_dotenv()


engine = create_engine(os.getenv("full_conn_string"),echo=False)

SessionLocal = sessionmaker(
    bind=engine, 
    autocommit=False, 
    autoflush=False)



@contextmanager
def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
    finally:
        db.close()






