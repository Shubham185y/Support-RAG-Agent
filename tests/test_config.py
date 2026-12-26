from app.core.config import settings


def test_app_name():
    assert settings.app_name == "DemoBank Support Assistant"


def test_environment():
    assert settings.environment == "development"


def test_debug():
    assert settings.debug is False
