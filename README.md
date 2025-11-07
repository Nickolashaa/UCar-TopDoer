# Проект управления инцидентами

## Описание

Система управления инцидентами, состоящая из базы данных PostgreSQL и REST API на FastAPI.

## Архитектура

Проект разделен на два компонента:
- `database/` - настройка и конфигурация базы данных PostgreSQL
- `api/` - REST API для работы с инцидентами

## Быстрый старт

### Предварительные требования

- Docker и Docker Compose
- Python 3.13+

### Запуск базы данных

```bash
cd database
docker-compose up -d
```

База данных будет доступна на порту `5433`.

Подробности по настройке переменных окружения см. в `database/README.md`.

### Запуск API

```bash
cd api
docker-compose up -d
```

API будет доступен по адресу `http://localhost:8000`.

Подробности по настройке переменных окружения см. в `api/README.md`.

## Документация API

После запуска API доступна интерактивная документация Swagger:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Основные эндпоинты

### Инциденты

- `GET /incidents/get/{incident_id}` - получение инцидента по ID
- `GET /incidents/get_list` - получение списка инцидентов по статусу
- `POST /incidents/create` - создание нового инцидента
- `PUT /incidents/update/{incident_id}` - обновление инцидента
- `PATCH /incidents/update_status/{incident_id}` - изменение статуса инцидента

## Структура проекта

```
.
├── database/           # Конфигурация БД
│   ├── database/       # Модели и подключение
│   └── docker-compose.yaml
├── api/                # REST API
│   ├── api/            # Исходный код API
│   │   ├── routers/    # Маршруты
│   │   ├── services/   # Бизнес-логика
│   │   └── schemas/    # Схемы данных
│   ├── alembic/        # Миграции БД
│   └── docker-compose.yaml
└── README.md
```
