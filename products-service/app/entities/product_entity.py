from sqlalchemy import Integer, String, Float
from app.configs.database_config import Base
from sqlalchemy.orm import Mapped, mapped_column


class ProductEntity(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, index=True, nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
