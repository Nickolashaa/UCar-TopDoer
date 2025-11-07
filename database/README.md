# Database

## Описание

Конфигурация базы данных PostgreSQL для системы управления инцидентами.

## Конфигурация

### Переменные окружения

Создайте файл `.env` в директории `database/` со следующими переменными:

```env
POSTGRES_HOST=postgres_db
POSTGRES_PORT=5432
POSTGRES_DB=incidents_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
```

### Тестовые значения

Для локальной разработки можно использовать значения по умолчанию, указанные выше.

## Запуск

Запуск контейнера с PostgreSQL:

```bash
docker-compose up -d
```

База данных будет доступна на хосте по порту `5433`.

## Подключение

Для подключения к базе данных извне контейнера используйте:

```
Host: localhost
Port: 5433
Database: incidents_db
User: postgres
Password: postgres
```

## Структура

Модели данных находятся в `database/models/`:
- `incidents.py` - модель инцидентов
