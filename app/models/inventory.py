from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.product import Product


class Inventory(BaseModel):
    __tablename__ = "inventory"

    __table_args__ = (
        CheckConstraint(
            "quantity >= 0",
            name="ck_inventory_quantity_non_negative",
        ),
        CheckConstraint(
            "reserved_quantity >= 0",
            name="ck_inventory_reserved_non_negative",
        ),
        CheckConstraint(
            "reserved_quantity <= quantity",
            name="ck_inventory_reserved_lte_quantity",
        ),
        CheckConstraint(
            "low_stock_threshold >= 0",
            name="ck_inventory_low_stock_threshold_non_negative",
        ),
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
        index=True,
    )

    quantity: Mapped[int] = mapped_column(
        default=0,
        nullable=False,
    )

    reserved_quantity: Mapped[int] = mapped_column(
        default=0,
        nullable=False,
    )

    low_stock_threshold: Mapped[int] = mapped_column(
        default=5,
        nullable=False,
    )

    product: Mapped["Product"] = relationship(
        "Product",
        back_populates="inventory",
    )

    @property
    def available_quantity(self) -> int:
        return self.quantity - self.reserved_quantity
