from __future__ import annotations

from datetime import date
from typing import Optional

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from .database import engine, get_db
from . import models, schemas

load_dotenv()

# Create tables (dev only). In real projects you'd use Alembic migrations instead.
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Job Application Tracker API",
    version="0.1.0",
    swagger_ui_parameters={
        "customCssUrl": "/static/swagger.css",
    },
)

# Static files (safe even if you don't use it right now)
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", response_class=HTMLResponse)
def homepage():
    # Homepage with links (NO OpenAPI JSON button)
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Job Application Tracker API</title>
  <style>
    body{font-family:system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial; margin:40px; line-height:1.5;}
    .card{max-width:780px; border:1px solid #e5e7eb; border-radius:14px; padding:24px;}
    .btn{display:inline-block; padding:10px 14px; border-radius:10px; border:1px solid #d1d5db; text-decoration:none; margin-right:10px;}
    .muted{color:#6b7280;}
    code{background:#f3f4f6; padding:2px 6px; border-radius:6px;}
  </style>
</head>
<body>
  <div class="card">
    <h1 style="margin:0 0 6px 0;">Job Application Tracker API</h1>
    <p class="muted" style="margin:0 0 18px 0;">
      A small REST API to track job applications (FastAPI + PostgreSQL).
    </p>

    <p style="margin:0 0 14px 0;">
      <a class="btn" href="/docs">Swagger UI</a>
      <a class="btn" href="/redoc">ReDoc</a>
      
    </p>

    <p class="muted" style="margin:0;">
      Base URL: <code>http://127.0.0.1:8000</code>
    </p>
  </div>
</body>
</html>"""


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/applications", response_model=schemas.ApplicationOut, status_code=201)
def create_application(payload: schemas.ApplicationCreate, db: Session = Depends(get_db)):
    data = payload.model_dump() if hasattr(payload, "model_dump") else payload.dict()
    obj = models.Application(**data)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@app.get("/applications", response_model=list[schemas.ApplicationOut])
def list_applications(
    # Filtering
    status: Optional[schemas.ApplicationStatus] = None,
    company: Optional[str] = None,
    role_title: Optional[str] = None,
    from_date: Optional[date] = None,
    to_date: Optional[date] = None,
    # Pagination
    page: int = Query(1, ge=1, description="Page number (starts at 1)"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    db: Session = Depends(get_db),
):
    query = db.query(models.Application)

    if status is not None:
        query = query.filter(models.Application.status == status)

    if company:
        query = query.filter(models.Application.company.ilike(f"%{company}%"))

    if role_title:
        query = query.filter(models.Application.role_title.ilike(f"%{role_title}%"))

    if from_date:
        query = query.filter(models.Application.applied_date >= from_date)

    if to_date:
        query = query.filter(models.Application.applied_date <= to_date)

    query = query.order_by(models.Application.created_at.desc())

    offset = (page - 1) * page_size
    return query.offset(offset).limit(page_size).all()


@app.get("/applications/{app_id}", response_model=schemas.ApplicationOut)
def get_application(app_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Application).filter(models.Application.id == app_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Application not found")
    return obj


@app.put("/applications/{app_id}", response_model=schemas.ApplicationOut)
def update_application(app_id: int, payload: schemas.ApplicationUpdate, db: Session = Depends(get_db)):
    obj = db.query(models.Application).filter(models.Application.id == app_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Application not found")

    data = payload.model_dump(exclude_unset=True) if hasattr(payload, "model_dump") else payload.dict(exclude_unset=True)
    for k, v in data.items():
        setattr(obj, k, v)

    db.commit()
    db.refresh(obj)
    return obj


@app.delete("/applications/{app_id}", status_code=204)
def delete_application(app_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Application).filter(models.Application.id == app_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Application not found")

    db.delete(obj)
    db.commit()
    return None
