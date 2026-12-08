"""Валидация и поиск данных о погоде в тексте, файле и по URL."""

import re
import requests

# Регулярное выражение для метеорологических показателей:
# 1) Температура: от -99.9 до +99.9 °C / °F (например: +22°C, -5.5 °C, 0°F)
# 2) Влажность воздуха: от 0% до 100% (например: 65%, 100%)
# 3) Атмосферное давление: 600–850 мм рт. ст. или 800–1100 гПа / hPa
# 4) Скорость ветра: 0–99.9 м/с или km/h (например: 4.5 м/с, 15 km/h)
_WEATHER_CORE = (
    r"(?:"
    r"[+-]?(?:[1-9]\d|\d)(?:[.,]\d)?\s?°[CF]"
    r"|(?:100|[1-9]?\d)%"
    r"|(?:[67]\d{2}|8[0-4]\d|850)\s?мм\sрт\.\sст\."
    r"|(?:[89]\d{2}|10\d{2}|1100)(?:[.,]\d)?\s?(?:гПа|hPa)"
    r"|(?:[1-9]\d|\d)(?:[.,]\d)?\s?(?:м/с|km/h)"
    r")"
)

WEATHER_PATTERN = rf"(?<![\dA-Za-zА-Яа-яЁё+-]){_WEATHER_CORE}(?![\dA-Za-zА-Яа-яЁё%])"
WEATHER_RE = re.compile(WEATHER_PATTERN)
WEATHER_FULL_RE = re.compile(_WEATHER_CORE)


def is_weather(text: str) -> bool:
    """Проверяет, что вся строка — корректный показатель погоды."""
    return bool(WEATHER_FULL_RE.fullmatch(text.strip()))


def find_in_text(text: str) -> list[str]:
    """Возвращает все данные о погоде, найденные в тексте."""
    return WEATHER_RE.findall(text)


def find_in_file(path: str) -> list[str]:
    """Читает файл UTF-8 и ищет в нём данные о погоде."""
    with open(path, encoding="utf-8") as f:
        return find_in_text(f.read())


def find_in_url(url: str, timeout: int = 10) -> list[str]:
    """Скачивает страницу по URL и ищет на ней данные о погоде."""
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    return find_in_text(response.text)
