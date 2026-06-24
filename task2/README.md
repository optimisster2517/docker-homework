# Задание 2: Django REST API - Склады и товары

## Описание проекта

REST API для управления продуктами и складами. Реализована CRUD-логика с использованием Django REST Framework.

### Основные возможности:

- **Продукты (Products)**: CRUD операции, поиск по названию и описанию
- **Склады (Stocks)**: CRUD операции, хранение информации о продуктах с ценой хранения
- **Связь многие-ко-многим**: Продукты связаны со складами через промежуточную таблицу `StockProduct`
- **Фильтрация**: Поиск складов по ID продукта или по названию/описанию продукта
- **Пагинация**: Постраничный вывод списков

## Структура базы данных

### Product (Продукт)
- `id` - уникальный идентификатор
- `title` - название продукта
- `description` - описание (необязательное поле)

### Stock (Склад)
- `id` - уникальный идентификатор
- `address` - адрес склада
- `products` - связь многие-ко-многим с продуктами через `StockProduct`

### StockProduct (Продукт на складе)
- `stock` - ссылка на склад
- `product` - ссылка на продукт
- `quantity` - количество товара
- `price` - цена хранения на данном складе

## Технологии

- Python 3.11
- Django 4.2.7
- Django REST Framework 3.14.0
- django-filter 23.5
- SQLite3 (вместо PostgreSQL для упрощения)
- Docker

## Структура проекта

```
task2/
├── Dockerfile
├── requirements.txt
├── manage.py
├── requests-examples.http    # Примеры всех запросов
├── .env.example
├── .gitignore
├── README.md
├── stocks_products/           # Основной проект Django
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── logistic/                  # Приложение логистики
    ├── __init__.py
    ├── models.py              # Модели: Product, Stock, StockProduct
    ├── serializers.py         # Сериализаторы с логикой create/update
    ├── views.py               # ViewSet'ы с фильтрацией
    ├── urls.py
    ├── admin.py
    └── apps.py
```

## Быстрый старт с Docker

### 1. Сборка образа

```bash
docker build -t stocks-api .
```

### 2. Запуск контейнера

```bash
docker run -d -p 8000:8000 --name stocks-container stocks-api
```

### 3. Проверка работы

Откройте браузер: http://localhost:8000/api/v1/

Или выполните:
```bash
curl http://localhost:8000/api/v1/products/
```

## API Endpoints

### Базовый URL
```
http://localhost:8000/api/v1
```

### Продукты

| Метод | Endpoint | Описание |
|-------|----------|----------|
| GET | `/products/` | Список всех продуктов |
| POST | `/products/` | Создать продукт |
| GET | `/products/{id}/` | Получить продукт по ID |
| PUT | `/products/{id}/` | Обновить продукт |
| PATCH | `/products/{id}/` | Частично обновить продукт |
| DELETE | `/products/{id}/` | Удалить продукт |
| GET | `/products/?search=текст` | Поиск по названию/описанию |

### Склады

| Метод | Endpoint | Описание |
|-------|----------|----------|
| GET | `/stocks/` | Список всех складов |
| POST | `/stocks/` | Создать склад с продуктами |
| GET | `/stocks/{id}/` | Получить склад по ID |
| PUT | `/stocks/{id}/` | Обновить склад |
| PATCH | `/stocks/{id}/` | Частично обновить склад |
| DELETE | `/stocks/{id}/` | Удалить склад |
| GET | `/stocks/?products=1` | Склады с продуктом ID=1 |
| GET | `/stocks/?products=помид` | Склады с продуктом (по названию) |
| GET | `/stocks/?search=Москва` | Поиск по адресу |

## Примеры запросов

### Создать продукт

**POST** `/api/v1/products/`

```json
{
  "title": "Помидоры",
  "description": "Свежие красные помидоры"
}
```

### Создать склад с продуктами

**POST** `/api/v1/stocks/`

```json
{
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
}
```

### Обновить склад (добавить продукты)

**PUT** `/api/v1/stocks/1/`

```json
{
  "address": "г. Москва, ул. Складская, д. 1",
  "positions": [
    {
      "product": 1,
      "quantity": 150,
      "price": 140.00
    },
    {
      "product": 2,
      "quantity": 300,
      "price": 85.00
    },
    {
      "product": 3,
      "quantity": 100,
      "price": 50.00
    }
  ]
}
```

### Поиск продуктов

**GET** `/api/v1/products/?search=помид`

### Поиск складов с определенным продуктом (по ID)

**GET** `/api/v1/stocks/?products=1`

### Дополнительное задание: Поиск складов по названию продукта

**GET** `/api/v1/stocks/?products=помид`

## Особенности реализации

### Сериализаторы

#### ProductSerializer
Простой сериализатор для модели Product.

#### StockSerializer
Сложный сериализатор с вложенными данными о продуктах:

- **create()** - создает склад и связанные позиции продуктов
- **update()** - обновляет склад и использует `update_or_create()` для позиций

```python
def update(self, instance, validated_data):
    positions = validated_data.pop('positions')
    stock = super().update(instance, validated_data)
    
    for position in positions:
        StockProduct.objects.update_or_create(
            stock=stock,
            product=position['product'],
            defaults={
                'quantity': position['quantity'],
                'price': position['price']
            }
        )
    
    return stock
```

### ViewSets

#### ProductViewSet
- Поиск по полям `title` и `description`
- Пагинация по 10 элементов

#### StockViewSet
- Фильтрация по ID продукта
- **Дополнительное задание**: Поиск по названию/описанию продукта
- Поиск по адресу склада
- Пагинация по 10 элементов

```python
def get_queryset(self):
    queryset = super().get_queryset()
    products_query = self.request.query_params.get('products')
    
    if products_query:
        try:
            # Поиск по ID
            product_id = int(products_query)
            queryset = queryset.filter(products__id=product_id)
        except ValueError:
            # Поиск по названию/описанию
            queryset = queryset.filter(
                Q(products__title__icontains=products_query) |
                Q(products__description__icontains=products_query)
            ).distinct()
    
    return queryset
```

## Команды Docker

### Управление контейнером

```bash
# Остановить контейнер
docker stop stocks-container

# Запустить остановленный контейнер
docker start stocks-container

# Перезапустить контейнер
docker restart stocks-container

# Удалить контейнер
docker rm stocks-container

# Удалить образ
docker rmi stocks-api
```

### Логи и отладка

```bash
# Просмотр логов
docker logs stocks-container

# Просмотр логов в реальном времени
docker logs -f stocks-container

# Войти в контейнер
docker exec -it stocks-container bash

# Выполнить команду Django внутри контейнера
docker exec -it stocks-container python manage.py shell
```

### Работа с данными

```bash
# Запуск с volume для сохранения БД
docker run -d -p 8000:8000 \
  -v stocks-data:/app/data \
  --name stocks-container \
  stocks-api

# Создать суперпользователя
docker exec -it stocks-container python manage.py createsuperuser

# Применить миграции (если нужно)
docker exec -it stocks-container python manage.py migrate
```

## Тестирование API

### VS Code REST Client

Используйте файл `requests-examples.http` - он содержит все примеры запросов:

1. Установите расширение "REST Client" в VS Code
2. Откройте файл `requests-examples.http`
3. Нажмите "Send Request" над любым запросом

### cURL

```bash
# Получить список продуктов
curl http://localhost:8000/api/v1/products/

# Создать продукт
curl -X POST http://localhost:8000/api/v1/products/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Помидоры", "description": "Свежие"}'

# Поиск продуктов
curl "http://localhost:8000/api/v1/products/?search=помид"

# Получить склады с определенным продуктом
curl "http://localhost:8000/api/v1/stocks/?products=1"
```

### Postman

Импортируйте запросы из `requests-examples.http` или создайте коллекцию вручную.

### Browsable API

Django REST Framework предоставляет веб-интерфейс:
http://localhost:8000/api/v1/

## Административная панель

Доступна по адресу: http://localhost:8000/admin/

Для создания суперпользователя:
```bash
docker exec -it stocks-container python manage.py createsuperuser
```

## Пагинация

По умолчанию выводится 10 элементов на страницу.

```bash
# Первая страница
GET /api/v1/products/?page=1

# Вторая страница
GET /api/v1/products/?page=2

# Изменить размер страницы
GET /api/v1/products/?page_size=5&page=1
```

## Разработка без Docker

### Установка зависимостей

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

### Настройка переменных окружения

```bash
cp .env.example .env
# Отредактируйте .env при необходимости
```

### Применение миграций

```bash
python manage.py migrate
```

### Создание суперпользователя

```bash
python manage.py createsuperuser
```

### Запуск сервера

```bash
python manage.py runserver
```

API будет доступно по адресу: http://localhost:8000/api/v1/

## Важные отличия от оригинального задания

1. **SQLite вместо PostgreSQL** - для упрощения развертывания в Docker
2. **Переменные окружения** - все настройки можно изменять через environment variables
3. **Автоматические миграции** - применяются при сборке Docker образа
4. **Пагинация** - настроена на уровне REST Framework
5. **django-filter** - добавлен в зависимости для фильтрации

## Решенные задачи

✅ CRUD операции для продуктов  
✅ CRUD операции для складов  
✅ Связь многие-ко-многим через промежуточную таблицу  
✅ Переопределение методов create и update в сериализаторе  
✅ Поиск продуктов по названию и описанию  
✅ Поиск складов по ID продукта  
✅ **Дополнительное задание**: Поиск складов по названию/описанию продукта  
✅ Пагинация для списков  
✅ Docker контейнер с SQLite  

