from database import Base
from sqlalchemy import Column, Integer, String,Float

class movies(Base):
    __tablename__ = 'movieTable'

    id = Column(Integer, primary_key=True , index= True)
    title = Column(String)
    director = Column(String)
    genre = Column(String)
    duration = Column(Integer)
    rating = Column(Float)
    
# class Users(Base):
#     __tablename__ = 'users'

#     id = Column(Integer, primary_key=True, index=True)
#     email = Column(String, unique=True)
#     username = Column(String, unique=True)
#     firstname = Column(String)
#     lastname = Column(String)
#     hash_password = Column(String)
#     is_active = Column(Boolean, default=True)
#     role = Column(String)
