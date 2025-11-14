from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float, Text, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    image_url = Column(Text)
    url = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    variants = relationship("Variant", back_populates="product")

class Variant(Base):
    __tablename__ = "variants"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, Foreign_key("products.id"))
    name = Column(String)
    original_price = Column(Float)
    flash_price = Column(Float)
    discount_percent = Column(Float)
    stock = Column(Integer)
    flash_end_time = Column(Integer)
    url = Column(Text)
    product = relationship("Product", back_populates="variants")
