def test_project_name():
    from app.core.config import settings

    assert settings.APP_NAME == "Telegram Shop Engine"


def test_database_configuration():
    from app.core.config import settings

    assert settings.DB_HOST == "localhost"
    assert settings.DB_PORT == 5432
    assert settings.DB_NAME == "telegram_shop"


def test_database_url_driver():
    from app.core.config import settings

    assert settings.database_url.drivername == "postgresql+asyncpg"
