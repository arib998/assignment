import os
import re
import shutil
import mimetypes
from pathlib import Path
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Request
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal, engine, Base
import models, schemas, crud


#uploads folder
BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Assignment")


Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/items/", response_model=List[schemas.ItemOut])
def list_items(db: Session = Depends(get_db)):
    return crud.get_items(db)

@app.post("/items/", response_model=schemas.ItemOut, status_code=201)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    return crud.create_item(db, item)

@app.get("/items/{item_id}", response_model=schemas.ItemOut)
def get_item(item_id: int, db: Session = Depends(get_db)):
    db_item = crud.get_item(db, item_id)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

@app.put("/items/{item_id}", response_model=schemas.ItemOut)
def update_item(item_id: int, item: schemas.ItemUpdate, db: Session = Depends(get_db)):
    updated = crud.update_item(db, item_id, item)
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_item(db, item_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Item not found")
    return

@app.post("/items/reorder", status_code=200)
def reorder(endpoint_order: List[int], db: Session = Depends(get_db)):

    crud.reorder_items(db, endpoint_order)
    return {"ok": True}

# Video upload 
@app.post("/upload-video/", status_code=201)
async def upload_video(file: UploadFile = File(...)):


    ext = Path(file.filename).suffix.lower()
    allowed = {".mp4", ".mov", ".mkv", ".webm", ".avi"}
    if ext not in allowed:
        raise HTTPException(status_code=400, detail="Unsupported file type")


    import time
    safe_name = f"{int(time.time())}_{file.filename}"
    dest = UPLOAD_DIR / safe_name
    with open(dest, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return {"filename": safe_name, "url": f"/videos/{safe_name}"}

