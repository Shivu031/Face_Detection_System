from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routes import video

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Face Detection API",
    version="1.0.0"
)
# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(video.router)


@app.get("/")
def root():
    return {
        "message": "Face Detection Backend Running"
    }