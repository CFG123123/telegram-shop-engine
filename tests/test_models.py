from sqlalchemy.orm import configure_mappers

from app.database.base import Base
from app.models import (
    Cart,
    CartItem,
    Category,
    Discount,
    Inventory,
    Order,
    OrderItem,
    Payment,
    Product,
    User,
)

EXPECTED_TABLES = {
    "users",
    "categories",
    "products",
    "inventory",
    "carts",
    "cart_items",
    "orders",
    "order_items",
    "discounts",
    "payments",
}


def test_all_models_are_registered():
    registered_tables = set(Base.metadata.tables.keys())

    assert EXPECTED_TABLES.issubset(registered_tables)


def test_all_model_mappers_are_valid():
    configure_mappers()


def test_user_table_has_unique_telegram_id():
    table = User.__table__

    telegram_id = table.c.telegram_id

    assert telegram_id.unique is True


def test_product_table_has_unique_sku():
    table = Product.__table__

    sku = table.c.sku

    assert sku.unique is True


def test_inventory_is_one_to_one_with_product():
    table = Inventory.__table__

    product_id = table.c.product_id

    assert product_id.unique is True


def test_cart_is_one_to_one_with_user():
    table = Cart.__table__

    user_id = table.c.user_id

    assert user_id.unique is True


def test_cart_item_has_unique_product_per_cart():
    table = CartItem.__table__

    constraints = {constraint.name for constraint in table.constraints}

    assert "uq_cart_items_cart_product" in constraints


def test_order_item_stores_product_snapshot():
    table = OrderItem.__table__

    assert "product_name" in table.c
    assert "unit_price" in table.c
    assert "product_sku" in table.c


def test_order_has_payment_relationship():
    assert hasattr(Order, "payments")


def test_discount_has_unique_code():
    table = Discount.__table__

    assert table.c.code.unique is True


def test_payment_has_idempotency_key():
    table = Payment.__table__

    assert table.c.idempotency_key.unique is True


def test_category_supports_parent_child_relationship():
    assert hasattr(Category, "parent")
    assert hasattr(Category, "children")
