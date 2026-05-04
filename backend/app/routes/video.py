from fastapi import APIRouter, UploadFile, File, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import ROIData
from ..utils.face_detector import detect_face_and_draw
import shutil
import os

router = APIRouter()

UPLOAD_DIR = "uploads"
PROCESSED_DIR = "processed"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(PROCESSED_DIR, exist_ok=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# API 1 → Upload Video Feed
@router.post("/upload")
async def upload_video(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_path = f"{UPLOAD_DIR}/{file.filename}"
    processed_path = f"{PROCESSED_DIR}/{file.filename}"

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Detect face + draw ROI
    roi = detect_face_and_draw(file_path, processed_path)

    if roi:
        roi_entry = ROIData(
            frame_id=roi["frame_id"],
            x=roi["x"],
            y=roi["y"],
            width=roi["width"],
            height=roi["height"]
        )

        db.add(roi_entry)
        db.commit()
        db.refresh(roi_entry)

    return {
        "message": "Video processed successfully",
        "filename": file.filename
    }


# API 2 → Serve Processed Video
@router.get("/video/{filename}")
def get_video(filename: str):
    file_path = f"{PROCESSED_DIR}/{filename}"

    if os.path.exists(file_path):
        return FileResponse(
            path=file_path,
            media_type="video/mp4",
            filename=filename
        )

    return {
        "error": "Processed video not found"
    }


# API 3 → Serve ROI Data
@router.get("/roi")
def get_roi(db: Session = Depends(get_db)):
    data = db.query(ROIData).all()
    return data