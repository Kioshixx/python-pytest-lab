"""
Лабораторна робота № 9 з дисципліни "Програмування на мові Python"
Тема роботи: Автоматичне тестування ПЗ з допомогою Pytest
Варіант: 4
Виконав: Шевцов Владислав Сергійович
Група: СУ-52
Форма навчання: денна
"""

import pytest
from packet_validator import NetworkPacketValidator


# ==============================================================================
# Завдання 2.1. Базові тести
# ==============================================================================

def test_basic_functionality():
    validator = NetworkPacketValidator(50)
    # 'A' = 65, 'B' = 66 -> (65 + 66) % 256 = 131
    assert validator.calculate_checksum("AB") == 131


# ==============================================================================
# Завдання 2.2. Перевірка винятків
# ==============================================================================

def test_invalid_type_raises_error():
    validator = NetworkPacketValidator(10)
    with pytest.raises(TypeError):
        validator.validate_size(12345)


def test_invalid_value_raises_error():
    validator = NetworkPacketValidator(10)
    with pytest.raises(ValueError):
        validator.validate_size("This string is definitely longer than 10 characters")


# ==============================================================================
# Завдання 2.3. Параметризація
# ==============================================================================

@pytest.mark.parametrize(
    "input_value, expected_result",
    [
        ("ALARM", "CRITICAL"),
        ("COMMAND", "HIGH"),
        ("SENSOR_DATA", "LOW"),
    ]
)
def test_with_parametrize(input_value, expected_result):
    validator = NetworkPacketValidator(50)
    assert validator.get_packet_priority(input_value) == expected_result


# ==============================================================================
# Завдання 2.4. Використання фікстур
# ==============================================================================

@pytest.fixture
def validator_20():
    """Фікстура, що ініціалізує валідатор з максимальним розміром пакета 20."""
    return NetworkPacketValidator(20)


def test_scenario_1_with_fixture(validator_20):
    # Перевірка валідного рядка
    assert validator_20.validate_size("Valid_packet_123") is True


def test_scenario_2_with_fixture(validator_20):
    # Перевірка порожнього рядка (має викликати ValueError)
    with pytest.raises(ValueError):
        validator_20.validate_size("")
