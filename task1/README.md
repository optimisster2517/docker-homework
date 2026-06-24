# Задание 1: Docker Nginx с кастомной страницей

## Описание
Docker образ с Nginx и кастомной страницей приветствия.

## Структура проекта
```
task1/
├── Dockerfile
├── index.html
└── README.md
```

## Команды для работы

### Сборка образа
```bash
docker build -t custom-nginx .
```

### Запуск контейнера
```bash
docker run -d -p 8080:80 --name my-nginx custom-nginx
```

Где:
- `-d` - запуск в фоновом режиме
- `-p 8080:80` - проброс порта 8080 хоста на порт 80 контейнера
- `--name my-nginx` - имя контейнера
- `custom-nginx` - имя образа

### Проверка работы
Откройте в браузере: http://localhost:8080

### Полезные команды

Просмотр запущенных контейнеров:
```bash
docker ps
```

Просмотр логов контейнера:
```bash
docker logs my-nginx
```

Остановка контейнера:
```bash
docker stop my-nginx
```

Запуск остановленного контейнера:
```bash
docker start my-nginx
```

Удаление контейнера:
```bash
docker rm my-nginx
```

Удаление образа:
```bash
docker rmi custom-nginx
```

## Что было сделано
1. Создан Dockerfile на базе официального образа nginx:latest
2. Создана кастомная HTML страница с приветствием
3. HTML страница копируется в `/usr/share/nginx/html/` при сборке образа
