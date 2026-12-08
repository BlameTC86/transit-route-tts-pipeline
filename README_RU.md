# Транзитный маршрутный TTS пайплайн

Полный пайплайн для обработки транзитных маршрутов, генерации аудио-объявлений и визуализации маршрутов.

[Read in English](README.md)

## Функциональность

- **Обработка маршрутов**: Импорт и валидация данных транзитных маршрутов
- **Генерация JSON-конфигурации**: Подготовка конфигурации для пайплайнов OSRM/Silero TTS
- **Валидация данных**: Комплексная проверка координат и параметров маршрутов
- **Веб-визуализация**: Интерактивный эмулятор симуляции маршрутов

## Быстрый старт

```bash
# Установка зависимостей
pip install -r requirements.txt

# Обработка данных маршрутов
python src/data_processor.py --input samples/sample_routes.csv --output processed.json

# Запуск веб-эмулятора
open web-emulator/index.html
```

## Структура проекта

```
├── src/                    # Основные Python модули
├── web-emulator/          # Веб-визуализатор маршрутов
├── samples/               # Примеры файлов данных
├── requirements.txt       # Python зависимости
├── config.example.json    # Шаблон конфигурации
└── README.md              # Этот файл
```

## Конфигурация

Создайте `config.json` на основе `config.example.json`:
```json
{
  "osrm": {
    "server": "http://router.project-osrm.org"
  },
  "tts": {
    "model": "silero_tts",
    "language": "ru"
  }
}
```

## Лицензия

MIT License