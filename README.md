# Домашнее задание: Docker

Репозиторий содержит решения двух заданий по работе с Docker.

## 📋 Содержание

- [Задание 1: Nginx с кастомной страницей](#задание-1-nginx-с-кастомной-страницей)
- [Задание 2: Django REST API - Склады и товары](#задание-2-django-rest-api---склады-и-товары)
- [Требования](#требования)
- [Полезные команды Docker](#полезные-команды-docker)

---

## Структура репозитория

```
docker-homework/
├── task1/                          # Задание 1: Nginx
│   ├── Dockerfile
│   ├── index.html
│   └── README.md
│
├── task2/                          # Задание 2: Django API
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── manage.py
│   ├── requests-examples.http      # Примеры запросов
│   ├── .env.example
│   ├── .gitignore
│   ├── README.md
│   ├── stocks_products/            # Django проект
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   └── logistic/                   # Django приложение
│       ├── __init__.py
│       ├── models.py               # Product, Stock, StockProduct
│       ├── serializers.py          # С переопределенными create/update
│       ├── views.py                # ViewSet'ы с фильтрацией
│       ├── urls.py
│       ├── admin.py
│       └── apps.py
│
└── README.md                       # Этот файл
```

---

## Задание 1: Nginx с кастомной страницей

### 📝 Описание

Создание Docker образа с HTTP сервером Nginx и кастомной страницей приветствия.

### ✨ Особенности

- Базовый образ: `nginx:latest`
- Кастомная HTML страница с современным градиентным дизайном
- Минималистичный Dockerfile
- Порт: 80

### 🚀 Запуск

```bash
cd task1

# Сборка образа
docker build -t custom-nginx .

# Запуск контейнера
docker run -d -p 8080:80 --name my-nginx custom-nginx

# Проверка
open http://localhost:8080
```

### 📖 Документация

Полная документация: [task1/README.md](task1/README.md)

---

## Задание 2: Django REST API - Склады и товары

### 📝 Описание

REST API для управления продуктами и складами. Реализована CRUD-логика с использованием Django REST Framework согласно техническому заданию.

### 🎯 Реализованный функционал

#### Модели данных:
- **Product** - продукты (название, описание)
- **Stock** - склады (адрес)
- **StockProduct** - связь многие-ко-многим (количество, цена хранения)

#### API возможности:
✅ CRUD операции для продуктов  
✅ CRUD операции для складов  
✅ Поиск продуктов по названию и описанию  
✅ Фильтрация складов по ID продукта  
✅ **Дополнительное задание**: Фильтрация складов по названию/описанию продукта  
✅ Пагинация (10 элементов на страницу)  
✅ Переопределение методов `create()` и `update()` в сериализаторе  
✅ Использование `update_or_create()` для обновления позиций  

### 🚀 Запуск

```bash
cd task2

# Сборка образа
docker build -t stocks-api .

# Запуск контейнера
docker run -d -p 8000:8000 --name stocks-container stocks-api

# Проверка
curl http://localhost:8000/api/v1/products/

# Или откройте в браузере
open http://localhost:8000/api/v1/
```

### 📡 API Endpoints

**Базовый URL:** `http://localhost:8000/api/v1`

#### Продукты
- `GET /products/` - список всех продуктов
- `POST /products/` - создать продукт
- `GET /products/{id}/` - получить продукт
- `PUT/PATCH /products/{id}/` - обновить продукт
- `DELETE /products/{id}/` - удалить продукт
- `GET /products/?search=текст` - поиск по названию/описанию

#### Склады
- `GET /stocks/` - список всех складов
- `POST /stocks/` - создать склад с продуктами
- `GET /stocks/{id}/` - получить склад
- `PUT/PATCH /stocks/{id}/` - обновить склад
- `DELETE /stocks/{id}/` - удалить склад
- `GET /stocks/?products=1` - склады с продуктом ID=1
- `GET /stocks/?products=помид` - склады с продуктом (по названию)
- `GET /stocks/?search=Москва` - поиск по адресу

### 💡 Примеры запросов

#### Создать продукт
```bash
curl -X POST http://localhost:8000/api/v1/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Помидоры",
    "description": "Свежие красные помидоры"
  }'
```

#### Создать склад с продуктами
```bash
curl -X POST http://localhost:8000/api/v1/stocks/ \
  -H "Content-Type: application/json" \
  -d '{
    "address": "г. Москва, ул. Складская, д. 1",
    "positions": [
      {
        "product": 1,
        "quantity": 100,
        "price": 150.00
      },
      {
        "product": 2,
        "quantity": 250,
        "price": 80.50
      }
    ]
  }'
```

#### Найти склады с помидорами
```bash
curl "http://localhost:8000/api/v1/stocks/?products=помид"
```

### 🧪 Тестирование

**VS Code REST Client:**
Откройте файл `task2/requests-examples.http` и используйте встроенные примеры запросов.

**Postman:**
Импортируйте примеры из `requests-examples.http`.

**Browsable API:**
Откройте http://localhost:8000/api/v1/ в браузере для интерактивного интерфейса.

### 📖 Документация

Полная документация: [task2/README.md](task2/README.md)

---

## 🔧 Технологии

### Задание 1
- Docker
- Nginx (latest)
- HTML5/CSS3

### Задание 2
- Docker
- Python 3.11
- Django 4.2.7
- Django REST Framework 3.14.0
- django-filter 23.5
- SQLite3

---

## 📋 Требования

- **Docker** (версия 20.10+)
- **Docker Compose** (опционально)
- **curl** или **Postman** для тестирования API
- **VS Code** с расширением REST Client (опционально)

---

## 🛠 Полезные команды Docker

### Общие операции

```bash
# Просмотр всех образов
docker images

# Просмотр запущенных контейнеров
docker ps

# Просмотр всех контейнеров
docker ps -a

# Остановить контейнер
docker stop <container_name>

# Запустить контейнер
docker start <container_name>

# Удалить контейнер
docker rm <container_name>

# Удалить образ
docker rmi <image_name>
```

### Логи и отладка

```bash
# Просмотр логов
docker logs <container_name>

# Просмотр логов в реальном времени
docker logs -f <container_name>

# Войти в контейнер
docker exec -it <container_name> bash

# Выполнить команду в контейнере
docker exec -it <container_name> <command>
```

### Очистка

```bash
# Удалить все остановленные контейнеры
docker container prune

# Удалить неиспользуемые образы
docker image prune

# Удалить всё неиспользуемое (контейнеры, сети, образы)
docker system prune -a

# Очистить всё (включая volumes)
docker system prune -a --volumes
```

### Работа с volumes

```bash
# Список volumes
docker volume ls

# Создать volume
docker volume create <volume_name>

# Удалить volume
docker volume rm <volume_name>

# Запуск с volume (для сохранения данных)
docker run -d -p 8000:8000 \
  -v stocks-data:/app/data \
  --name stocks-container \
  stocks-api
```

---

## 🎯 Ключевые особенности реализации

### Задание 1 (Nginx)
- Простой и понятный Dockerfile
- Статический контент копируется в `/usr/share/nginx/html/`
- Готов к использованию без дополнительной настройки

### Задание 2 (Django API)
- **SQLite вместо PostgreSQL** - упрощает развертывание
- **Связь многие-ко-многим** через промежуточную модель `StockProduct`
- **Переопределение сериализаторов** - кастомная логика `create()` и `update()`
- **update_or_create()** - элегантное обновление связанных объектов
- **Фильтрация** - по ID продукта и по текстовому поиску (доп. задание)
- **Автоматические миграции** - применяются при сборке образа
- **Переменные окружения** - все настройки конфигурируются через ENV

---

## 🚨 Возможные проблемы и решения

### Ошибки миграций Django

**Проблема:** Миграции не применяются или возникают конфликты.

**Решение:**
```bash
# Войти в контейнер
docker exec -it stocks-container bash

# Применить миграции вручную
python manage.py migrate

# Создать новые миграции (если нужно)
python manage.py makemigrations

# Проверить статус миграций
python manage.py showmigrations
```

---

## 🔄 Дополнительные возможности

### Docker Compose (опционально)

Для более удобного управления можно создать `docker-compose.yml`:

```yaml
version: '3.8'

services:
  nginx:
    build: ./task1
    ports:
      - "8080:80"
    container_name: custom-nginx

  stocks-api:
    build: ./task2
    ports:
      - "8000:8000"
    volumes:
      - stocks-data:/app/data
    environment:
      - DEBUG=True
      - SECRET_KEY=your-secret-key
    container_name: stocks-container

volumes:
  stocks-data:
```

Запуск:
```bash
docker-compose up -d
```

### Административная панель Django

**Задание 2** включает Django Admin:

```bash
# Создать суперпользователя
docker exec -it stocks-container python manage.py createsuperuser

# Открыть в браузере
open http://localhost:8000/admin/
```

---



## 🔗 Полезные ссылки

- [Docker Documentation](https://docs.docker.com/)
- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Nginx Documentation](https://nginx.org/ru/docs/)
- [REST API Best Practices](https://restfulapi.net/)

