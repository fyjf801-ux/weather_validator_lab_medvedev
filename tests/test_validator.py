import pytest
from unittest.mock import Mock, patch

from weather_validator import find_in_file, find_in_text, find_in_url, is_weather


# ---------- is_weather ----------
@pytest.mark.parametrize("text", [
    "+25°C",
    "-10.5°C",
    "0°C",
    "+72°F",
    "65%",
    "100%",
    "755 мм рт. ст.",
    "1013.2 hPa",
    "1012 гПа",
    "5.4 м/с",
    " 15 km/h ",
])
def test_is_weather_valid(text):
    assert is_weather(text) is True


@pytest.mark.parametrize("text", [
    "",
    "   ",
    "+150°C",
    "120%",
    "abc",
    "950 мм рт. ст.",
    "500 гПа",
    "150 м/с",
    "+25°C 65%",
])
def test_is_weather_invalid(text):
    assert is_weather(text) is False


# ---------- find_in_text ----------
def test_find_in_text_simple():
    text = "Днём +22°C, влажность 55%, ветер 4.5 м/с"
    assert find_in_text(text) == ["+22°C", "55%", "4.5 м/с"]


def test_find_in_text_ignores_invalid_values():
    assert find_in_text("Ошибки: +150°C, 120%, 999 мм рт. ст.") == []


def test_find_in_text_empty():
    assert find_in_text("Обычный текст без погоды") == []


def test_find_in_text_pressure_and_wind():
    text = "Давление 760 мм рт. ст. (1013 hPa), ветер 12 km/h"
    assert find_in_text(text) == ["760 мм рт. ст.", "1013 hPa", "12 km/h"]


def test_find_in_text_no_partial_in_word():
    assert find_in_text("temp25°C и test50%") == []


# ---------- find_in_file ----------
def test_find_in_file(sample_file):
    assert find_in_file(sample_file) == ["+21.5°C", "60%", "5 м/с"]


def test_find_in_file_empty(empty_file):
    assert find_in_file(empty_file) == []


# ---------- find_in_url ----------
@patch("weather_validator.validator.requests.get")
def test_find_in_url_ok(mock_get):
    mock_resp = Mock()
    mock_resp.text = "Moscow: -4°C, humidity 80%, wind 6 м/с"
    mock_resp.raise_for_status = Mock()
    mock_get.return_value = mock_resp

    assert find_in_url("http://example.com") == ["-4°C", "80%", "6 м/с"]
    mock_get.assert_called_once()


@patch("weather_validator.validator.requests.get")
def test_find_in_url_http_error(mock_get):
    import requests

    mock_resp = Mock()
    mock_resp.raise_for_status.side_effect = requests.HTTPError("404")
    mock_get.return_value = mock_resp

    with pytest.raises(requests.HTTPError):
        find_in_url("http://example.com/404")
