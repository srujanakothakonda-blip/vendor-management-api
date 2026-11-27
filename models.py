from sqlalchemy import Column, Integer, String, Float
from database import Base


class VendorDB(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    email = Column(String, nullable=False)
    country = Column(String, nullable=False)
    rating = Column(Float, nullable=False)


class VendorPerformanceDB(Base):
    __tablename__ = "vendor_performance"

    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, nullable=False)
    on_time_delivery = Column(Float, nullable=False)
    quality_score = Column(Float, nullable=False)
    response_score = Column(Float, nullable=False)
    cost_score = Column(Float, nullable=False)
    overall_score = Column(Float, nullable=False)
    risk_level = Column(String, nullable=False)