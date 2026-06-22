from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Boolean, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import datetime

Base = declarative_base()

class UserPreference(Base):
    __tablename__ = "user_preferences"
    id = Column(Integer, primary_key=True)
    user_id = Column(String, unique=True, index=True)
    theme = Column(String, default="dark")
    voice_enabled = Column(Boolean, default=True)
    auto_execute = Column(Boolean, default=False)
    settings = Column(JSON)

class TaskRecord(Base):
    __tablename__ = "task_records"
    id = Column(Integer, primary_key=True)
    task_name = Column(String)
    agent_id = Column(String)
    start_time = Column(DateTime, default=datetime.datetime.utcnow)
    end_time = Column(DateTime)
    duration = Column(Float)
    status = Column(String)
    workflow_id = Column(String, nullable=True)

class WorkflowPattern(Base):
    __tablename__ = "workflow_patterns"
    id = Column(Integer, primary_key=True)
    trigger_text = Column(String)
    steps = Column(JSON)
    success_rate = Column(Float, default=0.0)
    times_used = Column(Integer, default=0)
    last_optimized = Column(DateTime)
