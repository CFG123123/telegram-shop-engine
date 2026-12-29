from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Integer,
    Numeric,
    String,
)
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
from app.models.enums import DiscountType

if TYPE_CHECKING:
    from app.models.order import Order


class Discount(BaseModel):
    __tablename__ = "discounts"

    __table_args__ = (
        CheckConstraint(
            "value > 0",
            name="ck_discounts_value_positive",
        ),
        CheckConstraint(
            "discount_type != 'percentage' OR value <= 100",
            name="ck_discounts_percentage_max_100",
        ),
        CheckConstraint(
            "max_uses IS NULL OR max_uses > 0",
            name="ck_discounts_max_uses_positive",
        ),
        CheckConstraint(
            "used_count >= 0",
            name="ck_discounts_used_count_non_negative",
        ),
        CheckConstraint(
            "max_uses IS NULL OR used_count <= max_uses",
            name="ck_discounts_used_lte_max",
        ),
        CheckConstraint(
            "max_discount_amount IS NULL OR max_discount_amount >= 0",
            name="ck_discounts_max_amount_non_negative",
        ),
        CheckConstraint(
            "min_order_amount >= 0",
            name="ck_discounts_min_order_non_negative",
        ),
        CheckConstraint(
            "starts_at IS NULL OR expires_at IS NULL OR expires_at >= starts_at",
            name="ck_discounts_expiry_after_start",
        ),
    )

    code: Mapped[str] = mapped_column(
        String(60),
        unique=True,
        index=True,
        nullable=False,
    )

    discount_type: Mapped[DiscountType] = mapped_column(
        SAEnum(
            DiscountType,
            name="discount_type",
            native_enum=False,
            values_callable=lambda enum: [item.value for item in enum],
        ),
        nullable=False,
    )

    value: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
        nullable=False,
    )

    min_order_amount: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
        default=Decimal("0.00"),
        nullable=False,
    )

    max_discount_amount: Mapped[Decimal | None] = mapped_column(
        Numeric(14, 2),
        nullable=True,
    )

    max_uses: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    used_count: Mapped[int] = mapped_column(
        default=0,
        nullable=False,
    )

    starts_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    orders: Mapped[list["Order"]] = relationship(
        "Order",
        back_populates="discount",
    )
