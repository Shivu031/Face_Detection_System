from pydantic import BaseModel
from datetime import datetime

class ROIResponse(BaseModel):
    id: int
    frame_id: int
    x: int
    y: int
    width: int
    height: int
    timestamp: datetime

    class Config:
        orm_mode = True