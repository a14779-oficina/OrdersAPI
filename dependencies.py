from models import db
from sqlalchemy.orm import sessionmaker

def get_session():
    session = None
    try:
        # Abrir uma sessão
        Session = sessionmaker(bind=db)
        session = Session()
        yield session # Generator
    finally:
        if session is not None:
            session.close()
