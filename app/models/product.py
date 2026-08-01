"""Product ORM model — Oriflame Pakistan skin care catalog."""

from sqlalchemy import JSON, Boolean, Float, String, Text, true
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base, CreatedAtMixin, UpdatedAtMixin


class Product(CreatedAtMixin, UpdatedAtMixin, Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    product_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    product_range: Mapped[str | None] = mapped_column(String(100), index=True)
    price: Mapped[float | None] = mapped_column(Float, index=True)
    currency: Mapped[str] = mapped_column(
        String(10), nullable=False, default="PKR", server_default="PKR"
    )
    image_url: Mapped[str | None] = mapped_column(Text)
    product_url: Mapped[str | None] = mapped_column(Text)
    description: Mapped[str | None] = mapped_column(Text)
    benefits: Mapped[str | None] = mapped_column(Text)
    ingredients: Mapped[str | None] = mapped_column(Text)
    how_to_use: Mapped[str | None] = mapped_column(Text)
    skin_types: Mapped[list[str] | None] = mapped_column(JSON)
    skin_concerns: Mapped[list[str] | None] = mapped_column(JSON)
    age_group: Mapped[str | None] = mapped_column(String(50))
    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True, server_default=true()
    )

    def __repr__(self) -> str:
        return (
            f"<Product id={self.id} product_name={self.product_name!r} "
            f"product_range={self.product_range!r} price={self.price} "
            f"currency={self.currency!r} is_active={self.is_active}>"
        )
