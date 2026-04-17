from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:9588@localhost:5432/Telusko"
engine = create_engine(db_url)

#sessionLocal = sessionmaker(autocommet = False, autoflush= False, bind = engine)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

