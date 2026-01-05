from autodrift.db.session import engine
from autodrift.db.base import Base
from autodrift.db import models

def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()