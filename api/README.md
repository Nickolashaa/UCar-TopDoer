# API

## Описание

REST API на базе FastAPI для управления инцидентами.

## Конфигурация

### Переменные окружения

Создайте файл `.env` в директории `api/` со следующими переменными:

```env
UVICORN_HOST=0.0.0.0
UVICORN_PORT=8000

POSTGRES_HOST=postgres_db
POSTGRES_PORT=5432
POSTGRES_DB=incidents_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
```

### Тестовые значения

Для локальной разработки можно использовать значения по умолчанию, указанные выше.

Порт API: `8000`
Адрес БД: `postgres_db:5432` (внутри Docker сети)

## Запуск

Убедитесь, что база данных запущена. Затем запустите API:

```bash
docker-compose up -d
```

API будет доступен по адресу `http://localhost:8000`.

При запуске контейнера автоматически выполняются миграции базы данных (`alembic upgrade head`).

## Документация

После запуска доступна интерактивная документация:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Эндпоинты

### Инциденты (`/incidents`)

**Получение инцидента**
- `GET /incidents/get/{incident_id}` - получить инцидент по ID

**Список инцидентов**
- `GET /incidents/get_list?status={status}` - получить список инцидентов по статусу
  - Статусы: `new`, `in_progress`, `resolved`

**Создание инцидента**
- `POST /incidents/create` - создать новый инцидент
  - Тело запроса: `{"description": "string", "source": "email|phone|web"}`

**Обновление инцидента**
- `PUT /incidents/update/{incident_id}` - полное обновление инцидента
  - Тело запроса: `{"description": "string", "status": "new|in_progress|resolved", "source": "email|phone|web"}`

**Изменение статуса**
- `PATCH /incidents/update_status/{incident_id}?status={status}` - изменить только статус
  - Статусы: `new`, `in_progress`, `resolved`

## Структура

```
api/
├── api/
│   ├── routers/        # Маршруты API
│   ├── services/       # Бизнес-логика
│   ├── schemas/        # Pydantic схемы
│   ├── depends/        # Зависимости FastAPI
│   └── main.py         # Точка входа
├── alembic/            # Миграции базы данных
└── config.py           # Конфигурация
```
