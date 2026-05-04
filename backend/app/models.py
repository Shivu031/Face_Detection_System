from sqlalchemy import Column, Integer, DateTime
from datetime import datetime
from .database import Base

class ROIData(Base):
    __tablename__ = "roi_data"

    id = Column(Integer, primary_key=True, index=True)
    frame_id = Column(Integer)
    x = Column(Integer)
    y = Column(Integer)
    width = Column(Integer)
    height = Column(Integer)
    timestamp = Column(DateTime, default=datetime.utcnow)