# Используем официальный образ nginx
FROM nginx:latest

# Копируем кастомную HTML страницу в директорию статических файлов nginx
COPY index.html /usr/share/nginx/html/

# Открываем порт 80
EXPOSE 80

# Nginx запускается автоматически из базового образа
