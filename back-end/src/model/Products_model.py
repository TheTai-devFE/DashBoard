from typing import Optional, List
from sqlmodel import SQLModel, Field, Column, Relationship
import sqlalchemy.dialects.postgresql as pg
from enum import Enum
import uuid
from datetime import datetime


class ImageType(str, Enum):
    MARKETING = "marketing"
    REAL = "Real"
    TECHNICAL = "Technical"


class ProductCategory(SQLModel, table=True):
    __tablename__ = "product_categories"

    uid: uuid.UUID = Field(sa_column=Column(pg.UUID, primary_key=True, nullable=False))
    name: str = Field(unique=True, nullable=False, max_length=100)
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    products: List["Product"] = Relationship(back_populates="category")


class Product(SQLModel, table=True):
    __tablename__ = "products"

    uid: uuid.UUID = Field(sa_column=Column(pg.UUID, primary_key=True, nullable=False))
    name: str = Field(nullable=False, max_length=255)
    code: str = Field(unique=True, nullable=False)
    description: str
    price: float = Field(nullable=False, description="Giá mặc định của sản phẩm")
    min_price: float = Field(default=0, description="Gía thấp nhất")
    stock: int = Field(default=0)
    low_stock: int = Field(default=5)

    category_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="product_category.uid"
    )

    is_deleted: bool = Field(default=False)
    deleted_at: Optional[datetime] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship

    category: Optional[ProductCategory] = Relationship(back_populates="products")
    Images: List["ProductImage"] = Relationship(
        back_populates="product",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )


class ProductImage(SQLModel, table=True):
    __tablename__ = "product_images"

    uid: uuid.UUID = Field(sa_column=Column(pg.UUID, primary_key=True))

    product_id: uuid.UUID = Field(foreign_key="products.uid", nullable=False)

    # Image Info
    image_url: str = Field(nullable=False, max_length=500)
    image_type: ImageType = Field(
        default=ImageType.MARKETING, sa_column=Column(pg.Enum(ImageType))
    )

    # Metadata
    alt_text: Optional[str] = Field(default=None, max_length=255)
    is_primary: bool = Field(default=False)  # Ảnh đại diện chính
    display_order: int = Field(default=0)  # Thứ tự hiển thị

    # Timestamps
    uploaded_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    product: Optional[Product] = Relationship(back_populates="Images")
