# Real-Time Face Detection Video Streaming System

## Overview

This project is a **containerized full-stack application** that:

* Accepts a video upload
* Detects a face in each frame
* Draws a bounding box (**ROI - Region of Interest**) around the face
* Stores ROI data in a MySQL database
* Serves processed video and ROI data via APIs

---

## Tech Stack

### Backend

* FastAPI
* SQLAlchemy
* MySQL
* face_recognition (for face detection)
* ImageIO (video processing)

### Frontend

* React.js

### DevOps

* Docker
* Docker Compose

---

## Project Structure

```
project-root/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── database.py
│   │   ├── routes/
│   │   ├── utils/
│   │   └── schemas.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

---

## 🚀 Features

* Upload video via API or UI
* Face detection per frame
* ROI (bounding box) extraction
* Processed video generation
* ROI data stored in MySQL
* REST APIs for video + ROI
* Dockerized full stack setup

---

## API Endpoints

### 1. Upload Video

```
POST /upload
```

### 2. Get Processed Video

```
GET /video/{filename}
```

### 3. Get ROI Data

```
GET /roi
```

---

## Setup Instructions

### Run using Docker

```bash
docker-compose up --build
```

---

### Access Services

| Service  | URL                        |
| -------- | -------------------------- |
| Frontend | http://localhost:3000      |
| Backend  | http://localhost:8000      |
| API Docs | http://localhost:8000/docs |

---

## How to Use

1. Open frontend
2. Upload a video
3. Wait for processing (loader shown)
4. View processed video with face bounding box
5. Fetch ROI data from API

---

## Database Schema

### ROI Table

| Field    | Type |
| -------- | ---- |
| id       | int  |
| frame_id | int  |
| x        | int  |
| y        | int  |
| width    | int  |
| height   | int  |

---

## Error Handling

* Invalid file upload → 400 error
* No face detected → handled gracefully
* Video not found → 404 error

---

## Security

* File type validation (video only)
* Basic input validation
* Environment-based DB config

---

## Testing

* API tested via Swagger UI
* Manual testing via frontend

---

## Docker Services

* `frontend` → React app
* `backend` → FastAPI server
* `db` → MySQL database

---

## Design Decisions

* Used FastAPI for speed and simplicity
* MySQL for structured ROI storage
* Docker for reproducible environment
* Separated layers (routes, utils, models)

---

## Known Limitations

* Assumes only one face per video
* Processing may be slow for large videos
* No authentication implemented

---

## How to Stop

```bash
docker-compose down
```

---
