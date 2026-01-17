import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models import Base


TEST_DB_URL = "postgresql://myuser:mypassword@localhost:5432/mydatabase"


@pytest.fixture(scope="function")
def session(engine):
   
    connection = engine.connect()
    transaction = connection.begin()
    Session = sessionmaker(bind=connection)
    session = Session()

    yield session

    session.close()
    transaction.rollback()  
    connection.close()