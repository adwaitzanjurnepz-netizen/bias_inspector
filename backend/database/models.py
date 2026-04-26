from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class AnalysisRun(Base):
    __tablename__ = "analysis_runs"

    id = Column(Integer, primary_key=True, index=True)
    dataset_name = Column(String, index=True)
    sensitive_attribute = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    metrics_json = Column(JSON) # Store computed metrics
    ai_suggestions_json = Column(JSON) # Store suggestions
