from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

import models
from database import engine, SessionLocal


# Create database tables
models.Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Vendor Management API",
    description="Enterprise API for managing vendors and vendor performance",
    version="1.0.0"
)


# ----------------------------
# Pydantic Models
# ----------------------------

class Vendor(BaseModel):
    name: str
    category: str
    email: str
    country: str
    rating: float


class VendorPerformance(BaseModel):
    on_time_delivery: float
    quality_score: float
    response_score: float
    cost_score: float


# ----------------------------
# Database Session
# ----------------------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ----------------------------
# Home Endpoint
# ----------------------------

@app.get("/")
def home():
    return {
        "message": "Vendor Management API is running",
        "status": "success"
    }


# ----------------------------
# Create Vendor
# ----------------------------

@app.post("/vendors")
def create_vendor(
    vendor: Vendor,
    db: Session = Depends(get_db)
):
    db_vendor = models.VendorDB(
        name=vendor.name,
        category=vendor.category,
        email=vendor.email,
        country=vendor.country,
        rating=vendor.rating
    )

    db.add(db_vendor)
    db.commit()
    db.refresh(db_vendor)

    return {
        "message": "Vendor created successfully",
        "vendor": {
            "id": db_vendor.id,
            "name": db_vendor.name,
            "category": db_vendor.category,
            "email": db_vendor.email,
            "country": db_vendor.country,
            "rating": db_vendor.rating
        }
    }


# ----------------------------
# Get All Vendors
# ----------------------------

@app.get("/vendors")
def get_vendors(
    db: Session = Depends(get_db)
):
    vendors = db.query(models.VendorDB).all()

    return {
        "total": len(vendors),
        "vendors": [
            {
                "id": vendor.id,
                "name": vendor.name,
                "category": vendor.category,
                "email": vendor.email,
                "country": vendor.country,
                "rating": vendor.rating
            }
            for vendor in vendors
        ]
    }


# ----------------------------
# Get Vendor by ID
# ----------------------------

@app.get("/vendors/{vendor_id}")
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    vendor = db.query(models.VendorDB).filter(
        models.VendorDB.id == vendor_id
    ).first()

    if vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    return {
        "id": vendor.id,
        "name": vendor.name,
        "category": vendor.category,
        "email": vendor.email,
        "country": vendor.country,
        "rating": vendor.rating
    }


# ----------------------------
# Update Vendor
# ----------------------------

@app.put("/vendors/{vendor_id}")
def update_vendor(
    vendor_id: int,
    vendor: Vendor,
    db: Session = Depends(get_db)
):
    db_vendor = db.query(models.VendorDB).filter(
        models.VendorDB.id == vendor_id
    ).first()

    if db_vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    db_vendor.name = vendor.name
    db_vendor.category = vendor.category
    db_vendor.email = vendor.email
    db_vendor.country = vendor.country
    db_vendor.rating = vendor.rating

    db.commit()
    db.refresh(db_vendor)

    return {
        "message": "Vendor updated successfully",
        "vendor": {
            "id": db_vendor.id,
            "name": db_vendor.name,
            "category": db_vendor.category,
            "email": db_vendor.email,
            "country": db_vendor.country,
            "rating": db_vendor.rating
        }
    }


# ----------------------------
# Delete Vendor
# ----------------------------

@app.delete("/vendors/{vendor_id}")
def delete_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    db_vendor = db.query(models.VendorDB).filter(
        models.VendorDB.id == vendor_id
    ).first()

    if db_vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    db.delete(db_vendor)
    db.commit()

    return {
        "message": "Vendor deleted successfully",
        "vendor_id": vendor_id
    }


# ----------------------------
# Add Vendor Performance
# ----------------------------

@app.post("/vendors/{vendor_id}/performance")
def add_vendor_performance(
    vendor_id: int,
    performance: VendorPerformance,
    db: Session = Depends(get_db)
):
    vendor = db.query(models.VendorDB).filter(
        models.VendorDB.id == vendor_id
    ).first()

    if vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    overall_score = (
        performance.on_time_delivery * 0.35
        + performance.quality_score * 0.30
        + performance.response_score * 0.20
        + performance.cost_score * 0.15
    )

    overall_score = round(overall_score, 2)

    if overall_score >= 80:
        risk_level = "Low"
    elif overall_score >= 60:
        risk_level = "Medium"
    else:
        risk_level = "High"

    db_performance = models.VendorPerformanceDB(
        vendor_id=vendor_id,
        on_time_delivery=performance.on_time_delivery,
        quality_score=performance.quality_score,
        response_score=performance.response_score,
        cost_score=performance.cost_score,
        overall_score=overall_score,
        risk_level=risk_level
    )

    db.add(db_performance)
    db.commit()
    db.refresh(db_performance)

    return {
        "message": "Vendor performance recorded successfully",
        "performance": {
            "id": db_performance.id,
            "vendor_id": db_performance.vendor_id,
            "on_time_delivery": db_performance.on_time_delivery,
            "quality_score": db_performance.quality_score,
            "response_score": db_performance.response_score,
            "cost_score": db_performance.cost_score,
            "overall_score": db_performance.overall_score,
            "risk_level": db_performance.risk_level
        }
    }


# ----------------------------
# Get Vendor Performance
# ----------------------------

@app.get("/vendors/{vendor_id}/performance")
def get_vendor_performance(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    vendor = db.query(models.VendorDB).filter(
        models.VendorDB.id == vendor_id
    ).first()

    if vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    performance_records = db.query(
        models.VendorPerformanceDB
    ).filter(
        models.VendorPerformanceDB.vendor_id == vendor_id
    ).all()

    return {
        "vendor_id": vendor_id,
        "vendor_name": vendor.name,
        "total_records": len(performance_records),
        "performance": [
            {
                "id": record.id,
                "on_time_delivery": record.on_time_delivery,
                "quality_score": record.quality_score,
                "response_score": record.response_score,
                "cost_score": record.cost_score,
                "overall_score": record.overall_score,
                "risk_level": record.risk_level
            }
            for record in performance_records
        ]
    }