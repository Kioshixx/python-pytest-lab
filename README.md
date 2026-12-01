# Валідатор мережевих пакетів (NetworkPacketValidator)

**Виконав:** Шевцов В. С., група СУ-52

## Опис проєкту
Модуль `packet_validator.py` реалізує клас `NetworkPacketValidator` для перевірки мережевих пакетів:
* `validate_size(payload)` — перевіряє тип і довжину пакета;
* `get_packet_priority(packet_type)` — визначає пріоритет обробки (`CRITICAL`, `HIGH`, `LOW`);
* `calculate_checksum(payload)` — обчислює контрольну суму за модулем 256.

## Запуск автотестів
Для запуску модульних тестів Pytest виконайте у терміналі:
``bash
python -m pytest -v
``
