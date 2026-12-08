import pytest


@pytest.fixture
def sample_file(tmp_path):
    """Временный файл с текстом, содержащим валидные и невалидные данные о погоде."""
    f = tmp_path / "sample.txt"
    f.write_text(
        "Погода: +21.5°C, влажность 60%, ветер 5 м/с, но не +150°C и не 140%.",
        encoding="utf-8",
    )
    return str(f)


@pytest.fixture
def empty_file(tmp_path):
    """Временный пустой файл."""
    f = tmp_path / "empty.txt"
    f.write_text("", encoding="utf-8")
    return str(f)
