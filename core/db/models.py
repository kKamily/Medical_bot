from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, create_engine
from datetime import datetime

from core.db.database import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True)
    phone = Column(String)
    username = Column(String)
    first_name = Column(String)
    last_name = Column(String)
    full_name = Column(String)
    registered_at = Column(DateTime, default=datetime.utcnow)

class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    specialist_type_id = Column(Integer)
    specialist_id = Column(Integer)
    date = Column(String)

class FAQ(Base):
    __tablename__ = 'faq'
    id = Column(Integer, primary_key=True)
    question = Column(String)
    answer = Column(String)

class AILog(Base):
    __tablename__ = 'ai_logs'
    id = Column(Integer, primary_key=True)
    user_tg_id = Column(Integer, ForeignKey('users.telegram_id'))
    question = Column(String)
    answer = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class SpecialistTypes(Base):
    __tablename__ = 'specialist_types'
    id = Column(Integer, primary_key=True)
    name = Column(String)

class Specialist(Base):
    __tablename__ = 'specialists'
    id = Column(Integer, primary_key=True)
    specialist_type_id = Column(Integer)
    name = Column(String)

